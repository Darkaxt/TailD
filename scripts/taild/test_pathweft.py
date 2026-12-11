from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

try:
    import pathweft
except ModuleNotFoundError:
    pathweft = None


def stamp(seconds):
    return datetime.fromtimestamp(seconds, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def seconds(value):
    if isinstance(value, int):
        return value
    return int(datetime.fromisoformat(value.replace('Z', '+00:00')).timestamp())


class FakePathweft:
    """The Pathweft network service's read operations over an in-memory fine tier.

    Answers exactly like pathweft-netd's `rows_range`, `apps` and `gaps`
    (Pathweft native/pathweft-network/src/api.rs): rows ordered by id, `limit`
    plus one decides truncation, gaps overlap the range.
    """
    version = 'fake-1.0'

    def __init__(self):
        self.rows, self.apps, self.gaps, self.requests = [], {}, [], []
        self.retention_from = None
        self.fail = None

    def add_app(self, ident, path=r'C:\Synthetic\example.exe', kind='exe', name='example.exe'):
        self.apps[ident] = {'id': ident, 'key': 'synthetic-' + str(ident), 'kind': kind, 'name': name, 'path': path,
                            'publisher': None, 'product': None, 'version': None, 'sha256': None, 'service': None,
                            'signed': False, 'first_seen': stamp(0), 'last_seen': stamp(0)}

    def add_row(self, timestamp, ip='198.51.100.12', incoming=100, outgoing=20, *, app=42, port=443, proto='tcp'):
        row = {'id': len(self.rows) + 1, 't': stamp(timestamp), 'app': app, 'ip': ip, 'port': port, 'proto': proto,
               'iface': 'physical', 'in': incoming, 'out': outgoing, 'dns': None, 'dns_match': None}
        self.rows.append(row)
        return row

    def __call__(self, request):
        self.requests.append(request)
        if self.fail is not None:
            raise self.fail
        op = request['op']
        if op == 'rows_range':
            start, end, limit = seconds(request['start']), seconds(request['end']), request.get('limit', 1000)
            hits = [r for r in self.rows if start <= seconds(r['t']) < end and r['id'] > request.get('after', 0)]
            hits.sort(key=lambda r: r['id'])
            first = min((seconds(r['t']) for r in self.rows), default=None)
            body = {'rows': hits[:limit], 'truncated': len(hits) > limit,
                    'next_after': hits[:limit][-1]['id'] if hits else None,
                    'retention_from': self.retention_from or (stamp(first) if first is not None else None),
                    'complete_coverage': True,
                    'gaps': [g for g in self.gaps if seconds(g[1]) > start and seconds(g[0]) < end]}
        elif op == 'apps':
            body = {'apps': [self.apps[i] for i in request['ids'] if i in self.apps], 'truncated': False}
        elif op == 'gaps':
            body = {'gaps': self.gaps}
        else:
            body = None
        response = {'v': 1, 'ok': False, 'error': 'unknown op ' + op} if body is None else {'v': 1, 'ok': True, **body}
        return json.dumps(response).encode() + b'\n'


class PathweftTest(unittest.TestCase):
    """Shared fixture: one app (id 42) and one row at 1791391001."""
    START, END = '2026-10-07T16:36:40Z', '2026-10-07T16:36:43Z'

    def setUp(self):
        self.assertIsNotNone(pathweft, 'Pathweft traffic source is not implemented')
        self.tmp = tempfile.TemporaryDirectory(prefix='taild-reader-test-',
                                              dir='D:/Temp' if Path('D:/Temp').is_dir() else None)
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fake = FakePathweft()
        self.fake.add_app(42)
        self.client = pathweft.Client(self.fake)
        self.add_row(1791391001)

    def add_row(self, timestamp, address=None, incoming=100, outgoing=20):
        return self.fake.add_row(timestamp, '198.51.100.12' if address is None else address, incoming, outgoing)

    def read(self, **options):
        return pathweft.read_traffic(pathweft.FINE, pathweft.APPS, self.START, self.END, client=self.client, **options)

    def test_row_application_and_provenance(self):
        result = self.read()
        row = result['rows'][0]
        self.assertEqual(result['source'], 'pathweft-network-v1')
        self.assertEqual(row['application_id'], 42)
        self.assertEqual(row['application_path'], r'C:\Synthetic\example.exe')
        self.assertEqual(row['destination_ip'], '198.51.100.12')
        self.assertEqual((row['destination_port'], row['protocol_raw']), (443, 'tcp'))
        self.assertEqual((row['inbound_bytes'], row['outbound_bytes']), (100, 20))
        self.assertEqual(row['timestamp_utc'], '2026-10-07T16:36:41+00:00')
        self.assertEqual(row['provenance']['rowid'], 1)
        self.assertEqual(row['provenance']['remote_host_blob_sha256'], hashlib.sha256(b'198.51.100.12').hexdigest())
        self.assertEqual(result['generation'], {'traffic_database': pathweft.physical_identity(pathweft.FINE),
                                                'application_database': pathweft.physical_identity(pathweft.APPS)})
        # Only read operations are ever sent.
        self.assertEqual({r['op'] for r in self.fake.requests}, {'rows_range', 'apps'})
        self.assertTrue(all(r['v'] == 1 for r in self.fake.requests))

    def test_half_open_window_and_explicit_truncation(self):
        self.add_row(1791391002)
        self.add_row(1791391003)
        result = self.read(limit=1)
        self.assertTrue(result['truncated'])
        self.assertEqual(len(result['rows']), 1)
        self.assertEqual(len(self.read()['rows']), 2)

    def test_ipv6_address_is_canonical(self):
        self.add_row(1791391002, address='2001:DB8::0001')
        self.assertEqual(self.read()['rows'][1]['destination_ip'], '2001:db8::1')

    def test_invalid_rows_reject_the_whole_read(self):
        for field, value in (('in', -1), ('port', 70000), ('ip', 'not-an-address'), ('app', 'x'), ('t', '2026-10-07T16:36:41.5Z')):
            with self.subTest(field=field):
                row = self.add_row(1791391002)
                row[field] = value
                with self.assertRaises(pathweft.PathweftError):
                    self.read()
                self.fake.rows.pop()

    def test_application_without_path_is_not_fabricated(self):
        self.fake.add_app(7, path=None, kind='system', name='System')
        self.fake.add_row(1791391002, app=7)
        self.fake.add_row(1791391002, app=99)
        rows = self.read()['rows']
        self.assertEqual((rows[1]['application_path'], rows[1]['application_status']), (None, 'pathweft-system-without-path'))
        self.assertEqual(rows[1]['application_name'], 'System')
        self.assertEqual((rows[2]['application_path'], rows[2]['application_status']), (None, 'missing-application-record'))

    def test_service_gaps_are_clipped_to_the_window(self):
        self.fake.gaps.append(['2026-10-07T16:36:00Z', '2026-10-07T16:36:42Z', 'service_stopped'])
        self.fake.gaps.append(['2026-10-07T16:36:42Z', '2026-10-07T16:37:00Z', 'something_new'])
        gaps = self.read()['source_gaps']
        self.assertEqual([(g['start'], g['end'], g['reason']) for g in gaps],
                         [('2026-10-07T16:36:40+00:00', '2026-10-07T16:36:42+00:00', 'service_stopped'),
                          ('2026-10-07T16:36:42+00:00', '2026-10-07T16:36:43+00:00', 'other')])

    def test_refusal_and_bad_responses_are_errors(self):
        for answer in (b'{"v":1,"ok":false,"error":"boom"}\n', b'{"v":2,"ok":true}\n', b'not json'):
            with self.subTest(answer=answer), self.assertRaises(pathweft.PathweftError):
                pathweft.Client(lambda request: answer).call('rows_range', start=0, end=1)

    def test_invalid_window_limit_and_store(self):
        for start, end, limit in ((self.END, self.START, 1), (self.START, self.END, 0), (self.START, self.END, 10001),
                                  ('2026-10-07', self.END, 1), (self.START, self.END, True)):
            with self.subTest(start=start, limit=limit), self.assertRaises(pathweft.PathweftError):
                pathweft.read_traffic(pathweft.FINE, pathweft.APPS, start, end, limit, client=self.client)
        with self.assertRaises(pathweft.PathweftError):
            pathweft.read_traffic('C:/elsewhere.db', pathweft.APPS, self.START, self.END, client=self.client)

    def test_discover_reports_retention_as_the_one_logical_store(self):
        catalog = pathweft.discover(self.client)
        self.assertEqual(catalog['main_database'], pathweft.APPS)
        self.assertEqual(catalog['databases'], [{'path': pathweft.FINE, 'timestamp': 1791391001, 'expire_time': 0, 'present': True}])
        self.assertEqual(catalog['version'], 'fake-1.0')


if __name__ == '__main__':
    unittest.main()
