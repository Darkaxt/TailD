"""Real SQLite contract tests for Stage 4; no live provider or private fixtures."""
from contextlib import closing
import copy
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

try:
    import history
except ModuleNotFoundError:
    history = None
import glasswire
try:
    import ingestion
except ModuleNotFoundError:
    ingestion = None
import test_glasswire

START = '2026-10-07T16:36:40Z'
END = '2026-10-07T16:36:43Z'
NOW = '2026-10-08T00:00:00Z'


class HistoryTest(unittest.TestCase):
    add_row = test_glasswire.GlassWireTest.add_row
    read = test_glasswire.GlassWireTest.read

    def setUp(self):
        test_glasswire.GlassWireTest.setUp(self)
        self.assertIsNotNone(history, 'Durable Stage 4 history is not implemented')
        self.home = self.root / 'owned-history'
        self.store = history.History(self.home, now=NOW)
        self.addCleanup(self.store.close)

    def ingest(self):
        data = self.read()
        return self.store.import_traffic(data, 'synthetic-host')

    def test_deferred_retention_excludes_expired_facts_before_physical_cleanup(self):
        import analytics, app_dns, desktop_api
        self.ingest()
        self.store.import_dns(self.dns(), 'account', 'synthetic')
        for kind in ('context','policy'):
            self.store.db.execute('INSERT INTO snapshots VALUES(?,?,?,?,?,?,?)',
                (kind,kind,'synthetic-host',history.instant(START),history.instant(END),
                 json.dumps({'node_id':'expired-node'}),0))
        self.store.close()
        self.store=history.History(self.home,now='2026-10-16T00:00:00Z',defer_cleanup=True)
        self.addCleanup(self.store.close)
        self.assertGreater(self.store.db.execute('SELECT count(*) FROM traffic').fetchone()[0],0)
        self.assertGreater(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)
        self.assertEqual(self.query()['row_count'],0)
        engine=analytics.Analytics(self.store)
        for kind in ('traffic','dns'):
            query={'kind':kind,'view':'facts','start':START,'end':END}
            self.assertEqual(engine.batch([query])['results'][0]['data']['rows'],[])
            revision=self.store.db.execute('SELECT revision FROM settings').fetchone()[0]
            export=desktop_api.DesktopAPI(self.store).dispatch('export-query',{'query':query,'revision':revision,'format':'json'})
            self.assertNotIn('example.invalid',export['content'])
        for kind in ('context','policy'):
            self.assertEqual(engine._load(kind,history.instant(START),history.instant(END),{}),[])
        catalog=desktop_api.DesktopAPI(self.store).dispatch('view-catalog',{})
        self.assertIsNone(catalog['intervals']['traffic']['start'])
        self.assertIsNone(catalog['intervals']['dns']['start'])
        self.assertEqual(catalog['nodes'],[])
        view=self.store.read_view()
        try:
            result=app_dns.read(view,{'start':START,'end':END},host='synthetic-host')
            self.assertEqual(result['apps'],[])
        finally:view.close()
        while self.store.cleanup_batch(limit=1)['more']:pass
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM traffic').fetchone()[0],0)
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)
        self.ingest()
        self.assertEqual(self.query()['row_count'],0,'Expired replay must remain suppressed')

    def test_recent_dns_totals_exclude_expired_rows_before_background_purge(self):
        import recent_dns
        from datetime import datetime,timezone
        for stamp in ('2026-10-06T23:59:59Z','2026-10-07T23:59:59Z'):
            raw={'timestamp':stamp,'endpointId':'synthetic','question':'example.invalid','rrType':'A','action':'0'}
            self.store.import_live_dns(raw,'account','synthetic',collected=NOW)
        self.store.db.execute('UPDATE settings SET retention_days=1')
        self.store.defer_cleanup=True
        self.store.advance_retention()
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],2)
        with patch.object(recent_dns.controld,'utc_now',return_value=datetime(2026,10,8,tzinfo=timezone.utc)):
            result=recent_dns.read(self.store,{}, {'account_scope':'account','endpoint':'synthetic'},'disabled')
        self.assertEqual(len(result['rows']),1)
        self.assertEqual(result['rows'][0]['total'],1)

    def test_gaps_below_retention_floor_are_not_rewritten(self):
        # Regression (2026-11-18): an expired GlassWire gap below the floor was
        # rewritten every poll and deleted by the next sweep, forever.
        floor=self.store.db.execute('SELECT expiry_floor FROM settings').fetchone()[0]
        runs=lambda:self.store.db.execute('SELECT count(*) FROM runs').fetchone()[0]
        before=runs()
        result=self.store.record_gap('dns','account',history.utc(floor-3600*1000000),history.utc(floor),
            'source-expired',endpoint='synthetic')
        self.assertIsNone(result['revision']);self.assertEqual(runs(),before)
        crossing=self.store.record_gap('dns','account',history.utc(floor-3600*1000000),history.utc(floor+1000000),
            'source-expired',endpoint='synthetic')
        self.assertEqual(self.store.db.execute('SELECT start FROM runs WHERE revision=?',
            (crossing['revision'],)).fetchone()[0],floor)

    def test_legacy_history_compacts_once_and_reclaims_freed_pages(self):
        # Regression (2026-11-18): auto_vacuum=NONE kept 4.7 GB of freed
        # retention pages inside a 13.7 GB history forever.
        legacy=self.root/'legacy';legacy=history.private_directory(legacy)
        with closing(sqlite3.connect(legacy/'history.sqlite3')) as db:
            db.execute('PRAGMA journal_mode=WAL');db.execute('PRAGMA user_version=4')
            db.execute('CREATE TABLE filler(x)')
            db.execute('INSERT INTO filler SELECT randomblob(4000) FROM (WITH RECURSIVE r(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM r WHERE i<2000) SELECT i FROM r)')
            db.commit();db.execute('DELETE FROM filler WHERE rowid%2=0');db.commit()
        if os.name!='nt':os.chmod(legacy/'history.sqlite3',0o600)
        before=(legacy/'history.sqlite3').stat().st_size
        result=history.compact(legacy)
        self.assertEqual(result['state'],'compacted')
        self.assertLess(result['bytes_after'],before*0.75)
        self.assertFalse((legacy/'history.sqlite3.compact').exists())
        with closing(sqlite3.connect(legacy/'history.sqlite3')) as db:
            self.assertEqual(db.execute('PRAGMA auto_vacuum').fetchone()[0],2)
            self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0],4)
            self.assertEqual(db.execute('SELECT count(*) FROM filler').fetchone()[0],1000)
        self.assertEqual(history.compact(legacy)['state'],'not-needed')
        # New histories start incremental; freed pages leave the file.
        self.assertEqual(self.store.db.execute('PRAGMA auto_vacuum').fetchone()[0],2)
        self.store.db.execute('CREATE TABLE filler(x)')
        self.store.db.execute('INSERT INTO filler SELECT randomblob(4000) FROM (WITH RECURSIVE r(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM r WHERE i<2000) SELECT i FROM r)')
        self.store.db.execute('DELETE FROM filler')
        self.assertGreater(self.store.reclaim(pages=100000),1000)
        self.assertLess(self.store.db.execute('PRAGMA freelist_count').fetchone()[0],256)

    def test_cleanup_batches_have_one_total_row_budget_and_converge(self):
        self.ingest();self.store.import_dns(self.dns(),'account','synthetic')
        self.store.defer_cleanup=True
        self.store.now=history.instant('2026-10-16T00:00:00Z')
        self.store.advance_retention()
        while True:
            result=self.store.cleanup_batch(limit=1)
            self.assertLessEqual(result['changed'],1)
            if not result['more']:break
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM applications').fetchone()[0],0)

    def test_retention_read_cutoff_only_moves_with_committed_revision(self):
        before=self.store.retention_floor()
        revision=self.store.db.execute('SELECT revision FROM settings').fetchone()[0]
        self.store.now+=3600000000
        self.assertEqual(self.store.retention_floor(),before)
        self.assertEqual(self.store.db.execute('SELECT revision FROM settings').fetchone()[0],revision)
        self.store.advance_retention()
        self.assertEqual(self.store.retention_floor(),before+3600000000)
        self.assertGreater(self.store.db.execute('SELECT revision FROM settings').fetchone()[0],revision)

    def test_cleanup_sweep_converges_while_wall_clock_advances(self):
        self.store.defer_cleanup=True
        source=self.store._source('traffic','synthetic-host')
        floor=self.store.retention_floor()
        # Overlapping runs remain useful after expiry. Trimming the first run
        # again on every moving cutoff must not starve all subsequent batches.
        for revision in range(1,5):
            self.store.db.execute('INSERT INTO runs VALUES(?,?,?,?,?,?,?)',
                (revision,source,floor-1000000,self.store.now,'complete',self.store.now,'{}'))
        cutoffs=[]
        for _ in range(6):
            self.store.now+=1000000
            result=self.store.cleanup_batch(limit=1)
            cutoffs.append(result['cutoff'])
            if not result['more']:break
        self.assertFalse(result['more'],'A moving clock must not keep one sweep permanently busy')
        self.assertEqual(len(set(cutoffs)),1)
        starts=[r[0] for r in self.store.db.execute('SELECT start FROM runs')]
        self.assertEqual(set(starts),{history.instant(cutoffs[0])})
        next_sweep=self.store.cleanup_batch(limit=10)
        self.assertGreater(history.instant(next_sweep['cutoff']),history.instant(cutoffs[0]))

    def test_size_cap_prunes_oldest_history_incrementally(self):
        # Regression (2026-12-05): 7-day retention held a 10.5 GB history.
        self.store.defer_cleanup=True
        source=self.store._source('traffic','synthetic-host')
        day=86400*1000000;now=self.store.now
        rows=[(source,f'r{i}',now-6*day+i*(6*day//2000),None,'example.test',443,1,1,1,json.dumps({'pad':'x'*3000})) for i in range(2000)]
        with self.store.transaction():
            self.store.db.executemany('INSERT INTO traffic VALUES(?,?,?,?,?,?,?,?,?,?)',rows)
        before=self.store.live_bytes();self.store.max_bytes=before//2
        # Opening an oversized history never purges by size: only the sweep does.
        self.store.close();self.store=history.History(self.home,now=NOW);self.addCleanup(self.store.close)
        self.store.max_bytes=before//2;self.store.defer_cleanup=True
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM traffic').fetchone()[0],2000)
        batches=0
        for _ in range(20):
            while True:
                result=self.store.cleanup_batch(limit=64);batches+=1
                self.assertLessEqual(result['changed'],64)
                self.store.reclaim(pages=100000)
                if not result['more']:break
            if self.store.live_bytes()<=self.store.max_bytes:break
        self.assertLessEqual(self.store.live_bytes(),self.store.max_bytes)
        self.assertGreater(batches,10,'pruning must be incremental')
        remaining=[r[0] for r in self.store.db.execute('SELECT time FROM traffic ORDER BY time')]
        self.assertGreater(len(remaining),500,'size cap must keep the newest data')
        self.assertEqual(remaining[-1],rows[-1][2])
        self.assertGreaterEqual(remaining[0],self.store.retention_floor())
        self.assertLess((self.home/'history.sqlite3').stat().st_size,before)
        self.assertEqual(self.store.health()['storage_cap_bytes'],before//2)
        # Below the cap the sweep leaves the day floor alone.
        floor=self.store.retention_floor()
        self.assertFalse(self.store.cleanup_batch(limit=64)['more'])
        self.assertEqual(self.store.retention_floor(),floor)

    def test_size_cap_keeps_the_most_recent_hour(self):
        self.store.defer_cleanup=True;self.store.max_bytes=1
        source=self.store._source('traffic','synthetic-host')
        recent=self.store.now-60*1000000
        self.store.db.execute('INSERT INTO traffic VALUES(?,?,?,?,?,?,?,?,?,?)',(source,'recent',recent,None,'example.test',443,1,1,1,'{}'))
        while self.store.cleanup_batch(limit=64)['more']:pass
        while self.store.cleanup_batch(limit=64)['more']:pass
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM traffic').fetchone()[0],1)
        self.assertLessEqual(self.store.retention_floor(),self.store.now-history.SIZE_MINIMUM_KEEP)

    def test_live_dns_preserves_duplicates_and_csv_authoritatively_reconciles(self):
        raw=self.dns()['rows'][0]['raw']
        for _ in range(2):self.store.import_live_dns(raw,'local','synthetic',collected=NOW)
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],2)
        self.assertIsNone(self.store.db.execute('SELECT * FROM checkpoints').fetchone())
        self.store.import_dns(self.dns(),'local','synthetic')
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],2)
        # The complete window replaces the per-event live observation runs.
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM runs WHERE state='observed-live'").fetchone()[0],0)
        self.store.import_live_dns(raw,'local','synthetic',collected=NOW)
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],2)
        self.store.import_dns(self.dns(rows=[]),'local','synthetic')
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)

    def test_unchanged_traffic_poll_preserves_fact_revision_and_exact_changed_counters(self):
        self.ingest()
        before=tuple(self.store.db.execute('SELECT rowid,revision,data FROM traffic').fetchone())
        self.ingest()
        self.assertEqual(tuple(self.store.db.execute('SELECT rowid,revision,data FROM traffic').fetchone()),before)
        self.writer.execute('UPDATE traffic_stats SET inbound_bytes=12345');self.writer.commit()
        self.ingest()
        self.assertEqual(self.store.db.execute('SELECT inbound FROM traffic').fetchone()[0],12345)

    def test_unchanged_complete_dns_multiset_preserves_facts_but_changed_multiset_reconciles(self):
        data=self.dns();self.store.import_dns(data,'account','synthetic')
        before=[tuple(r) for r in self.store.db.execute('SELECT rowid,identity,ordinal,revision,data FROM dns ORDER BY ordinal')]
        self.store.import_dns(copy.deepcopy(data),'account','synthetic')
        self.assertEqual([tuple(r) for r in self.store.db.execute('SELECT rowid,identity,ordinal,revision,data FROM dns ORDER BY ordinal')],before)
        self.store.import_dns(self.dns(rows=data['rows'][:1]),'account','synthetic')
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],1)
        self.store.import_dns(self.dns(rows=[]),'account','synthetic')
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)

    def test_live_dns_obeys_scope_retention_and_user_deletion(self):
        raw=self.dns()['rows'][0]['raw']
        with self.assertRaises(history.HistoryError):
            self.store.import_live_dns(raw,'local','different',collected=NOW)
        self.store.delete('dns',START,END)
        self.store.import_live_dns(raw,'local','synthetic',collected=NOW)
        self.assertEqual(self.store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)

    def query(self, **filters):
        return self.store.query('traffic', START, END, **filters)

    def dns(self, rows=None, truncated=False, start=START, end=END):
        row = {'source': 'controld-activity-csv', 'raw': {
            'timestamp': '2026-10-07T16:36:41Z', 'endpointId': 'synthetic',
            'question': 'example.invalid', 'action': 'unknown'}}
        return {'source': 'controld-activity-csv', 'collected_at_utc': NOW,
                'query_window': {'start_inclusive': start, 'end_inclusive': end},
                'endpoint_id': 'synthetic', 'truncated': truncated,
                'rows': [copy.deepcopy(row), copy.deepcopy(row)] if rows is None else rows}

    def test_selected_dense_window_subdivides_newest_first_without_losing_pending_work(self):
        point=history.instant(END)-500000;calls=[]
        def fetch(left,right):
            calls.append((left,right));a,b=history.bounds(left,right)
            rows=[{'source':'controld-activity-csv','raw':{'timestamp':history.utc(point),
                'endpointId':'synthetic','question':'latest.invalid','rrType':'A','action':'0'}}] if a<=point<b else []
            return self.dns(rows=rows,start=left,end=right,truncated=b-a>1000000)
        result=ingestion.dns_windows(self.store,'account','synthetic',START,END,fetch,
            max_slices=3,defer_budget=True,newest_first=True)
        self.assertEqual(calls[1][1],END)
        self.assertEqual([row[0] for row in self.store.db.execute('SELECT question FROM dns')],['latest.invalid'])
        self.assertTrue(result['pending_windows'])
        self.assertEqual(result['slices_read'],3)

    def test_persist_restart_replay_exact_and_filtered(self):
        self.writer.execute('update traffic_stats set inbound_bytes=?', (2**53+7,))
        self.writer.commit()
        self.ingest()
        first = self.query(application_path=r'C:\Synthetic\example.exe')
        self.assertEqual(first['inbound_bytes'], 2**53+7)
        self.assertEqual(first['row_count'], 1)
        self.store.close()
        self.store = history.History(self.home, now=NOW)
        self.addCleanup(self.store.close)
        self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], first['inbound_bytes'])
        self.assertEqual(self.query(application_path='other')['row_count'], 0)
        self.assertEqual(self.store.health()['sources'][0]['complete_through'], END)

    def test_dashboard_indexes_are_additive_on_existing_schema_and_preserve_revision(self):
        self.ingest()
        before=self.query();revision=self.store.db.execute('SELECT revision FROM settings').fetchone()[0]
        indexes={r[1] for r in self.store.db.execute('PRAGMA index_list(traffic)')}
        self.assertTrue({'traffic_dashboard','traffic_application_time','traffic_unsupported_time_source'}<=indexes)
        self.assertEqual(self.store.db.execute('PRAGMA user_version').fetchone()[0],4)
        self.store.db.execute('DROP INDEX traffic_dashboard')
        self.store.db.execute('DROP INDEX traffic_application_time')
        self.store.db.execute('DROP INDEX traffic_unsupported_time_source')
        self.store.close();self.store=history.History(self.home,now=NOW);self.addCleanup(self.store.close)
        self.assertTrue({'traffic_dashboard','traffic_application_time','traffic_unsupported_time_source'}<={r[1] for r in self.store.db.execute('PRAGMA index_list(traffic)')})
        self.assertEqual(self.store.db.execute('SELECT revision FROM settings').fetchone()[0],revision)
        self.assertEqual(self.query(),before)

    def test_read_view_is_read_only_and_sees_committed_facts_during_writer_transaction(self):
        self.ingest()
        self.store.db.execute('BEGIN IMMEDIATE')
        try:
            self.store.db.execute('UPDATE traffic SET inbound=999')
            view=self.store.read_view()
            try:
                self.assertEqual(view.query('traffic',START,END)['inbound_bytes'],100)
                with self.assertRaises(sqlite3.OperationalError):
                    view.db.execute('DELETE FROM traffic')
                self.assertEqual(view.path,self.store.path)
            finally:view.close()
        finally:self.store.db.execute('ROLLBACK')

    def test_mutation_replaces_not_adds_cumulative_bytes(self):
        self.ingest()
        self.writer.execute('update traffic_stats set inbound_bytes=135,outbound_bytes=2')
        self.writer.commit()
        self.ingest()
        self.assertEqual((self.query()['inbound_bytes'],self.query()['outbound_bytes']), (135,2))

    def test_default_dashboard_snapshot_does_not_block_ingestion_commit(self):
        self.ingest()
        view=self.store.read_view()
        try:
            view.db.execute('BEGIN')
            revision=view.db.execute('SELECT revision FROM settings').fetchone()[0]
            before=[tuple(row) for row in view.db.execute('SELECT identity,inbound,outbound FROM traffic')]
            self.writer.execute('UPDATE traffic_stats SET inbound_bytes=135')
            self.writer.commit()
            self.ingest()
            self.assertEqual([tuple(row) for row in view.db.execute('SELECT identity,inbound,outbound FROM traffic')],before)
            self.assertEqual(self.query()['inbound_bytes'],135)
            self.assertGreater(self.query()['revision'],revision)
        finally:view.close()

    def test_existing_delete_journal_history_reopens_with_concurrent_reader_support(self):
        self.ingest()
        before=self.query()
        self.store.db.execute('PRAGMA journal_mode=DELETE')
        self.store.close()
        self.store=history.History(self.home,now=NOW);self.addCleanup(self.store.close)
        self.assertEqual(self.store.db.execute('PRAGMA journal_mode').fetchone()[0],'wal')
        self.assertEqual(self.query(),before)

    def test_generation_survives_mutation_and_changes_on_replacement(self):
        before = self.read()['generation']
        self.add_row(1791391002)
        self.assertEqual(before, self.read()['generation'])
        self.writer.close()
        self.stats.rename(self.root / 'retired.db')
        self.writer = sqlite3.connect(self.stats)
        self.addCleanup(self.writer.close)
        self.writer.execute('CREATE TABLE traffic_stats(timestamp INTEGER,app_id INTEGER,remote_host BLOB,remote_port INTEGER,remote_host_region BLOB,protocol INTEGER,flags INTEGER,inbound_bytes INTEGER,outbound_bytes INTEGER,threat_level INTEGER)')
        self.add_row(1791391002)
        self.assertNotEqual(before, self.read()['generation'])

    def test_catalog_selection_rejects_escape_and_ignores_other_scales(self):
        folder=self.root/'stats'
        folder.mkdir()
        self.writer.close()
        self.stats.rename(folder/self.stats.name)
        self.stats=folder/self.stats.name
        self.writer=sqlite3.connect(self.stats)
        self.addCleanup(self.writer.close)
        with closing(sqlite3.connect(self.main)) as db:
            db.execute('CREATE TABLE stats_databases(id INTEGER,filename BLOB,timestamp INTEGER,expire_time INTEGER,scale INTEGER)')
            db.execute('INSERT INTO stats_databases VALUES(1,?,1791331200,1791504000,1)', (self.stats.name.encode(),))
            db.execute('INSERT INTO stats_databases VALUES(2,?,1791331200,1791504000,2)',(b'glasswire_stats_30sec_1791331200.db',))
            db.commit()
        catalog = glasswire.discover(self.root)
        self.assertEqual([x['path'] for x in catalog['databases']], [str(self.stats.resolve())])
        with closing(sqlite3.connect(self.main)) as db:
            db.execute('UPDATE stats_databases SET filename=? WHERE id=1',(b'../glasswire_stats_1sec_1791331200.db',))
            db.commit()
        with self.assertRaises(glasswire.GlassWireError):
            glasswire.discover(self.root)

    def test_identical_dns_multiset_overlap_late_arrival_and_correction(self):
        data = self.dns()
        self.store.import_dns(data, 'account', 'synthetic')
        self.store.import_dns(data, 'account', 'synthetic')
        self.assertEqual(self.store.query('dns',START,END)['row_count'], 2)
        data['rows'].append(copy.deepcopy(data['rows'][0]))
        self.store.import_dns(data, 'account', 'synthetic')
        self.assertEqual(self.store.query('dns',START,END)['row_count'], 3)
        data['query_window']['start_inclusive'] = '2026-10-07T16:36:41Z'
        data['rows'].pop()
        self.store.import_dns(data, 'account', 'synthetic')
        self.assertEqual(self.store.query('dns',START,END)['row_count'], 2)

    def test_truncation_does_not_erase_or_advance_complete_checkpoint(self):
        self.store.import_dns(self.dns(), 'account', 'synthetic')
        data = self.dns([], True, END, '2026-10-07T16:36:45Z')
        self.store.import_dns(data, 'account', 'synthetic')
        result = self.store.query('dns',START,'2026-10-07T16:36:45Z')
        self.assertEqual(result['row_count'], 2)
        self.assertTrue(result['coverage']['incomplete'])
        self.assertEqual(self.store.health()['sources'][0]['complete_through'], END)

    def test_delete_application_and_interval_suppress_replay(self):
        self.ingest()
        self.store.delete('traffic', START, END, application_path=r'C:\Synthetic\example.exe')
        self.ingest()
        self.assertEqual(self.query()['row_count'], 0)
        self.store.import_dns(self.dns(), 'account', 'synthetic')
        self.store.delete('dns', START, END)
        self.store.import_dns(self.dns(), 'account', 'synthetic')
        self.assertEqual(self.store.query('dns',START,END)['row_count'], 0)

    def test_retention_prevents_expired_replay_on_restart(self):
        self.ingest()
        self.store.close()
        self.store = history.History(self.home, now='2026-10-16T00:00:00Z')
        self.addCleanup(self.store.close)
        self.ingest()
        self.assertEqual(self.query()['row_count'], 0)
        self.assertTrue(self.query()['coverage']['incomplete'])

    def test_unknown_schema_keeps_existing_history(self):
        self.ingest()
        self.writer.execute('alter table traffic_stats rename column inbound_bytes to changed')
        self.writer.commit()
        with self.assertRaises(glasswire.GlassWireError):
            self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], 100)

    def test_parameter_bound_query_rejects_unknown_fields(self):
        self.ingest()
        self.assertEqual(self.query(application_path="' OR 1=1 --")['row_count'], 0)
        with self.assertRaises(history.HistoryError):
            self.query(arbitrary_sql='drop table traffic')

    def test_unprivate_existing_directory_and_repo_location_rejected(self):
        if sys.platform == 'win32':
            subprocess.run(['icacls', str(self.root), '/grant', '*S-1-1-0:(OI)(CI)R'], check=True, capture_output=True)
        else:
            self.root.chmod(0o755)
        with self.assertRaises(history.HistoryError):
            history.History(self.root, now=NOW)
        with self.assertRaises(history.HistoryError):
            history.History(Path(__file__).parent / 'forbidden-history', now=NOW)

    def test_rowid_reuse_and_midnight_rotation_preserve_old_facts(self):
        self.ingest()
        self.writer.execute('delete from traffic_stats')
        self.writer.commit()
        self.add_row(1791391002, incoming=7)
        self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], 107)
        old = self.stats
        self.stats = self.root / 'glasswire_stats_1sec_1791417600.db'
        self.writer.close()
        with closing(sqlite3.connect(old)) as src, closing(sqlite3.connect(self.stats)) as dst:
            src.backup(dst)  # Synthetic closed fixture only, never a live source copy.
        self.writer = sqlite3.connect(self.stats)
        self.addCleanup(self.writer.close)
        self.writer.execute('delete from traffic_stats')
        self.writer.commit()
        self.add_row(1791391002, incoming=9)
        self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], 116)
        self.assertEqual(len(self.store.health()['sources']), 2)

    def test_crash_before_and_after_commit_facts_checkpoint_atomic(self):
        data = self.read()
        # Child intercepts the real transaction's COMMIT only, after all writes.
        # os._exit exercises SQLite crash recovery, not an exception rollback.
        script = '''
import sys,json,sqlite3,os
import history
payload=json.load(sys.stdin)
store=history.History(payload['home'],now=payload['now'])
class CrashConnection(sqlite3.Connection):
 def execute(self,sql,*args):
  if sql == 'COMMIT' and payload['before']:
   os._exit(23)
  result=super().execute(sql,*args)
  if sql == 'COMMIT':
   os._exit(24)
  return result
store.db.close()
store.db=sqlite3.connect(store.path,isolation_level=None,factory=CrashConnection)
store.db.row_factory=sqlite3.Row
store.import_traffic(payload['data'],'synthetic-host')
'''
        for before in (True, False):
            child = subprocess.run([sys.executable, '-B', '-c', script], input=json.dumps(
                {'home':str(self.home),'now':NOW,'data':data,'before':before}), text=True,
                capture_output=True, cwd=Path(__file__).parent)
            self.assertEqual(child.returncode, 23 if before else 24, child.stderr)
            self.assertEqual(self.query()['row_count'], 0 if before else 1)
            self.assertEqual(len(self.store.health()['sources']), 0 if before else 1)
        self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], 100)

    def test_migration_existing_v1_and_future_schema_fail_closed(self):
        self.ingest()
        self.store.db.execute('drop table suppressions')
        self.store.db.execute('drop table snapshots')
        self.store.db.execute('alter table settings drop column revision')
        self.store.db.execute('pragma user_version=1')
        self.store.close()
        self.store = history.History(self.home,now=NOW)
        self.addCleanup(self.store.close)
        self.assertEqual(self.store.health()['schema_version'], 4)
        self.assertEqual(self.query()['inbound_bytes'], 100)
        self.store.db.execute('pragma user_version=99')
        with self.assertRaises(history.HistoryError):
            unexpected = history.History(self.home,now=NOW)
            self.addCleanup(unexpected.close)
        self.assertEqual(self.store.db.execute('pragma user_version').fetchone()[0],99)

    def test_failed_slice_and_source_expiry_gaps_do_not_jump_checkpoint(self):
        self.store.import_dns(self.dns(), 'account', 'synthetic')
        self.store.record_gap('dns','account',END,'2026-10-07T16:36:44Z','source-expired',endpoint='synthetic')
        self.store.import_dns(self.dns([], start='2026-10-07T16:36:44Z',end='2026-10-07T16:36:46Z'), 'account','synthetic')
        self.assertEqual(self.store.health()['sources'][0]['complete_through'],END)
        self.assertTrue(self.store.query('dns',START,'2026-10-07T16:36:46Z')['coverage']['incomplete'])

    def test_integer_sum_exceeding_sqlite_int64_is_exact(self):
        self.writer.execute('update traffic_stats set inbound_bytes=?', (2**63-1,))
        self.writer.commit()
        self.add_row(1791391002,incoming=2**63-1)
        self.ingest()
        self.assertEqual(self.query()['inbound_bytes'], 2**64-2)

    def test_successful_reconciliation_resolves_previous_incomplete_attempt(self):
        data = self.dns(truncated=True)
        self.store.import_dns(data,'account','synthetic')
        self.assertTrue(self.store.query('dns',START,END)['coverage']['incomplete'])
        self.store.import_dns(self.dns(),'account','synthetic')
        self.assertFalse(self.store.query('dns',START,END)['coverage']['incomplete'])

    def test_revision_local_coverage_matches_discrete_run_oracle_for_clipped_bins(self):
        import random
        self.store.import_dns(self.dns([]),'account','synthetic')
        source=self.store.db.execute("SELECT id FROM sources WHERE kind='dns'").fetchone()[0]
        self.store.db.execute('DELETE FROM runs')
        base=history.instant(START);unit=1000000;floor=base+3*unit
        self.store.db.execute('UPDATE settings SET expiry_floor=?',(floor,))
        rng=random.Random(12);runs=[]
        for revision in range(1,81):
            left=rng.randrange(0,29);right=rng.randrange(left+1,31)
            state=rng.choice(['complete','truncated','read-failed'])
            runs.append((left,right,state,revision))
            self.store.db.execute('INSERT INTO runs VALUES(?,?,?,?,?,?,?)',
                (revision,source,base+left*unit,base+right*unit,state,base,'{}'))
        cache={}
        for left,right in [(0,30),*( (a,b) for a in range(30) for b in range(a+1,31))]:
            actual=self.store._coverage('dns',base+left*unit,base+right*unit,cache=cache)
            overlapping=[r for r in runs if r[0]<right and r[1]>left]
            if not overlapping:
                self.assertEqual(actual['sources'],[]);continue
            detail=actual['sources'][0];gaps=[];cursor=max(left,3)
            if left<3:gaps.append({'start':history.utc(base+left*unit),'end':history.utc(base+min(right,3)*unit),'reason':'retention-expired'})
            for tick in range(max(left,3),right):
                covered=any(a<=tick<b and state=='complete' for a,b,state,_ in runs)
                if covered:
                    if cursor<tick:gaps.append({'start':history.utc(base+cursor*unit),'end':history.utc(base+tick*unit),'reason':'unobserved'})
                    cursor=tick+1
            if cursor<right:gaps.append({'start':history.utc(base+cursor*unit),'end':history.utc(base+right*unit),'reason':'unobserved'})
            attempts=[{'start':history.utc(base+a*unit),'end':history.utc(base+b*unit),'state':state,
                'resolved':all(any(c<=tick<d and s=='complete' and rev>revision for c,d,s,rev in runs)
                    for tick in range(max(a,left,3),min(b,right)))}
                for a,b,state,revision in overlapping if state!='complete']
            self.assertEqual(detail,{'source':source,'gaps':gaps,'incomplete_attempts':attempts,'deletion_scopes':0},(left,right))

    def test_bounded_provider_splits_preserve_equal_events_and_irreducible_gap(self):
        self.assertIsNotNone(ingestion,'On-demand ingestion command missing')
        def fetch(start,end):
            capped = history.instant(end)-history.instant(start)>1000000
            return self.dns([] if capped else None,capped,start,end)
        # Restrict the synthetic equal rows to the only second that owns them.
        def bounded(start,end):
            data = fetch(start,end)
            data['rows'] = [r for r in data['rows'] if history.instant(start)<=history.instant(r['raw']['timestamp'])<history.instant(end)]
            return data
        ingestion.dns_windows(self.store,'account','synthetic',START,END,bounded)
        self.assertEqual(self.store.query('dns',START,END)['row_count'],2)
        self.assertFalse(self.store.query('dns',START,END)['coverage']['incomplete'])
        def always_capped(start,end):
            return self.dns([],True,start,end)
        ingestion.dns_windows(self.store,'capped-account','synthetic',START,END,always_capped)
        self.assertTrue(self.store.query('dns',START,END)['coverage']['incomplete'])

    def test_cli_exact_strings_and_non_overwriting_private_export(self):
        self.assertIsNotNone(ingestion,'On-demand ingestion command missing')
        # CLI uses the actual clock; keep this fixture valid on future CI runs.
        current = int(history.controld.utc_now().timestamp())
        a,b = history.utc((current-1)*1000000),history.utc((current+1)*1000000)
        data = self.read()
        data['query_window'] = {'start_inclusive':a,'end_exclusive':b}
        data['rows'][0]['timestamp_raw'] = current
        data['rows'][0]['timestamp_utc'] = history.utc(current*1000000)
        self.store.now = history.instant(history.controld.utc_now().isoformat())
        self.store.import_traffic(data,'synthetic-host')
        output = self.home/'query.json'
        child = subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('ingestion.py')),
            '--history',str(self.home),'query','--kind','traffic','--start',a,'--end',b,
            '--output',str(output)],capture_output=True,text=True)
        self.assertEqual(child.returncode,0,child.stderr)
        data = json.loads(output.read_text())
        self.assertEqual(data['inbound_bytes'],'100')
        self.assertNotIn('Synthetic',child.stdout)
        repeat = subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('ingestion.py')),
            '--history',str(self.home),'query','--kind','traffic','--start',a,'--end',b,
            '--output',str(output)],capture_output=True,text=True)
        self.assertNotEqual(repeat.returncode,0)

    def test_deletion_and_retention_change_query_revision(self):
        self.ingest()
        before = self.query()['revision']
        self.store.delete('traffic',START,END)
        self.assertGreater(self.query()['revision'],before)

    def test_existing_database_explicit_public_acl_is_rejected(self):
        if sys.platform != 'win32':
            self.store.path.chmod(0o644)
        else:
            subprocess.run(['icacls',str(self.store.path),'/grant','*S-1-1-0:R'],check=True,capture_output=True)
        with self.assertRaises(history.HistoryError):
            history.History(self.home,now=NOW)

    @unittest.skipUnless(sys.platform=='win32','Windows object-bound ACL contract')
    def test_disappearing_sqlite_journal_does_not_refuse_owner_launch(self):
        import win32file
        journal=self.home/'history.sqlite3-journal'
        journal.write_bytes(b'finished synthetic transaction')
        removed=[]
        original_run=history._run
        original_open=win32file.CreateFile
        def disappear():
            journal.unlink();removed.append(True)
        def run(args,**kwargs):
            if kwargs.get('env',{}).get('TAILD_ACL_PATH')==str(journal):disappear()
            return original_run(args,**kwargs)
        def open_file(name,*args):
            if str(name)==str(journal) and journal.exists():disappear()
            return original_open(name,*args)
        with patch.object(history,'_run',side_effect=run),patch.object(win32file,'CreateFile',side_effect=open_file):
            self.assertEqual(history.private_directory(self.home),self.home.resolve())
        self.assertTrue(removed,'Journal disappearance was not exercised')

    @unittest.skipUnless(sys.platform=='win32','Windows object-bound ACL contract')
    def test_opened_journal_acl_survives_path_removal(self):
        import win32file
        journal=self.home/'history.sqlite3-journal'
        journal.write_bytes(b'finished synthetic transaction')
        removed=[]
        original=win32file.CreateFile
        def open_file(name,*args):
            handle=original(name,*args)
            if str(name)==str(journal):journal.unlink();removed.append(True)
            return handle
        with patch.object(win32file,'CreateFile',side_effect=open_file):
            self.assertEqual(history.private_directory(self.home),self.home.resolve())
        self.assertTrue(removed,'Stable open-handle inspection was not exercised')

    @unittest.skipUnless(sys.platform=='win32','Windows object-bound ACL contract')
    def test_private_object_access_denial_is_not_treated_as_disappearance(self):
        import pywintypes,win32file
        original=win32file.CreateFile
        target=self.home/'runtime-status.pending.json'
        def denied(name,*args):
            if str(name)==str(target):raise pywintypes.error(5,'CreateFile','Access denied')
            return original(name,*args)
        with patch.object(win32file,'CreateFile',side_effect=denied),self.assertRaises(history.HistoryError):
            history.private_directory(self.home)

    @unittest.skipUnless(sys.platform=='win32','Windows object-bound ACL contract')
    def test_private_object_hard_link_is_rejected(self):
        import os
        target=self.home/'runtime-status.pending.json'
        target.write_bytes(b'synthetic')
        os.link(target,self.root/'other-link')
        with self.assertRaises(history.HistoryError):history.private_directory(self.home)

    def test_traffic_ingestion_subdivides_truncated_window(self):
        folder=self.root/'stats'
        folder.mkdir()
        self.writer.close()
        self.stats.rename(folder/self.stats.name)
        self.stats=folder/self.stats.name
        self.writer=sqlite3.connect(self.stats)
        self.addCleanup(self.writer.close)
        with closing(sqlite3.connect(self.main)) as db:
            db.execute('CREATE TABLE stats_databases(id INTEGER,filename BLOB,timestamp INTEGER,expire_time INTEGER,scale INTEGER)')
            db.execute('INSERT INTO stats_databases VALUES(1,?,1791331200,1791504000,1)',(self.stats.name.encode(),))
            db.commit()
        self.add_row(1791391002,incoming=4)
        ingestion.traffic_window(self.store,'synthetic-host',START,END,self.root,limit=1)
        result=self.query()
        self.assertEqual(result['inbound_bytes'],104)
        self.assertFalse(result['coverage']['incomplete'])

    def test_bounded_traffic_backfill_resumes_newest_first_without_skipping(self):
        folder=self.root/'stats';folder.mkdir();self.writer.close()
        self.stats=self.stats.replace(folder/self.stats.name)
        with closing(sqlite3.connect(self.main)) as db:
            db.execute('CREATE TABLE stats_databases(filename BLOB,timestamp INTEGER,expire_time INTEGER,scale INTEGER)')
            db.execute('INSERT INTO stats_databases VALUES(?,1791331200,1791504000,1)',(self.stats.name.encode(),))
            db.commit()
        from reader import GlassWireSource
        source=GlassWireSource(self.root)
        calls=[]
        class Source:
            def discover(inner,directory):return source.catalog()
            def physical_identity(inner,path):return glasswire.physical_identity(path)
            def read_traffic(inner,path,main,left,right,limit):
                calls.append((left,right))
                return glasswire.read_traffic(path,main,left,right,limit)
        start='2026-10-06T00:00:00Z';end=NOW
        first=ingestion.traffic_window(self.store,'synthetic-host',start,end,reader=Source(),
            limit=1,max_slices=1,defer_budget=True)
        self.assertEqual(len(calls),1)
        self.assertEqual(calls[0][1],end,'Historical import started at the oldest day')
        pending=first['pending_windows']
        self.assertTrue(pending)
        while pending:
            before=len(calls)
            result=ingestion.traffic_window(self.store,'synthetic-host',start,end,reader=Source(),
                limit=1,max_slices=1,defer_budget=True,resume_pending=pending)
            self.assertLessEqual(len(calls)-before,1)
            pending=result['pending_windows']
        self.assertEqual(self.query()['inbound_bytes'],100)
        self.assertFalse(self.query()['coverage']['incomplete'])

    def test_migration_failure_rolls_back_schema_and_preserves_facts(self):
        self.ingest()
        self.store.db.execute('alter table settings drop column revision')
        self.store.db.execute('pragma user_version=1')
        # Existing unexpected table prevents migration 2; do not drop user data
        # or advance the version to work around a genuine incompatibility.
        with self.assertRaises(sqlite3.Error):
            history.History(self.home,now=NOW)
        self.assertEqual(self.store.db.execute('pragma user_version').fetchone()[0],1)
        self.assertEqual(self.store.db.execute('select inbound from traffic').fetchone()[0],100)

    def test_source_retention_gap_does_not_poison_a_later_query(self):
        folder=self.root/'stats'
        folder.mkdir()
        self.writer.close()
        self.stats.rename(folder/self.stats.name)
        self.stats=folder/self.stats.name
        self.writer=sqlite3.connect(self.stats)
        self.addCleanup(self.writer.close)
        with closing(sqlite3.connect(self.main)) as db:
            db.execute('CREATE TABLE stats_databases(id INTEGER,filename BLOB,timestamp INTEGER,expire_time INTEGER,scale INTEGER)')
            db.execute('INSERT INTO stats_databases VALUES(1,?,1791331200,1791504000,1)',(self.stats.name.encode(),))
            db.commit()
        old='2026-10-06T00:00:00Z'
        ingestion.traffic_window(self.store,'synthetic-host',old,END,self.root)
        self.assertTrue(self.store.query('traffic',old,END)['coverage']['incomplete'])
        self.assertFalse(self.query()['coverage']['incomplete'])

    def test_unobserved_endpoint_cannot_inherit_another_endpoints_coverage(self):
        self.store.import_dns(self.dns(),'account','synthetic')
        result=self.store.query('dns',START,END,endpoint='unobserved-endpoint')
        self.assertEqual(result['row_count'],0)
        self.assertTrue(result['coverage']['incomplete'])


if __name__ == '__main__':
    unittest.main()
