"""Collector lifecycle/query integration diagnostics; no installed automation."""
import http.client
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import threading
import unittest
import uuid
from unittest.mock import patch

import history
import analytics
import controld
import ingestion
import reader
import connectivity
import management
try:import recent_dns
except ImportError:recent_dns=None
from test_connectivity import DaemonFixture
import test_pathweft

runtime = __import__('runtime') if importlib.util.find_spec('runtime') else None


class IsolatedLiveStream:
    """CSV/Pathweft-fixture tests own no network; real SSE has separate acceptance."""
    def __init__(self):self.stopped=threading.Event()
    def run(self,token,provider,on_event,on_connected):
        on_connected();self.stopped.wait()
    def cancel(self):self.stopped.set()


class IsolatedActivityStream:
    """Legacy migration tests must never subscribe to the installed daemon."""
    def __init__(self):self.stopped=threading.Event()
    def run(self,receive,connected):self.stopped.wait()
    def cancel(self):self.stopped.set()


@unittest.skipUnless(os.name == 'nt', 'Windows owning-user runtime')
class RuntimeTest(unittest.TestCase):
    add_row = test_pathweft.PathweftTest.add_row

    def test_ready_and_device_controls_do_not_wait_for_retention_cleanup(self):
        self.collector.close()
        entered,release=threading.Event(),threading.Event()
        original=history.History.cleanup_batch
        def held(store,**kwargs):
            entered.set();release.wait()
            return original(store,**kwargs)
        name='retention-'+uuid.uuid4().hex
        self.collector=runtime.Collector(self.home,self.client,now=lambda:'2026-10-16T00:00:00Z',instance=name)
        self.addCleanup(self.collector.close)
        try:
            with patch.object(history.History,'cleanup_batch',held):
                self.collector.start()
                entered.wait()
                self.assertTrue(self.collector.ready.is_set())
                self.collector.connectivity.call=DaemonFixture()
                client=reader.PipeClient(connectivity.instance_name(name))
                try:
                    self.assertEqual(client.request({'op':'connectivity-read','body':{}})['profile'],'profile-a')
                    self.assertEqual(self.collector.dispatch({'op':'analytics-state'})['state'],'disabled')
                    self.assertFalse(release.is_set())
                finally:client.close()
        finally:release.set()

    def test_retention_runs_automatically_when_collection_is_disabled(self):
        self.assertEqual(self.collector.command('state')['state'],'disabled')
        completed=threading.Event();original=history.History.cleanup_batch
        def observe(store,**kwargs):
            result=original(store,**kwargs)
            if not result['more']:completed.set()
            return result
        with patch.object(history.History,'cleanup_batch',observe):
            with self.collector.condition:
                self.collector.maintenance_due=0
                self.collector.condition.notify()
            completed.wait()
            self.assertEqual(self.collector.command('state')['maintenance']['state'],'idle')

    def test_history_read_errors_remain_distinct_from_transport_and_collection(self):
        for code,state in [(sqlite3.SQLITE_CORRUPT,'history-corrupt'),(sqlite3.SQLITE_NOTADB,'history-corrupt'),
                           (sqlite3.SQLITE_BUSY,'history-busy'),(sqlite3.SQLITE_IOERR,'history-read-failed')]:
            error=sqlite3.DatabaseError('private source details must not cross the bridge')
            error.sqlite_errorcode=code
            with patch.object(self.collector.store,'read_view',side_effect=error):
                with self.assertRaises(runtime.RuntimeError) as caught:
                    self.collector.dispatch({'op':'view-catalog','body':{}})
                self.assertEqual(caught.exception.state,state)
            self.assertEqual(self.collector.dispatch({'op':'analytics-state'})['state'],'disabled')

    def test_activity_read_pins_its_revision_before_current_time_cutoff(self):
        from datetime import datetime,timezone
        self.collector.now=lambda:datetime.now(timezone.utc).isoformat()
        tracker=self.collector.activity_tracker
        before=history.utc(history.instant(self.collector.now())-1000000)
        def seed(online,at):tracker.snapshot('fixture-profile',{'Peer':{'a':{'ID':'peer',
            'HostName':'Fixture phone','Online':online}}},{},at)
        self.collector._commit(lambda:seed(True,before))
        original=runtime.tailscale_activity.read
        def concurrent(view,body,now):
            self.collector._commit(lambda:seed(False,history.utc(history.instant(now)+1000000)))
            return original(view,body,now)
        with patch.object(runtime.tailscale_activity,'read',concurrent):
            result=self.collector.dispatch({'op':'activity-read','body':{'view':'devices'}})
        self.assertEqual(len(result['rows']),1,'A concurrent latest-state update must not erase the pinned view')
        self.assertEqual(result['rows'][0]['presence'],'online')

    def test_tailscale_activity_opt_in_independent_pipe_and_graceful_close(self):
        entered,stopped,release,closed=(threading.Event() for _ in range(4))
        class ActivityStream:
            def __init__(self):self.stopped=threading.Event()
            def run(stream,receive,connected):
                receive('snapshot','fixture-profile',({'BackendState':'Running','Peer':{'x':{'ID':'peer',
                    'HostName':'Fixture phone','OS':'android','Online':True}}},{'Configured':False},None))
                connected();entered.set();stream.stopped.wait();stopped.set();release.wait()
            def cancel(stream):stream.stopped.set()
        client=reader.PipeClient(connectivity.instance_name(self.collector.instance))
        closer=threading.Thread(target=lambda:(self.collector.close(),closed.set()))
        try:
            with patch.object(runtime.tailscale_activity,'Stream',ActivityStream):
                state=self.collector.command('state')
                self.assertFalse(state['settings']['activity'])
                self.assertFalse(state['settings']['dns']);self.assertFalse(state['settings']['traffic'])
                client.request({'op':'activity-configure','body':{'enabled':True}})
                entered.wait()
                result=client.request({'op':'activity-read','body':{'view':'devices'}})
                self.assertEqual(result['rows'][0]['name'],'Fixture phone')
                self.assertEqual(result['source']['state'],'connected')
                self.collector.command('configure',{'traffic_seconds':20})
                self.collector.command('state')
                self.assertFalse(stopped.is_set(),'Unrelated source settings must not interrupt Tailscale observations')
                self.assertTrue(self.collector.command('window-closed')['collector_continues'])
                closer.start();stopped.wait();self.assertFalse(closed.is_set())
                release.set();closer.join();self.assertTrue(closed.is_set())
                self.assertIsNone(self.collector.activity_thread)
        finally:
            release.set();client.close()
            if closer.ident is not None:closer.join()

    def test_local_settings_lane_rejects_general_operations_and_does_not_wait_for_query(self):
        self.assertTrue(hasattr(connectivity,'instance_name'),'Independent fixed local-control lane is missing')
        self.collector.connectivity.call=DaemonFixture()
        entered,release=threading.Event(),threading.Event();results=[]
        original=analytics.Analytics._query
        def held(engine,*args,**kwargs):
            entered.set();release.wait();return original(engine,*args,**kwargs)
        def query():results.append(self.query())
        worker=threading.Thread(target=query)
        client=reader.PipeClient(connectivity.instance_name(self.collector.instance))
        try:
            with patch.object(analytics.Analytics,'_query',held):
                worker.start();entered.wait()
                state=client.request({'op':'connectivity-read','body':{}})
                self.assertEqual(state['profile'],'profile-a')
                self.assertFalse(release.is_set())
                with self.assertRaises(reader.ReaderError):client.request({'op':'state','body':{}})
        finally:
            release.set();worker.join();client.close()

    def test_recent_dns_independent_of_held_policy_and_analytics(self):
        self.assertIsNotNone(recent_dns,'Independent fixed recent-DNS route is missing')
        self.collector.connectivity.call=DaemonFixture()
        self.collector.command('configure',{'provider':{'account_scope':'local','endpoint':'device','account_type':'personal','instance':'europe'}})
        from test_management import snapshot
        policy_entered,policy_release,query_entered,query_release=(threading.Event() for _ in range(4))
        original=analytics.Analytics._query;results=[];errors=[]
        def held_policy(*args):policy_entered.set();policy_release.wait();return snapshot()
        def held_query(engine,request,*args,**kwargs):
            if request['kind']=='traffic':query_entered.set();query_release.wait()
            return original(engine,request,*args,**kwargs)
        policy_client=reader.PipeClient(management.instance_name(self.collector.instance))
        recent_client=reader.PipeClient(recent_dns.instance_name(self.collector.instance))
        def policy():
            try:results.append(policy_client.request({'op':'management-read','body':{}}))
            except BaseException as error:errors.append(error)
        workers=[threading.Thread(target=policy),threading.Thread(target=self.query)]
        try:
            with patch.object(self.collector.management,'_read',held_policy),patch.object(analytics.Analytics,'_query',held_query):
                for worker in workers:worker.start()
                policy_entered.wait();query_entered.wait()
                data=recent_client.request({'op':'recent-dns','body':{}})
                self.assertEqual(data['endpoint'],'device');self.assertEqual(data['account'],'local')
                self.assertIsInstance(data['rows'],list)
                self.assertFalse(policy_release.is_set());self.assertFalse(query_release.is_set())
                with self.assertRaises(reader.ReaderError):recent_client.request({'op':'view-query','body':{}})
        finally:
            policy_release.set();query_release.set()
            for worker in workers:worker.join()
            policy_client.close();recent_client.close()
        self.assertEqual(errors,[])

    def setUp(self):
        from datetime import datetime
        clock=patch.object(controld,'utc_now',side_effect=lambda:datetime.fromisoformat(self.collector.now().replace('Z','+00:00')))
        clock.start();self.addCleanup(clock.stop)
        inventory=patch.object(runtime.controld,'inventory',return_value={'devices':[]})
        inventory.start();self.addCleanup(inventory.stop)
        isolated_activity=patch.object(runtime.tailscale_activity,'Stream',IsolatedActivityStream)
        isolated_activity.start();self.addCleanup(isolated_activity.stop)
        isolated=patch.object(runtime.live_dns,'Stream',IsolatedLiveStream)
        isolated.start();self.addCleanup(isolated.stop)
        self.assertIsNotNone(runtime, 'Opt-in collector/query lifecycle is missing')
        test_pathweft.PathweftTest.setUp(self)
        self.fake.retention_from = test_pathweft.stamp(1791331200)
        name = 'test-' + uuid.uuid4().hex
        self.server = reader.PipeServer(name, reader.current_sid(), reader.TrafficSource(self.fake))
        self.reader_thread = threading.Thread(target=self.server.serve)
        self.reader_thread.start()
        self.addCleanup(self.stop_reader)
        self.assertTrue(self.server.ready.wait(10), 'Diagnostic: reader startup incomplete')
        self.home = self.root/'history'
        self.client = reader.PipeClient(name)
        self.addCleanup(self.client.close)
        self.collector = runtime.Collector(self.home, self.client,
            now=lambda:'2026-10-08T00:00:00Z', instance=name)
        self.collector.start()
        self.addCleanup(self.collector.close)

    def test_control_lanes_preserve_native_owner_authentication(self):
        for label,namer,operation in (('settings',connectivity.instance_name,'connectivity-read'),
                ('policy',management.instance_name,'management-read'),('recent',recent_dns.instance_name,'recent-dns')):
            with self.subTest(lane=label):
                self.collector.control_lanes[label][0].owner_sid='S-1-5-19'
                client=reader.PipeClient(namer(self.collector.instance))
                try:
                    with self.assertRaises(reader.ReaderError):client.request({'op':operation,'body':{}})
                finally:client.close()

    def test_close_drains_inflight_recent_read(self):
        self.collector.command('configure',{'provider':{'account_scope':'local','endpoint':'device','account_type':'personal','instance':'europe'}})
        entered,release,stopping,returned=(threading.Event() for _ in range(4));errors=[]
        original=recent_dns.read;server,owned_thread=self.collector.control_lanes['recent'];stop=server.stop
        client=reader.PipeClient(recent_dns.instance_name(self.collector.instance))
        def held(*args):entered.set();release.wait();return original(*args)
        def read():
            try:client.request({'op':'recent-dns','body':{}})
            except reader.ReaderError:pass # Shutdown closes the transport, then drains its worker.
            except BaseException as error:errors.append(type(error).__name__)
        def stopping_server():stop();stopping.set()
        def close():self.collector.close();returned.set()
        worker=threading.Thread(target=read);closer=threading.Thread(target=close)
        try:
            with patch.object(recent_dns,'read',held),patch.object(server,'stop',stopping_server):
                worker.start();entered.wait();closer.start();stopping.wait()
                self.assertFalse(returned.is_set());release.set();worker.join();closer.join()
            self.assertFalse(owned_thread.is_alive());self.assertTrue(returned.is_set());self.assertEqual(errors,[])
        finally:release.set();worker.join();closer.join();client.close()

    def test_close_joins_inflight_local_read_before_returning(self):
        entered,release,stopping,returned= (threading.Event() for _ in range(4))
        daemon=DaemonFixture();errors=[]
        def held(method,path,body=None):
            if path=='status':entered.set();release.wait()
            return daemon(method,path,body)
        self.collector.connectivity.call=held
        client=reader.PipeClient(connectivity.instance_name(self.collector.instance))
        def read():
            try:client.request({'op':'connectivity-read','body':{}})
            except reader.ReaderError:pass # Explicit collector shutdown closes its transport.
            except BaseException as error:errors.append(type(error).__name__)
        server,local_thread=self.collector.control_lanes['settings'];original=server.stop
        def stop():original();stopping.set()
        def close():self.collector.close();returned.set()
        worker=threading.Thread(target=read);closer=threading.Thread(target=close)
        try:
            with patch.object(server,'stop',stop):
                worker.start();entered.wait();closer.start();stopping.wait()
                self.assertFalse(returned.is_set(),'Close abandoned the owned local read')
                release.set();worker.join();closer.join()
            self.assertTrue(returned.is_set());self.assertFalse(local_thread.is_alive())
            self.assertEqual(errors,[])
        finally:
            release.set();worker.join();closer.join();client.close()

    def stop_reader(self):
        self.server.stop()
        self.reader_thread.join()

    def post(self, path, body, headers=None):
        session = self.collector.session()
        connection = http.client.HTTPConnection('127.0.0.1', session['port'])
        headers = headers or {'Authorization':'Bearer '+session['token'],
                               'Origin':session['origin'], 'Content-Type':'application/json'}
        try:
            connection.request('POST', path, json.dumps(body), headers)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def query(self):
        return self.post('/api/query', {'queries':[{'kind':'traffic','start':'2026-10-07T16:36:40Z',
            'end':'2026-10-07T16:36:43Z','view':'facts','limit':10}]})

    def test_opt_in_acquire_query_pause_resume_restart_without_duplicates(self):
        self.assertEqual(self.collector.command('state')['state'], 'disabled')
        self.collector.command('configure', {'traffic':True})
        self.collector.command('refresh')
        status, result = self.query()
        self.assertEqual(status, 200)
        self.assertEqual(result['results'][0]['data']['total_count'], 1)
        self.collector.command('pause')
        self.assertEqual(self.collector.command('state')['state'], 'paused')
        # Closing a web client above did not disable the collector.
        self.collector.command('resume')
        self.collector.command('refresh')
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'], 1)
        self.collector.close()
        self.collector = runtime.Collector(self.home, self.client,
            now=lambda:'2026-10-08T00:00:00Z', instance=uuid.uuid4().hex)
        self.collector.start()
        self.addCleanup(self.collector.close)
        self.collector.command('refresh')
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'], 1)
        self.assertNotIn(self.collector.session()['token'], (self.home/'runtime.json').read_text())

    def test_status_observer_sharing_conflict_does_not_stop_source_collection(self):
        import win32con,win32file,win32api
        attempted=threading.Event();errors=[];replace=Path.replace
        target=self.home/'runtime-status.json'
        # This is an actual Windows observer handle that denies delete sharing,
        # not a mocked source/disk failure. Atomic status replacement must fail.
        handle=win32file.CreateFile(str(target),win32con.GENERIC_READ,
            win32con.FILE_SHARE_READ|win32con.FILE_SHARE_WRITE,None,win32con.OPEN_EXISTING,0,None)
        def observed(path,destination):
            try:return replace(path,destination)
            except OSError as error:
                if path.name=='runtime-status.pending.json':errors.append(error.winerror);attempted.set()
                raise
        try:
            with patch.object(Path,'replace',observed):
                self.collector.command('configure',{'traffic':True})
                attempted.wait()
                state=self.collector.command('state')
                self.assertTrue(errors and set(errors)<={5,32},errors)
                self.assertNotEqual(state['state'],'write-error','Diagnostic sharing conflict stopped data acquisition')
                self.collector.command('refresh')
                self.assertEqual(self.query()[1]['results'][0]['data']['total_count'],1)
        finally:win32api.CloseHandle(handle)

    def test_actual_window_detach_preserves_opt_in_but_stops_disabled_collector(self):
        self.collector.dispatch({'op':'window-opened'})
        self.collector.command('configure', {'traffic':True})
        self.collector.command('refresh')
        detached = self.collector.dispatch({'op':'window-closed'})
        self.assertTrue(detached['collector_continues'])
        self.collector.after_receipt({'op':'window-closed'})
        self.assertFalse(self.collector.closing)
        self.assertEqual(self.query()[0], 200)
        # Reopening has no implicit opt-in/disable side effect.
        self.assertTrue(self.collector.dispatch({'op':'state'})['settings']['traffic'])
        self.collector.command('configure', {'traffic':False})
        detached = self.collector.dispatch({'op':'window-closed'})
        self.assertFalse(detached['collector_continues'])
        self.collector.after_receipt({'op':'window-closed'})
        self.assertTrue(self.collector.closed.wait(10), 'Diagnostic: stop not observed')

    def test_read_only_client_disconnect_is_not_a_window_close(self):
        self.collector.dispatch({'op':'state'})
        self.collector.after_disconnect()
        self.assertFalse(self.collector.closing)
        self.collector.dispatch({'op':'window-opened'})
        self.collector.after_disconnect()
        self.assertTrue(self.collector.closed.wait(10),'Diagnostic: detached disabled window not stopped')

    def test_invalid_control_query_returns_public_error_without_killing_pipe(self):
        name='control-'+uuid.uuid4().hex
        server=reader.PipeServer(name,reader.current_sid(),self.collector)
        thread=threading.Thread(target=server.serve)
        thread.start();server.ready.wait()
        client=reader.PipeClient(name)
        try:
            with self.assertRaises(reader.ReaderError) as raised:
                client.request({'op':'query','body':{'queries':[{'kind':'not-a-kind'}]}})
            self.assertEqual(raised.exception.state,'invalid-query')
            self.assertEqual(client.request({'op':'state'})['state'],'disabled')
        finally:
            client.close();server.stop();thread.join()

    def test_native_pipe_delivers_dns_progress_before_held_traffic_and_keeps_receipts(self):
        import analytics
        base={'kind':'traffic','view':'summary','start':'2026-10-07T16:36:40Z','end':'2026-10-07T16:36:43Z'}
        name='progress-'+uuid.uuid4().hex
        server=reader.PipeServer(name,reader.current_sid(),self.collector)
        thread=threading.Thread(target=server.serve);thread.start();server.ready.wait()
        client=reader.PipeClient(name);entered=threading.Event();release=threading.Event();delivered=threading.Event();events=[];results=[];errors=[]
        def progress(event):events.append(event);delivered.set()
        query=analytics.Analytics._query
        def held(engine,request,revision,prepared=None):
            if request['kind']=='traffic':entered.set();release.wait()
            return query(engine,request,revision,prepared)
        def run():
            try:results.append(client.request({'op':'view-query','body':{'queries':[base,{**base,'kind':'dns'}]}},on_result=progress))
            except BaseException as error:errors.append(error)
        try:
            with patch.object(analytics.Analytics,'_query',held):
                worker=threading.Thread(target=run);worker.start()
                try:
                    self.assertTrue(entered.wait(10),'Diagnostic: traffic query not entered')
                    # The client thread reads the DNS result off the pipe on its own time.
                    self.assertTrue(delivered.wait(10),'Diagnostic: DNS progress not delivered while traffic is held')
                    self.assertEqual([e['index'] for e in events],[1])
                finally:release.set();worker.join()
            self.assertEqual(errors,[])
            self.assertEqual([e['index'] for e in events],[1,0])
            self.assertEqual({e['revision'] for e in events},{results[0]['revision']})
            self.assertEqual(client.request({'op':'state'})['state'],'disabled')
        finally:
            release.set();client.close();server.stop();thread.join()

    def test_unexpected_command_failure_resolves_current_waiter_before_worker_exit(self):
        original = self.collector._execute
        def broken(store, op, body):
            if op == 'state':
                raise LookupError('synthetic internal defect')
            return original(store,op,body)
        with patch.object(self.collector,'_execute',side_effect=broken):
            future = self.collector.submit('state')
            self.assertTrue(self.collector.closed.wait(10), 'Diagnostic: worker exit not observed')
            self.assertTrue(future.done(), 'The dequeued request must not hang forever')
            with self.assertRaises(reader.ReaderError):
                future.result()

    def test_ingestion_commits_while_dashboard_snapshot_is_held(self):
        import analytics
        self.collector.command('configure',{'traffic':True})
        self.collector.command('refresh')
        self.collector.command('pause')
        initial=self.query()[1]['results'][0]
        self.fake.rows[0]['in']=135
        # Completed traffic is never re-read; drop the durable backfill so the
        # refresh performs a real first-time backfill write under the snapshot.
        (self.collector.directory/'runtime-traffic-progress.json').unlink()
        entered,release=threading.Event(),threading.Event()
        results=[];errors=[];original=analytics.Analytics._query
        def held(engine,request,revision,prepared=None):
            entered.set();release.wait()
            return original(engine,request,revision,prepared)
        def dashboard():
            try:results.append(self.collector.dispatch({'op':'view-query','body':{'queries':[{
                'kind':'traffic','view':'facts','start':'2026-10-07T16:36:40Z',
                'end':'2026-10-07T16:36:43Z','limit':10}]}}))
            except BaseException as error:errors.append(error)
        worker=threading.Thread(target=dashboard)
        with patch.object(analytics.Analytics,'_query',held):
            worker.start()
            try:
                entered.wait()
                # Real writer transaction first; on the old DELETE mode this
                # raises write-error rather than stranding a source waiter.
                self.collector.command('cleanup')
                self.collector.command('resume')
                refreshed=self.collector.command('refresh')
                self.assertNotEqual(refreshed['state'],'write-error')
                self.assertFalse(release.is_set(),'The dashboard was not held during ingestion')
            finally:release.set();worker.join()
        self.assertEqual(errors,[])
        self.assertEqual(results[0]['results'][0],initial)
        self.assertEqual(self.query()[1]['results'][0]['data']['rows'][0]['inbound_bytes'],'135')

    def test_unauthorized_origins_headers_paths_and_injection_fail(self):
        session = self.collector.session()
        for headers in (
            {'Content-Type':'application/json'},
            {'Authorization':'Bearer '+session['token'], 'Origin':'https://foreign.invalid','Content-Type':'application/json'},
            {'Authorization':'Bearer '+session['token'], 'Origin':session['origin'],'Content-Type':'text/plain'},
        ):
            self.assertEqual(self.post('/api/query', {}, headers)[0], 403)
        self.assertEqual(self.post('/api/query?token='+session['token'], {})[0], 404)
        self.assertEqual(self.post('/api/query', {'queries':[{'kind':'traffic; DROP TABLE traffic'}]})[0], 400)

    def test_duplicate_owner_and_deleted_history_catchup(self):
        other = runtime.Collector(self.home, self.client, instance=self.collector.instance)
        try:
            with self.assertRaises(runtime.RuntimeError):
                other.start()
        finally:
            other.close()
        self.collector.command('configure', {'traffic':True})
        self.collector.command('refresh')
        self.collector.command('delete', {'kind':'traffic','start':'2026-10-07T00:00:00Z','end':'2026-10-08T00:00:00Z'})
        self.collector.command('refresh')
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'], 0)

    def test_memory_credentials_and_diagnostics_never_export_token(self):
        token = 'synthetic-read-' + uuid.uuid4().hex
        result = self.collector.command('credential', {'token':token,'confirm_read_only':True,'persist':False})
        self.assertEqual(result['storage'], 'process-memory')
        self.collector.command('configure', {'traffic':True})
        self.collector.command('refresh')
        self.assertNotIn(token, json.dumps(self.post('/api/state', {})[1]))
        for path in self.home.glob('*.json'):
            self.assertNotIn(token, path.read_text())
        self.assertNotIn(token, json.dumps(self.query()[1]))

    def test_idle_unfinished_http_peer_is_closed_by_explicit_shutdown(self):
        import socket
        connection = socket.create_connection(('127.0.0.1',self.collector.session()['port']))
        try:
            connection.sendall(b'POST /api/query HTTP/1.1\r\n')
            self.collector.close()
            self.assertEqual(connection.recv(1), b'')
        finally:
            connection.close()

    def test_pause_and_query_do_not_wait_for_a_held_source_read(self):
        entered, release = threading.Event(), threading.Event()
        original = self.server.source
        class GatedSource:
            catalogs = 0
            reads = 0
            def dispatch(source, request):
                if request.get('op') == 'catalog':
                    source.catalogs += 1
                if request.get('op') == 'traffic':
                    source.reads += 1
                    if source.reads == 1:
                        entered.set()
                        release.wait()
                return original.dispatch(request)
        gate = GatedSource()
        self.server.source = gate
        try:
            self.collector.command('configure', {'traffic':True})
            self.assertTrue(entered.wait(10), 'Diagnostic: source read did not begin')
            paused = self.collector.submit('pause')
            queued = [self.collector.submit('state') for _ in range(31)]
            self.assertEqual(paused.result(10)['state'],'paused')
            self.assertTrue(all(f.result()['state']=='paused' for f in queued))
            self.assertFalse(release.is_set())
            self.assertEqual(gate.catalogs,1)
            self.assertEqual(gate.reads,1)  # Pause prevented the next source read.
            self.assertEqual(self.query()[0],200)
        finally:
            release.set()

    def test_desktop_reads_and_close_do_not_wait_for_an_unrelated_source_read(self):
        entered,release,finished=threading.Event(),threading.Event(),threading.Event()
        original=self.server.source;errors=[];observed={}
        class GatedSource:
            def dispatch(source,request):
                if request.get('op')=='traffic':entered.set();release.wait()
                return original.dispatch(request)
        self.server.source=GatedSource()
        def desktop():
            try:
                # The native bridge is serial. An explicit refresh receipt must
                # not hold it until an independent source finishes its I/O.
                observed['refresh']=self.collector.dispatch({'op':'refresh','body':{'wait':False}})
                observed['state']=self.collector.dispatch({'op':'state'})
                observed['catalog']=self.collector.dispatch({'op':'view-catalog','body':{}})
                observed['saved']=self.collector.dispatch({'op':'saved-query','body':{'action':'list'}})
                observed['batch']=self.collector.dispatch({'op':'view-query','body':{'queries':[{
                    'kind':'traffic','view':'facts','start':'2026-10-07T16:36:40Z',
                    'end':'2026-10-07T16:36:43Z','scope':{}}]}})
                self.collector.dispatch({'op':'window-opened'})
                observed['closed']=self.collector.dispatch({'op':'window-closed'})
            except BaseException as error:errors.append(error)
            finally:finished.set()
        worker=threading.Thread(target=desktop)
        try:
            self.collector.command('configure',{'traffic':True})
            self.assertTrue(entered.wait(10),'Diagnostic: acquisition did not enter')
            worker.start()
            self.assertTrue(finished.wait(10),'Dashboard/close waited for the gated source read')
            self.assertFalse(errors,errors)
            self.assertEqual(observed['refresh']['sources']['traffic']['state'],'collecting')
            self.assertTrue(observed['closed']['collector_continues'])
            self.assertEqual(observed['batch']['results'][0]['data']['total_count'],0)
            progress=observed['state']['sources']['traffic']['progress']
            self.assertEqual(progress['phase'],'reading')
            self.assertEqual(progress['committed_reads'],0)
            self.assertLess(history.instant(progress['start']),history.instant(progress['end']))
            self.assertNotIn('percent',progress)
        finally:
            release.set()
            if worker.ident is not None:worker.join()

    def test_controld_commits_while_traffic_read_is_held(self):
        entered,release,dns_committed=threading.Event(),threading.Event(),threading.Event()
        original=self.server.source;writes=[];fetch_threads=[]
        original_import=history.History.import_dns
        class GatedSource:
            def dispatch(source,request):
                if request.get('op')=='traffic':entered.set();release.wait()
                return original.dispatch(request)
        self.server.source=GatedSource()
        def fetch(token,account_type,instance,left,right,**kwargs):
            fetch_threads.append(threading.get_ident())
            return {'source':'controld-activity-csv','collected_at_utc':'2026-10-08T00:00:00Z',
                'query_window':{'start_inclusive':left,'end_inclusive':right},
                'endpoint_id':'synthetic','truncated':False,'rows':[]}
        def imported(store,*args,**kwargs):
            value=original_import(store,*args,**kwargs)
            writes.append(threading.get_ident());dns_committed.set()
            return value
        try:
            with patch.object(controld,'activity_slice',side_effect=fetch),patch.object(history.History,'import_dns',imported):
                self.collector.command('credential',{'token':'synthetic-read-token','confirm_read_only':True,'persist':False})
                self.collector.command('configure',{'traffic':True})
                self.assertTrue(entered.wait(10),'Diagnostic: traffic read did not enter')
                configured=self.collector.submit('configure',{'dns':True,'provider':{
                    'account_scope':'synthetic','endpoint':'synthetic','account_type':'personal','instance':'synthetic'}})
                configured.result(10)  # Admission must not wait for the traffic source.
                self.assertTrue(dns_committed.wait(10),'Control D waited behind the held traffic source')
                self.assertEqual(set(writes),{self.collector.thread.ident},'Database writes left the owning writer')
                self.assertNotIn(self.collector.thread.ident,fetch_threads,'Network IO blocked the writer')
                self.assertFalse(release.is_set())
                self.assertEqual(self.collector.command('pause')['state'],'paused')
                release.set()
                self.collector.close()
        finally:release.set()

    def test_traffic_commits_while_controld_read_is_held_and_stop_joins_both(self):
        dns_entered,release,traffic_committed,stop_done=([threading.Event() for _ in range(4)])
        original=self.server.source;writes=[];fetch_threads=[];errors=[]
        original_import=history.History.import_traffic
        class Source:
            def dispatch(source,request):
                if request.get('op')=='traffic':
                    if not dns_entered.wait(10):raise AssertionError('DNS acquisition never started')
                return original.dispatch(request)
        self.server.source=Source()
        def fetch(token,account_type,instance,left,right,**kwargs):
            fetch_threads.append(threading.get_ident());dns_entered.set();release.wait()
            return {'source':'controld-activity-csv','collected_at_utc':'2026-10-08T00:00:00Z',
                'query_window':{'start_inclusive':left,'end_inclusive':right},
                'endpoint_id':'synthetic','truncated':False,'rows':[]}
        def imported(store,*args,**kwargs):
            result=original_import(store,*args,**kwargs)
            writes.append(threading.get_ident());traffic_committed.set()
            return result
        def stop():
            try:self.collector.close()
            except BaseException as error:errors.append(error)
            finally:stop_done.set()
        stopper=threading.Thread(target=stop)
        try:
            with patch.object(controld,'activity_slice',side_effect=fetch),patch.object(history.History,'import_traffic',imported):
                self.collector.command('credential',{'token':'synthetic-read-token','confirm_read_only':True,'persist':False})
                self.collector.command('configure',{'traffic':True,'dns':True,'provider':{
                    'account_scope':'synthetic','endpoint':'synthetic','account_type':'personal','instance':'synthetic'}})
                self.assertTrue(traffic_committed.wait(10),'Traffic waited behind the held Control D source')
                acquisitions=list(self.collector.acquisitions.values())
                # A refresh coalesces with the current reads, never starts duplicates.
                refreshed=self.collector.submit('refresh')
                self.collector.command('state')  # Writer has processed the refresh.
                self.assertEqual(set(fetch_threads),{self.collector.acquisitions['dns'].ident})
                self.assertEqual(set(writes),{self.collector.thread.ident})
                stopper.start()
                self.assertFalse(stop_done.is_set(),'Shutdown discarded an in-flight provider read')
                release.set()
                self.assertTrue(stop_done.wait(10),'Diagnostic: acquisition threads did not exit')
                stopper.join()
                self.assertFalse(errors,errors)
                self.assertTrue(refreshed.done(),'Shutdown stranded the refresh waiter')
                self.assertTrue(all(not thread.is_alive() for thread in acquisitions))
                self.assertEqual(len(fetch_threads),1,'Stop admitted another provider read')
        finally:
            release.set()
            if stopper.ident is not None:stopper.join()

    def test_real_sqlite_full_rolls_back_then_restart_recovers(self):
        self.collector.close()
        self.fake.apps[42]['path'] = 'C:\\Synthetic\\'+('a'*16000)+'.exe'
        original = history.History
        def limited(*args,**kwargs):
            store = original(*args,**kwargs)
            pages = store.db.execute('PRAGMA page_count').fetchone()[0]
            store.db.execute('PRAGMA max_page_count='+str(pages))
            return store
        with patch.object(history,'History',side_effect=limited):
            self.collector = runtime.Collector(self.home,self.client,now=lambda:'2026-10-08T00:00:00Z')
            self.collector.start()
            try:
                self.collector.command('configure',{'traffic':True})
                state = self.collector.command('refresh')
                self.assertEqual(state['state'],'write-error')
                self.assertEqual(self.query()[1]['results'][0]['data']['total_count'],0)
            finally:
                self.collector.close()
        self.collector = runtime.Collector(self.home,self.client,now=lambda:'2026-10-08T00:00:00Z')
        self.collector.start()
        self.addCleanup(self.collector.close)
        self.collector.command('refresh')
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'],1)

    def test_native_reader_outage_preserves_facts_and_recovers(self):
        self.collector.command('configure',{'traffic':True})
        self.collector.command('refresh')
        self.server.stop()
        self.reader_thread.join()
        self.assertNotIn('last_success_utc',self.collector.command('refresh')['sources']['traffic'])
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'],1)
        name = self.client.name.removeprefix('\\\\.\\pipe\\Darkaxt.TailD.')
        self.server = reader.PipeServer(name,reader.current_sid(),reader.TrafficSource(self.fake))
        self.reader_thread = threading.Thread(target=self.server.serve)
        self.reader_thread.start()
        self.assertTrue(self.server.ready.wait(10),'Diagnostic: restarted reader not ready')
        self.collector.command('refresh')
        self.assertEqual(self.query()[1]['results'][0]['data']['total_count'],1)

    def test_http_429_is_not_retried_by_manual_refresh_or_resume(self):
        from http.server import BaseHTTPRequestHandler,HTTPServer
        class Provider(BaseHTTPRequestHandler):
            reads = 0
            def do_GET(self):
                Provider.reads += 1
                self.send_response(429)
                self.send_header('Retry-After','120')
                self.send_header('Content-Length','0')
                self.end_headers()
            def log_message(self,*args):
                pass
        provider = HTTPServer(('127.0.0.1',0),Provider)
        worker = threading.Thread(target=provider.serve_forever)
        worker.start()
        original = controld._read
        def local_read(url,token,organization=None):
            return original('http://127.0.0.1:'+str(provider.server_port)+'/synthetic-read',token,organization)
        try:
            with patch.object(controld,'_read',side_effect=local_read):
                self.collector.command('credential',{'token':'synthetic-read-token','confirm_read_only':True,'persist':False})
                self.collector.command('configure',{'dns':True,'provider':{'account_scope':'synthetic','endpoint':'synthetic',
                    'account_type':'personal','instance':'synthetic'}})
                state = self.collector.command('refresh')
                self.assertEqual(state['sources']['dns']['state'],'rate-limited')
                self.collector.command('resume')
                self.collector.command('refresh')
                self.assertEqual(Provider.reads,1)
                self.collector.close()
                self.collector = runtime.Collector(self.home,self.client,now=lambda:'2026-10-08T00:00:00Z')
                self.collector.start()
                self.addCleanup(self.collector.close)
                self.collector.command('credential',{'token':'synthetic-read-token','confirm_read_only':True,'persist':False})
                self.collector.command('refresh')
                self.assertEqual(Provider.reads,1,'Restart must not bypass the provider retry-after window')
        finally:
            provider.shutdown()
            worker.join()
            provider.server_close()

    def test_http_provider_denial_and_recovery_preserve_committed_dns_history(self):
        from http.server import BaseHTTPRequestHandler,HTTPServer
        from urllib.parse import urlsplit,parse_qs
        # The loopback provider and collector use this fixed historical window;
        # validation must not expire when the host advances into another month.
        clock=patch.object(controld,'utc_now',return_value=controld._utc('2026-10-08T00:00:00Z'))
        clock.start();self.addCleanup(clock.stop)
        class Provider(BaseHTTPRequestHandler):
            allowed=False
            def do_GET(self):
                if not Provider.allowed:
                    self.send_response(401);self.send_header('Content-Length','0');self.end_headers();return
                parsed=urlsplit(self.path)
                if '/activity-log/csv' in parsed.path:
                    query=parse_qs(parsed.query)
                    text='timestamp,endpointId,question,action\n'
                    stamp='2026-10-07T16:36:41Z'
                    if history.instant(query['startTime'][0])<=history.instant(stamp)<=history.instant(query['endTime'][0]):
                        text+=stamp+',synthetic,example.invalid,unknown\n'
                    body=text.encode()
                else:
                    body=b'{"success":true,"body":{}}'
                self.send_response(200);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
            def log_message(self,*args):pass
        provider=HTTPServer(('127.0.0.1',0),Provider)
        worker=threading.Thread(target=provider.serve_forever);worker.start()
        original=controld._read
        def local_read(url,token,organization=None):
            parsed=urlsplit(url)
            return original('http://127.0.0.1:'+str(provider.server_port)+parsed.path+('?' + parsed.query if parsed.query else ''),token,organization)
        try:
            with patch.object(controld,'_read',side_effect=local_read):
                self.collector.command('credential',{'token':'synthetic-read-token','confirm_read_only':True,'persist':False})
                self.collector.command('configure',{'dns':True,'provider':{'account_scope':'synthetic','endpoint':'synthetic',
                    'account_type':'personal','instance':'synthetic'}})
                denied=self.collector.command('refresh')
                self.assertEqual(denied['sources']['dns']['state'],'denied')
                self.collector.command('pause');Provider.allowed=True
                self.collector.command('resume');self.collector.command('refresh');self.collector.command('pause')
                query={'kind':'dns','view':'facts','start':'2026-10-07T00:00:00Z','end':'2026-10-08T00:00:00Z','limit':10}
                before=self.collector.command('query',{'queries':[query]})['results'][0]['data']['total_count']
                self.assertEqual(before,1)
                Provider.allowed=False;self.collector.command('resume')
                self.assertEqual(self.collector.command('refresh')['sources']['dns']['state'],'denied')
                self.assertEqual(self.collector.command('query',{'queries':[query]})['results'][0]['data']['total_count'],before)
        finally:
            provider.shutdown();worker.join();provider.server_close()

    def test_bounded_dns_backfill_continues_without_false_gap_or_duplicate(self):
        store = history.History(self.root/'pending-history',now='2026-10-08T00:00:00Z')
        start,end = '2026-10-07T16:36:40Z','2026-10-07T16:36:48Z'
        calls = []
        def fetch(left,right):
            calls.append((left,right))
            a,b = history.bounds(left,right)
            truncated = b-a > 1000000
            rows = [] if truncated else [{'source':'controld-activity-csv','raw':{
                'timestamp':history.utc(a+500000),'endpointId':'synthetic','question':'example.invalid','action':'unknown'}}]
            return {'source':'controld-activity-csv','collected_at_utc':'2026-10-08T00:00:00Z',
                'query_window':{'start_inclusive':left,'end_inclusive':right},'endpoint_id':'synthetic',
                'truncated':truncated,'rows':rows}
        try:
            pending = None
            for _ in range(8):  # Diagnostic census bound, not an execution timer.
                before = len(calls)
                result = ingestion.dns_windows(store,'synthetic','synthetic',start,end,fetch,
                    max_slices=3,defer_budget=True,resume_pending=pending)
                self.assertLessEqual(len(calls)-before,3)
                pending = result['pending_windows']
                if not pending:
                    break
            self.assertEqual(pending,[])
            self.assertEqual(store.query('dns',start,end)['row_count'],8)
            ingestion.dns_windows(store,'synthetic','synthetic',start,end,fetch,max_slices=16)
            self.assertEqual(store.query('dns',start,end)['row_count'],8)
            self.assertEqual(store.db.execute("SELECT count(*) FROM runs WHERE state='irreducibly-capped'").fetchone()[0],0)
        finally:
            store.close()

    def test_traffic_backfill_survives_restart_and_new_traffic_window_moves_forward(self):
        original=self.server.source;calls=[]
        self.add_row(1791391002, incoming=4)
        class SmallSlices:
            def dispatch(source,request):
                if request.get('op')=='traffic':
                    calls.append((request['start'],request['end']))
                    request={**request,'limit':1}
                return original.dispatch(request)
        self.server.source=SmallSlices()
        self.collector.command('configure',{'traffic':True})
        self.collector.command('refresh');self.collector.command('pause')
        progress=json.loads((self.home/'runtime-traffic-progress.json').read_bytes())
        self.assertTrue(progress['pending_windows'],'Fixture did not exercise bounded continuation')
        self.collector.close();calls.clear()
        self.collector=runtime.Collector(self.home,self.client,now=lambda:'2026-10-08T00:01:00Z')
        self.collector.start()
        self.addCleanup(self.collector.close)
        try:
            self.collector.command('refresh')
            self.assertEqual(calls[0],('2026-10-07T23:58:00Z','2026-10-08T00:01:00Z'),
                'Restart resumed old backfill ahead of current traffic')
            resumed=json.loads((self.home/'runtime-traffic-progress.json').read_bytes())
            self.assertEqual((resumed['start'],resumed['end']),(progress['start'],progress['end']))
            self.assertNotEqual(resumed['pending_windows'],progress['pending_windows'])
            # Explicit refresh opportunities advance the saved root; no timer,
            # deadline or discarded horizon is used to declare catch-up complete.
            while resumed['pending_windows']:
                self.collector.command('refresh')
                resumed=json.loads((self.home/'runtime-traffic-progress.json').read_bytes())
            facts=self.query()[1]['results'][0]['data']['rows']
            self.assertEqual(sum(int(row['inbound_bytes']) for row in facts),104)
        finally:self.collector.command('pause')

    def test_incremental_sources_restart_catch_up_and_reconcile_late_corrections(self):
        import copy
        clock=['2026-10-08T00:00:00Z'];floor='2026-10-01T00:00:00Z'
        owner=object.__new__(runtime.Collector)
        owner.directory=self.root/'incremental';owner.directory.mkdir()
        owner.write_error=False;owner.now=lambda:clock[0]
        store=history.History(self.root/'incremental-history',now=clock[0])
        self.addCleanup(store.close)
        provider={'account_scope':'fixture','endpoint':'fixture','account_type':'personal','instance':'europe'}
        raw={'timestamp':'2026-10-07T16:36:41Z','endpointId':'fixture','question':'fixture.invalid','action':'allowed'}
        dns_rows=[raw,copy.deepcopy(raw)];calls={'dns':[],'traffic':[]}
        def fetch(left,right):
            a,b=history.bounds(left,right)
            return {'source':'controld-activity-csv','endpoint_id':'fixture','truncated':False,
                'collected_at_utc':clock[0],'query_window':{'start_inclusive':left,'end_exclusive':right},
                'rows':[{'source':'controld-activity-csv','raw':copy.deepcopy(r)} for r in dns_rows if a<=history.instant(r['timestamp'])<b]}
        def poll(kind):
            scope=history.digest(provider) if kind=='dns' else 'fixture'
            def collect(left,right,budget,pending=None):
                calls[kind].append((left,right,pending))
                if kind=='dns':return ingestion.dns_windows(store,'fixture','fixture',left,right,fetch,
                    max_slices=budget,resume_pending=pending,defer_budget=True)
                return ingestion.traffic_window(store,'fixture',left,right,reader=self.client,
                    max_slices=budget,resume_pending=pending,defer_budget=True)
            return owner._collect_poll(kind,scope,floor,clock[0],collect,lambda:True,
                lambda:owner._dns_progress(provider,floor,clock[0]) if kind=='dns' else owner._traffic_progress(scope,floor,clock[0]),
                owner._save_dns_progress if kind=='dns' else owner._save_traffic_progress)
        for kind in calls:
            result=poll(kind);self.assertEqual(result['backfill_pending_windows'],0)
        self.assertEqual(store.db.execute('SELECT count(*) FROM dns').fetchone()[0],2)
        self.assertEqual(store.db.execute('SELECT inbound FROM traffic').fetchone()[0],100)
        before=[tuple(r) for r in store.db.execute('SELECT identity,ordinal,revision FROM dns')]
        for index in range(1,7):
            clock[0]=f'2026-10-08T00:0{index}:00Z'
            for kind in calls:
                calls[kind].clear();poll(kind)
                self.assertEqual(len(calls[kind]),1,'A completed backfill was replayed by an ordinary poll')
        self.assertEqual([tuple(r) for r in store.db.execute('SELECT identity,ordinal,revision FROM dns')],before)
        # A real restart reads only durable state. Its first current read spans
        # the offline interval and correction overlap before historical work.
        restarted=object.__new__(runtime.Collector);restarted.directory=owner.directory
        restarted.write_error=False;restarted.now=lambda:clock[0];owner=restarted
        clock[0]='2026-10-08T04:00:00Z'
        dns_rows[:]=[{**raw,'action':'blocked'}]
        self.fake.rows[0]['in']=135
        for kind in calls:
            calls[kind].clear();result=poll(kind)
            # The main DNS endpoint reads the two hours Recent DNS shows first,
            # then the older offline interval; traffic spans it in one read.
            first='2026-10-08T02:00:00Z' if kind=='dns' else '2026-10-08T00:04:00Z'
            self.assertEqual(calls[kind][0][:2],(first,clock[0]))
            if kind=='dns':self.assertEqual(calls[kind][1][2],[['2026-10-08T00:04:00Z','2026-10-08T02:00:00Z']])
            self.assertEqual(result['backfill_pending_windows'],0)
        # Pathweft fine rows are append-only: completed traffic history outside
        # the correction overlap is never re-read (2026-12-13 CPU regression).
        self.assertEqual(store.db.execute('SELECT inbound FROM traffic').fetchone()[0],100)
        self.assertEqual(store.db.execute('SELECT count(*) FROM dns').fetchone()[0],1)
        self.assertEqual(json.loads(store.db.execute('SELECT data FROM dns').fetchone()[0])['raw']['action'],'blocked')
        clock[0]='2026-10-08T04:59:59Z'
        for kind in calls:
            calls[kind].clear();poll(kind);self.assertEqual(len(calls[kind]),1)
        dns_rows.clear();clock[0]='2026-10-08T05:00:00Z';poll('dns')
        self.assertEqual(store.db.execute('SELECT count(*) FROM dns').fetchone()[0],0)
        self.assertEqual(store.db.execute('PRAGMA integrity_check').fetchone()[0],'ok')
        self.assertEqual(store.db.execute('PRAGMA user_version').fetchone()[0],4)

    def test_completed_traffic_backfill_is_never_reconciled_again(self):
        # Regression 2026-12-13: an hourly (and refresh-triggered) full-window
        # traffic reconciliation re-imported seven days of Pathweft rows.
        owner=object.__new__(runtime.Collector)
        owner.directory=self.root/'traffic-reconcile';owner.directory.mkdir()
        owner.write_error=False
        floor='2026-10-01T00:00:00Z';done='2026-10-08T00:00:00Z';later='2026-10-08T06:00:00Z'
        owner._save_poll_state('traffic',{'scope':'fixture','through':done,'reconciled_at':done,'recent':None})
        owner._save_traffic_progress({'scope':'fixture','start':floor,'end':done,'pending_windows':[]})
        for reconcile in (False,True):
            progress=owner._traffic_progress('fixture',floor,later,reconcile=reconcile)
            self.assertEqual(progress['pending_windows'],[],'A completed traffic backfill was restarted')
        # Unfinished work and a new scope still backfill.
        self.assertIsNone(owner._traffic_progress('other',floor,later)['pending_windows'])
        expired=owner._traffic_progress('fixture','2026-10-09T00:00:00Z','2026-10-16T00:00:00Z')
        self.assertIsNone(expired['pending_windows'])

    def test_main_endpoint_offline_gap_reads_visible_two_hours_newest_first(self):
        # Regression (2026-11-18): after a 37-hour collector outage the main
        # endpoint caught up oldest-first, so Recent DNS showed nothing for
        # queries minutes old while thousands of older slices were pending.
        end='2026-10-08T12:00:00Z';through='2026-10-06T23:00:00Z'
        owner=object.__new__(runtime.Collector)
        owner.directory=self.root/'visible';owner.directory.mkdir()
        owner.write_error=False;owner.now=lambda:end
        store=history.History(self.root/'visible-history',now=end);self.addCleanup(store.close)
        provider={'account_scope':'fixture','endpoint':'fixture','account_type':'personal','instance':'europe'}
        points={'2026-10-08T11:59:00Z':'newest.invalid','2026-10-08T10:30:00Z':'visible.invalid',
                '2026-10-07T00:00:00Z':'old.invalid'}
        calls=[]
        def fetch(left,right):
            calls.append((left,right));a,b=history.bounds(left,right)
            # Dense traffic: any window over thirty minutes hits the row cap.
            return {'source':'controld-activity-csv','endpoint_id':'fixture','truncated':b-a>1800*1000000,
                'collected_at_utc':end,'query_window':{'start_inclusive':left,'end_exclusive':right},
                'rows':[{'source':'controld-activity-csv','raw':{'timestamp':t,'endpointId':'fixture',
                    'question':q,'action':'blocked'}} for t,q in points.items() if a<=history.instant(t)<b]}
        def collect(left,right,budget,pending=None):
            return ingestion.dns_windows(store,'fixture','fixture',left,right,fetch,max_slices=budget,
                resume_pending=pending,defer_budget=True,newest_first=True)
        scope=history.digest(provider);floor='2026-10-01T12:00:00Z'
        owner._save_poll_state('dns',{'scope':scope,'through':through,'reconciled_at':through,'recent':None})
        owner._save_dns_progress({'scope':scope,'start':floor,'end':through,'pending_windows':[]})
        owner._collect_poll('dns',scope,floor,end,collect,lambda:True,
            lambda:owner._dns_progress(provider,floor,through),owner._save_dns_progress,request_budget=8)
        self.assertEqual(calls[0],('2026-10-08T10:00:00Z',end))
        self.assertTrue(all(history.instant(a)>=history.instant('2026-10-08T10:00:00Z') for a,_ in calls[:6]),
            'Older catch-up preceded the visible two hours')
        found={r[0] for r in store.db.execute("SELECT json_extract(data,'$.raw.question') FROM dns")}
        self.assertIn('newest.invalid',found);self.assertIn('visible.invalid',found)
        self.assertNotIn('old.invalid',found)
        saved=json.loads((owner.directory/'runtime-dns-poll.json').read_bytes())
        self.assertIn(['2026-10-06T22:58:00Z','2026-10-08T10:00:00Z'],saved['recent']['pending_windows'],
            'Older offline interval was discarded')

    def test_native_resume_subscription_is_hidden_and_unregisters_on_stop(self):
        import win32con
        import win32gui
        self.assertTrue(hasattr(self.collector,'lifecycle'),'Windows lifecycle event subscription missing')
        listener = self.collector.lifecycle
        self.assertEqual(listener.status()['state'],'subscribed')
        self.assertFalse(win32gui.IsWindowVisible(listener.hwnd))
        before = listener.status()['resume_events']
        # An actual message delivered to our native window is diagnostic wiring
        # evidence, not a claim that the physical machine slept/woke.
        win32gui.SendMessage(listener.hwnd,win32con.WM_POWERBROADCAST,18,0)
        self.assertEqual(listener.status()['resume_events'],before+1)
        self.assertEqual(self.collector.command('state')['state'],'disabled')
        handle = listener.hwnd
        self.collector.close()
        self.assertFalse(win32gui.IsWindow(handle))
        self.assertEqual(listener.status()['state'],'stopped')


if __name__ == '__main__':
    unittest.main()
