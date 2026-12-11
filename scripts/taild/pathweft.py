"""Read-only client for the Pathweft network monitor's documented local API.

Pathweft's LocalSystem service (pathweft-netd.exe) records per-second,
per-connection traffic and serves it over the named pipe
\\\\.\\pipe\\Pathweft.Network.v1 (one JSON request per line, one JSON response
per line; Pathweft docs/NETWORK-MONITOR.md section 5). TailD only sends the
read operations `rows_range`, `apps` and `gaps`. It never sends Protect or any
other changing operation.
"""

import hashlib
import ipaddress
import json
import math
import ntpath
import os
from datetime import datetime, timezone

import controld

SOURCE = 'pathweft-network-v1'
PIPE = r'\\.\pipe\Pathweft.Network.v1'
SERVICE = 'PathweftNetwork'
SERVICE_BINARY = 'pathweft-netd.exe'
# The service answers at most 10,000 rows or app records per request.
MAX_ROWS = 10000
RESPONSE_BYTES = 64 * 1024 * 1024
# Logical names inside the traffic catalog. There are no source files: the
# service owns its store and TailD reads only through the pipe.
FINE = SOURCE + ':fine'
APPS = SOURCE + ':apps'
GAP_REASONS = ('lost_events', 'service_stopped', 'sleep', 'clock_change')


class PathweftError(RuntimeError):
    pass


def _server_pid(handle):
    """Process id of the server end of a connected pipe."""
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    pid = wintypes.ULONG()
    if not kernel.GetNamedPipeServerProcessId(wintypes.HANDLE(handle), ctypes.byref(pid)):
        raise PathweftError('Cannot identify the Pathweft pipe server')
    return pid.value


def _service_pid():
    """Process id of the running PathweftNetwork service (query rights only)."""
    import pywintypes
    import win32service
    try:
        manager = win32service.OpenSCManager(None, None, win32service.SC_MANAGER_CONNECT)
        try:
            service = win32service.OpenService(manager, SERVICE, win32service.SERVICE_QUERY_STATUS)
            try:
                status = win32service.QueryServiceStatusEx(service)
            finally:
                win32service.CloseServiceHandle(service)
        finally:
            win32service.CloseServiceHandle(manager)
    except pywintypes.error:
        raise PathweftError('Pathweft network monitor is not running') from None
    if status['CurrentState'] != win32service.SERVICE_RUNNING or not status['ProcessId']:
        raise PathweftError('Pathweft network monitor is not running')
    return status['ProcessId']


def installed_service():
    """The installed Pathweft network service binary and its file version."""
    if os.name != 'nt':
        raise PathweftError('Pathweft network monitor requires Windows')
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'SYSTEM\CurrentControlSet\Services\\' + SERVICE) as key:
            image = winreg.QueryValueEx(key, 'ImagePath')[0]
    except OSError:
        raise PathweftError('Pathweft network monitor is not installed') from None
    image = image.strip()
    binary = image[1:image.index('"', 1)] if image.startswith('"') else image.split(' ')[0]
    if ntpath.basename(binary).lower() != SERVICE_BINARY or not os.path.isfile(binary):
        raise PathweftError('Unrecognized Pathweft network service')
    version = 'unknown'
    try:
        import win32api
        info = win32api.GetFileVersionInfo(binary, '\\')
        version = '%d.%d.%d.%d' % (info['FileVersionMS'] >> 16, info['FileVersionMS'] & 0xffff,
                                   info['FileVersionLS'] >> 16, info['FileVersionLS'] & 0xffff)
    except Exception:
        pass
    return binary, version


class PipeTransport:
    """One request per connection, to the verified installed service only."""

    def __init__(self):
        self.binary, self.version = installed_service()

    def __call__(self, request):
        import pywintypes
        import win32con
        import win32file
        try:
            handle = win32file.CreateFile(PIPE, win32con.GENERIC_READ | win32con.GENERIC_WRITE, 0, None,
                                          win32con.OPEN_EXISTING, 0, None)
        except pywintypes.error:
            raise PathweftError('Pathweft network monitor is not running') from None
        try:
            # The registered service binary was verified at construction; the
            # pipe must be served by that running service's own process.
            if _server_pid(int(handle)) != _service_pid():
                raise PathweftError('Pathweft pipe is not served by the installed network service')
            win32file.WriteFile(handle, (json.dumps(request, separators=(',', ':')) + '\n').encode())
            data = b''
            while not data.endswith(b'\n'):
                _, chunk = win32file.ReadFile(handle, 1024 * 1024)
                if not chunk:
                    break
                data += chunk
                if len(data) > RESPONSE_BYTES:
                    raise PathweftError('Pathweft response exceeds the read budget')
        except pywintypes.error:
            raise PathweftError('Pathweft network monitor read failed') from None
        finally:
            handle.Close()
        return data


class Client:
    def __init__(self, transport=None):
        self.transport = transport if transport is not None else PipeTransport()
        self.version = getattr(self.transport, 'version', 'unknown')

    def call(self, op, **arguments):
        raw = self.transport({'v': 1, 'op': op, **arguments})
        try:
            response = json.loads(raw)
        except (TypeError, ValueError, UnicodeError):
            raise PathweftError('Invalid Pathweft response') from None
        if not isinstance(response, dict) or response.get('v') != 1:
            raise PathweftError('Unsupported Pathweft API version')
        if response.get('ok') is not True:
            raise PathweftError('Pathweft refused the read: ' + str(response.get('error', 'unknown error'))[:200])
        return response


def _seconds(value):
    try:
        return controld._utc(value).timestamp()
    except controld.ControlDError:
        raise PathweftError('Expected Pathweft RFC 3339 UTC query bounds') from None


def _epoch(value):
    if value is None:
        return None
    seconds = _seconds(value)
    if seconds != int(seconds):
        raise PathweftError('Invalid Pathweft timestamp')
    return int(seconds)


def physical_identity(path):
    """Stable identity of a logical Pathweft store; the service owns the files."""
    if path not in (FINE, APPS):
        raise PathweftError('Unknown Pathweft source')
    return {'service': SERVICE, 'api': 1, 'store': path.rsplit(':', 1)[1]}


def discover(client=None):
    """Catalog in the traffic-source shape: one logical fine-tier store."""
    client = client or Client()
    now = int(datetime.now(timezone.utc).timestamp())
    probe = client.call('rows_range', start=now - 1, end=now, limit=1)
    retained = _epoch(probe.get('retention_from'))
    return {'directory': SOURCE, 'main_database': APPS, 'version': client.version,
            'databases': [{'path': FINE, 'timestamp': now if retained is None else retained,
                           'expire_time': 0, 'present': True}]}


def _application(record):
    path = record.get('path')
    if isinstance(path, str) and path and '\x00' not in path and ntpath.isabs(path):
        return path, 'pathweft-executable-path'
    return None, 'pathweft-' + str(record.get('kind') or 'unknown') + '-without-path'


def read_traffic(stats_db, main_db, start, end, limit=1000, *, client=None):
    if stats_db != FINE or main_db != APPS:
        raise PathweftError('Select the Pathweft fine-tier store')
    since, until = _seconds(start), _seconds(end)
    if since >= until or isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_ROWS:
        raise PathweftError('Expected ascending query bounds and a row limit from 1 to 10000')
    client = client or Client()
    first, last = math.ceil(since), math.ceil(until)
    rows = []
    if first < last:
        result = client.call('rows_range', start=first, end=last, limit=limit)
    else:
        result = {'rows': [], 'truncated': False, 'gaps': []}
    raw_rows, gaps = result.get('rows'), result.get('gaps')
    if not isinstance(raw_rows, list) or not isinstance(gaps, list) or type(result.get('truncated')) is not bool:
        raise PathweftError('Invalid Pathweft rows response')
    ids = sorted({row.get('app') for row in raw_rows if isinstance(row, dict) and type(row.get('app')) is int})
    applications = {}
    if ids:
        listed = client.call('apps', ids=ids)
        if not isinstance(listed.get('apps'), list):
            raise PathweftError('Invalid Pathweft apps response')
        for record in listed['apps']:
            if isinstance(record, dict) and type(record.get('id')) is int:
                applications[record['id']] = record
    for raw in raw_rows:
        if not isinstance(raw, dict):
            raise PathweftError('Invalid Pathweft row')
        identifier, app, port, incoming, outgoing = (raw.get(k) for k in ('id', 'app', 'port', 'in', 'out'))
        if any(type(v) is not int for v in (identifier, app, port, incoming, outgoing)):
            raise PathweftError('Invalid Pathweft integer columns')
        if not 0 <= port <= 65535 or min(incoming, outgoing) < 0:
            raise PathweftError('Invalid Pathweft port or network-byte counter')
        timestamp = _epoch(raw.get('t'))
        if not first <= timestamp < last:
            raise PathweftError('Pathweft row is outside the requested window')
        try:
            destination = str(ipaddress.ip_address(raw.get('ip')))
        except ValueError:
            raise PathweftError('Invalid Pathweft remote address') from None
        record = applications.get(app)
        if record is None:
            path, status, digest = None, 'missing-application-record', None
        else:
            path, status = _application(record)
            digest = hashlib.sha256(json.dumps(record, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        rows.append({'timestamp_utc': datetime.fromtimestamp(timestamp, timezone.utc).isoformat(),
                     'timestamp_raw': timestamp, 'application_id': app,
                     'application_path': path, 'application_status': status,
                     'application_name': record.get('name') if record else None,
                     'application_service': record.get('service') if record else None,
                     'destination_ip': destination, 'destination_status': 'pathweft-remote-address',
                     'destination_port': port, 'inbound_bytes': incoming, 'outbound_bytes': outgoing,
                     'protocol_raw': raw.get('proto'), 'flags_raw': None, 'threat_level_raw': None,
                     'interface_class': raw.get('iface'), 'dns_name': raw.get('dns'), 'dns_match': raw.get('dns_match'),
                     'provenance': {'service': SOURCE, 'table': 'fine', 'rowid': identifier,
                                    'application_blob_sha256': digest,
                                    'remote_host_blob_sha256': hashlib.sha256(destination.encode()).hexdigest(),
                                    'raw_row_sha256': hashlib.sha256(json.dumps(raw, sort_keys=True).encode()).hexdigest()}})
    source_gaps = []
    for gap in gaps:
        if (not isinstance(gap, list) or len(gap) != 3 or not isinstance(gap[2], str)):
            raise PathweftError('Invalid Pathweft gap')
        left, right = max(_epoch(gap[0]), first), min(_epoch(gap[1]), last)
        if left < right:
            source_gaps.append({'start': datetime.fromtimestamp(left, timezone.utc).isoformat(),
                                'end': datetime.fromtimestamp(right, timezone.utc).isoformat(),
                                'reason': gap[2] if gap[2] in GAP_REASONS else 'other'})
    return {'source': SOURCE, 'collected_at_utc': controld.utc_now().isoformat(),
            'generation': {'traffic_database': physical_identity(FINE), 'application_database': physical_identity(APPS)},
            'query_window': {'start_inclusive': start, 'end_exclusive': end},
            'byte_attribution': 'application-connection-second',
            'consistency': 'single-service-snapshot-per-request',
            'complete_coverage': result.get('complete_coverage'),
            'truncated': result['truncated'], 'rows': rows, 'source_gaps': source_gaps,
            'unsupported_address_rows': 0}


class LocalSource:
    """Same catalog/read interface as the reader pipe client, for on-demand CLI use."""

    def __init__(self, client=None):
        self.client = client

    def _client(self):
        if self.client is None:
            self.client = Client()
        return self.client

    def discover(self, directory=None):
        if directory is not None:
            raise PathweftError('Pathweft has no source directory override')
        return discover(self._client())

    def physical_identity(self, path):
        return physical_identity(path)

    def read_traffic(self, stats_db, main_db, start, end, limit):
        return read_traffic(stats_db, main_db, start, end, limit, client=self._client())


def main(argv=None):
    import argparse
    import sys
    parser = argparse.ArgumentParser(description='Read Pathweft per-connection traffic for one UTC window.')
    parser.add_argument('--start', required=True)
    parser.add_argument('--end', required=True)
    parser.add_argument('--limit', type=int, default=MAX_ROWS)
    parser.add_argument('--output', help='New private JSON outside the repository; never overwritten')
    args = parser.parse_args(argv)
    try:
        data = read_traffic(FINE, APPS, args.start, args.end, args.limit)
        if args.output:
            controld.export_private(args.output, data)
        print(json.dumps({'source': data['source'], 'row_count': len(data['rows']),
                          'truncated': data['truncated'], 'source_gaps': len(data['source_gaps'])}))
        return 0
    except (PathweftError, controld.ControlDError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
