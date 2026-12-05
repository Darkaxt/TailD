"""Explicit owning-user desktop launcher; no install, startup entry or elevation."""
import argparse
import ctypes
from ctypes import wintypes
from pathlib import Path
import subprocess
import sys
import threading
import time

import history
import reader


# The tray serializes clicks on this launcher's exit; a slow collector must not
# keep it alive (2026-12-05: a 10 GB history left every tray click ignored).
CLOSE_TIMEOUT = 3
COLLECTOR_EXIT_TIMEOUT = 10


def detach(instance, worker, *, timeout=CLOSE_TIMEOUT, exit_timeout=COLLECTOR_EXIT_TIMEOUT):
    """Tell the collector the window closed, bounded; never wait indefinitely."""
    client=reader.PipeClient(instance)
    outcome={}
    def request():
        try:outcome['detached']=client.request({'op':'window-closed'})
        except reader.ReaderError:outcome['error']=True
    thread=threading.Thread(target=request,daemon=True,name='taild-window-closed')
    thread.start();thread.join(timeout)
    try:
        if worker is None:return
        if 'detached' in outcome and not outcome['detached']['collector_continues']:
            # A disabled runtime stops by itself; it does not need this launcher.
            try:worker.wait(exit_timeout)
            except subprocess.TimeoutExpired:pass
        elif worker.poll() is not None:worker.wait()
    finally:
        # Closing sets the client's stop event, aborting a still-pending request.
        client.close()
        thread.join(timeout)


def activate_existing(shell, instance):
    """Restore this owner's exact native instance without touching collector IPC."""
    import win32api, win32con, win32gui, win32process, win32security
    get_property = ctypes.WinDLL('user32', use_last_error=True).GetPropW
    get_property.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
    get_property.restype = wintypes.HANDLE
    query_image = ctypes.WinDLL('kernel32', use_last_error=True).QueryFullProcessImageNameW
    query_image.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
    query_image.restype = wintypes.BOOL
    owner = reader.current_sid()
    found = []

    def inspect(window, _):
        # A hidden window of this exact instance is still the live owner (its
        # mutex blocks a second shell); restore it instead of reporting nothing.
        # A closing window drops this title first, so it is never resurrected.
        if found:
            return True
        if win32gui.GetWindowText(window) != 'TailD · Network analytics':
            return True
        if get_property(window, 'Darkaxt.TailD.Instance.' + instance) != 1:
            return True
        process = token = None
        try:
            _, pid = win32process.GetWindowThreadProcessId(window)
            process = win32api.OpenProcess(0x1000, False, pid)
            name = ctypes.create_unicode_buffer(32768)
            size = wintypes.DWORD(len(name))
            if not query_image(int(process), 0, name, ctypes.byref(size)):
                raise reader.ReaderError('unavailable')
            actual = Path(name.value).resolve(strict=True)
            if str(actual).casefold() != str(shell).casefold():
                return True
            token = win32security.OpenProcessToken(process, win32con.TOKEN_QUERY)
            sid = win32security.GetTokenInformation(token, win32security.TokenUser)[0]
            if win32security.ConvertSidToStringSid(sid) != owner:
                return True
            found.append((window, pid, process))
            process = None  # Keep the verified process identity alive through activation.
            return True
        finally:
            if token is not None: token.Close()
            if process is not None: process.Close()

    try:
        win32gui.EnumWindows(inspect, None)
        if not found:
            return False
        window, pid, _ = found[0]
        if win32process.GetWindowThreadProcessId(window)[1] != pid:
            raise reader.ReaderError('unavailable')
        if not win32gui.IsWindowVisible(window):
            win32gui.ShowWindow(window, win32con.SW_SHOW)
        if win32gui.IsIconic(window):
            win32gui.ShowWindow(window, win32con.SW_RESTORE)
        win32gui.SetForegroundWindow(window)
        return True
    finally:
        for _, _, process in found: process.Close()


def server_pid(instance):
    import win32file, win32con, win32api
    handle = win32file.CreateFile(reader.pipe_name(instance),reader.CLIENT_ACCESS,0,None,
        win32con.OPEN_EXISTING,win32con.SECURITY_SQOS_PRESENT|0x10000,None)
    try:
        pid=ctypes.c_ulong()
        api=ctypes.WinDLL('kernel32',use_last_error=True)
        api.GetNamedPipeServerProcessId.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)]
        api.GetNamedPipeServerProcessId.restype=wintypes.BOOL
        if not api.GetNamedPipeServerProcessId(int(handle),ctypes.byref(pid)):
            raise reader.ReaderError('unavailable')
        return pid.value
    finally:
        win32api.CloseHandle(handle)


def ensure_collector(home, reader_instance, instance, cli=None, *, background=False):
    """Serialize the two real launch paths until the exact collector is ready."""
    import pywintypes, win32api, win32event, win32security
    owner=reader.current_sid()
    sa=pywintypes.SECURITY_ATTRIBUTES()
    sa.SECURITY_DESCRIPTOR=win32security.ConvertStringSecurityDescriptorToSecurityDescriptor(
        'D:P(A;;GA;;;SY)(A;;GA;;;'+owner+')',win32security.SDDL_REVISION_1)
    gate=win32event.CreateMutex(sa,False,'Local\\Darkaxt.TailD.Startup.'+instance)
    outcome=win32event.WaitForSingleObject(gate,win32event.INFINITE)
    if outcome not in (win32event.WAIT_OBJECT_0,win32event.WAIT_ABANDONED):
        win32api.CloseHandle(gate)
        raise reader.ReaderError('startup-failed')
    try:
        return _ensure_collector(home,reader_instance,instance,cli,background,sa)
    finally:
        win32event.ReleaseMutex(gate)
        win32api.CloseHandle(gate)


def _ensure_collector(home, reader_instance, instance, cli, background, security):
    import pywintypes, win32api, win32event
    frozen=getattr(sys,'frozen',False)
    pythonw=Path(sys.executable).resolve(strict=True) if frozen else Path(sys.executable).with_name('pythonw.exe').resolve(strict=True)
    worker=None
    try:
        pid=server_pid(instance)
    except pywintypes.error as error:
        if background and error.winerror==231:
            # An attached native window holds this exact owner's control pipe.
            # Do not interrupt it, wait for it to close or spawn another writer.
            return None,None
        if error.winerror!=2:
            raise reader.ReaderError('unavailable') from None
        ready_name='Local\\Darkaxt.TailD.Ready.'+instance
        ready=win32event.CreateEvent(security,True,False,ready_name)
        win32event.ResetEvent(ready)
        try:
            command=[str(pythonw),*(['collector'] if frozen else ['-B',str(Path(__file__).with_name('runtime.py'))]),'run',
                '--history',str(home),'--reader-instance',reader_instance,'--instance',instance,'--ready-event',ready_name]
            if cli:command+=['--cli',cli]
            worker=subprocess.Popen(command,creationflags=subprocess.CREATE_NO_WINDOW,
                cwd=pythonw.parent if frozen else None)
            result=win32event.WaitForMultipleObjects([ready,int(worker._handle)],False,win32event.INFINITE)
            if result!=win32event.WAIT_OBJECT_0:
                worker.wait()
                raise reader.ReaderError('startup-failed')
            pid=worker.pid
        finally:
            win32api.CloseHandle(ready)
    return pid,worker


def wait_process(pid):
    """Exit code of an existing collector this launcher did not spawn, or None."""
    import pywintypes, win32api, win32con, win32event, win32process
    try:process=win32api.OpenProcess(win32con.SYNCHRONIZE|0x1000,False,pid)
    except pywintypes.error:return None
    try:
        win32event.WaitForSingleObject(process,win32event.INFINITE)
        return win32process.GetExitCodeProcess(process)
    finally:process.Close()


def supervise(home, reader_instance, instance, cli, *, enabled, wait_stop, initial_delay=30, maximum_delay=900):
    """Keep enabled background collection alive across unexpected collector exits.

    A clean exit (explicit stop, update stop, collection disabled) ends
    supervision. A defect exit is relaunched after a bounded exponential
    backoff that stays update-cooperative. Regression 2026-11-18: a collector
    that failed shortly after an upgrade stayed dead for 37 hours.
    """
    delay=initial_delay
    while True:
        pid,worker=ensure_collector(home,reader_instance,instance,cli,background=True)
        started=time.monotonic()
        code=worker.wait() if worker is not None else wait_process(pid) if pid is not None else None
        if code==0:return 0
        if code is None:pause=initial_delay  # Attached window or vanished owner: recheck.
        else:
            if time.monotonic()-started>=600:delay=initial_delay
            pause=delay;delay=min(delay*2,maximum_delay)
        if wait_stop(pause) or not enabled():return 0


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shell',required=True)
    parser.add_argument('--history',required=True)
    parser.add_argument('--reader-instance',required=True)
    parser.add_argument('--cli')
    parser.add_argument('--debug-port',type=int)
    parser.add_argument('--validation-ready-event',help='Debug host readiness event; ignored by release host')
    args=parser.parse_args(argv)
    home=history.private_directory(args.history)
    instance='owner-'+history.digest([reader.current_sid(),str(home).casefold()])[:32]
    shell=Path(args.shell).resolve(strict=True)
    if activate_existing(shell, instance):
        return 0
    pid,worker=ensure_collector(home,args.reader_instance,instance,args.cli)
    command=[str(shell),'--instance',instance,'--collector-pid',str(pid),'--user-data',str(home/'ui-cache')]
    if args.debug_port:command+=['--debug-port',str(args.debug_port)]
    if args.validation_ready_event:
        if args.validation_ready_event!='Local\\Darkaxt.TailD.UIReady.'+instance:
            raise reader.ReaderError('invalid-ready-event')
        command+=['--validation-ready-event',args.validation_ready_event]
    try:
        return subprocess.run(command,creationflags=subprocess.CREATE_NO_WINDOW).returncode
    finally:
        # The native connection owns ordinary closure; launch failure must also
        # release a disabled runtime. Enabled collection remains intentional.
        detach(instance,worker)


if __name__=='__main__':
    raise SystemExit(main())
