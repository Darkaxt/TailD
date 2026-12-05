"""Existing-window activation must not probe an occupied analytics pipe."""
import unittest
import os
import threading
import uuid
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch, Mock

import desktop


class DesktopActivationTest(unittest.TestCase):
    @unittest.skipUnless(os.name=='nt','Windows owning-user startup')
    def test_frozen_collector_child_uses_its_installed_working_directory(self):
        import pywintypes,win32event
        executable=Path(sys.executable).resolve(strict=True)
        worker=Mock(pid=42,_handle=1)
        with patch.object(sys,'frozen',True,create=True), \
             patch.object(desktop,'server_pid',side_effect=pywintypes.error(2,'CreateFile','missing')), \
             patch.object(desktop.subprocess,'Popen',return_value=worker) as launch, \
             patch.object(win32event,'WaitForMultipleObjects',return_value=win32event.WAIT_OBJECT_0):
            result=desktop._ensure_collector(executable.parent,'reader','startup-cwd-'+uuid.uuid4().hex,None,True,None)
        self.assertEqual(result,(42,worker))
        self.assertEqual(launch.call_args.kwargs['cwd'],executable.parent)
        self.assertEqual(launch.call_args.args[0][:3],[str(executable),'collector','run'])

    @unittest.skipUnless(os.name=='nt','Windows launch serialization')
    def test_background_and_desktop_share_startup_gate_and_release_on_failure(self):
        import win32event
        entered,release,second_waiting=(threading.Event() for _ in range(3))
        original_wait=win32event.WaitForSingleObject
        calls=[];errors=[];results=[]
        def wait(handle,interval):
            if threading.current_thread().name=='second-launch':second_waiting.set()
            return original_wait(handle,interval)
        def ensure(*args):
            calls.append(args[4])
            if len(calls)==1:entered.set();release.wait()
            else:self.assertTrue(release.is_set(),'Concurrent launch bypassed the startup gate')
            return 42,None
        instance='startup-unit-'+uuid.uuid4().hex
        def launch(background):
            try:results.append(desktop.ensure_collector(Path('D:/Temp'), 'reader',instance,background=background))
            except BaseException as error:errors.append(error)
        first=threading.Thread(target=launch,args=(True,))
        second=threading.Thread(target=launch,args=(False,),name='second-launch')
        try:
            with patch.object(desktop,'_ensure_collector',ensure),patch.object(win32event,'WaitForSingleObject',wait):
                first.start();entered.wait();second.start();second_waiting.wait()
                self.assertEqual(calls,[True])
                release.set();first.join();second.join()
            self.assertEqual(errors,[]);self.assertEqual(results,[(42,None),(42,None)])
            with patch.object(desktop,'_ensure_collector',side_effect=desktop.reader.ReaderError('startup-failed')):
                with self.assertRaises(desktop.reader.ReaderError):
                    desktop.ensure_collector(Path('D:/Temp'),'reader',instance)
            with patch.object(desktop,'_ensure_collector',return_value=(43,None)):
                self.assertEqual(desktop.ensure_collector(Path('D:/Temp'),'reader',instance),(43,None))
        finally:
            release.set()
            for thread in (first,second):
                if thread.ident is not None:thread.join()

    def test_activation_binds_instance_owner_path_and_process_identity(self):
        shell = Path(__file__).resolve()
        for scenario in ('valid', 'other-instance', 'other-path', 'other-owner', 'pid-changed'):
            with self.subTest(scenario=scenario):
                process = Mock()
                process.__int__ = Mock(return_value=91)
                token = Mock()
                gui = Mock()
                gui.IsWindowVisible.return_value = True
                gui.GetWindowText.return_value = 'TailD · Network analytics'
                gui.IsIconic.return_value = True
                gui.EnumWindows.side_effect = lambda callback, arg: callback(12, arg)
                native = Mock()
                native.GetPropW.return_value = 0 if scenario == 'other-instance' else 1
                def query(_handle, _flags, name, _size):
                    name.value = str(shell.parent) if scenario == 'other-path' else str(shell)
                    return True
                native.QueryFullProcessImageNameW.side_effect = query
                security = Mock()
                security.OpenProcessToken.return_value = token
                security.GetTokenInformation.return_value = ['sid-object']
                security.ConvertSidToStringSid.return_value = 'other' if scenario == 'other-owner' else 'owner'
                api = Mock()
                api.OpenProcess.return_value = process
                processes = Mock()
                processes.GetWindowThreadProcessId.side_effect = [(1, 43), (1, 99 if scenario == 'pid-changed' else 43)]
                modules = {'win32api': api, 'win32gui': gui, 'win32process': processes,
                    'win32security': security, 'win32con': SimpleNamespace(TOKEN_QUERY=8, SW_RESTORE=9)}
                with patch.dict(sys.modules, modules), \
                     patch.object(desktop.ctypes, 'WinDLL', return_value=native, create=True), \
                     patch.object(desktop.reader, 'current_sid', return_value='owner'):
                    if scenario == 'pid-changed':
                        with self.assertRaises(desktop.reader.ReaderError):
                            desktop.activate_existing(shell, 'owner-instance')
                    else:
                        self.assertEqual(desktop.activate_existing(shell, 'owner-instance'), scenario == 'valid')
                if scenario == 'valid':
                    gui.ShowWindow.assert_called_once_with(12, 9)
                    gui.SetForegroundWindow.assert_called_once_with(12)
                else:
                    gui.ShowWindow.assert_not_called()
                    gui.SetForegroundWindow.assert_not_called()
                if scenario != 'other-instance':
                    process.Close.assert_called_once()
                native.GetPropW.assert_called_once_with(12, 'Darkaxt.TailD.Instance.owner-instance')

    def test_hidden_instance_window_is_shown_not_relaunched(self):
        # Regression (2026-12-05): a hidden live shell held the per-user mutex,
        # so every tray click launched a second shell that exited silently.
        shell = Path(__file__).resolve()
        process = Mock();process.__int__ = Mock(return_value=91)
        gui = Mock()
        gui.IsWindowVisible.return_value = False
        gui.GetWindowText.return_value = 'TailD · Network analytics'
        gui.IsIconic.return_value = False
        gui.EnumWindows.side_effect = lambda callback, arg: callback(12, arg)
        native = Mock();native.GetPropW.return_value = 1
        def query(_handle, _flags, name, _size):
            name.value = str(shell);return True
        native.QueryFullProcessImageNameW.side_effect = query
        security = Mock();security.GetTokenInformation.return_value = ['sid'];security.ConvertSidToStringSid.return_value = 'owner'
        api = Mock();api.OpenProcess.return_value = process
        processes = Mock();processes.GetWindowThreadProcessId.return_value = (1, 43)
        modules = {'win32api': api, 'win32gui': gui, 'win32process': processes, 'win32security': security,
            'win32con': SimpleNamespace(TOKEN_QUERY=8, SW_RESTORE=9, SW_SHOW=5)}
        with patch.dict(sys.modules, modules), \
             patch.object(desktop.ctypes, 'WinDLL', return_value=native, create=True), \
             patch.object(desktop.reader, 'current_sid', return_value='owner'):
            self.assertTrue(desktop.activate_existing(shell, 'owner-instance'))
        gui.ShowWindow.assert_called_once_with(12, 5)
        gui.SetForegroundWindow.assert_called_once_with(12)
        # The closing path renames the window first so it is never resurrected.
        gui.GetWindowText.return_value = 'TailD · Closing'
        gui.ShowWindow.reset_mock()
        with patch.dict(sys.modules, modules), \
             patch.object(desktop.ctypes, 'WinDLL', return_value=native, create=True), \
             patch.object(desktop.reader, 'current_sid', return_value='owner'):
            self.assertFalse(desktop.activate_existing(shell, 'owner-instance'))
        gui.ShowWindow.assert_not_called()

    def test_launcher_detach_is_bounded_when_collector_is_slow(self):
        # The tray waits for this launcher's exit; a stalled collector must not
        # keep it (and every later tray click) blocked.
        import time
        stopped=threading.Event()
        class Slow:
            def __init__(self,name):pass
            def request(self,body):
                stopped.wait(30)
                raise desktop.reader.ReaderError('stopped')
            def close(self):stopped.set()
        worker=Mock();worker.poll.return_value=None
        with patch.object(desktop.reader,'PipeClient',Slow):
            started=time.monotonic()
            desktop.detach('owner-instance',worker,timeout=0.2)
        self.assertLess(time.monotonic()-started,5)
        self.assertTrue(stopped.is_set())
        worker.wait.assert_not_called()
        # A disabled collector's exit wait is bounded too.
        class Detached(Slow):
            def request(self,body):return {'collector_continues':False}
        worker=Mock();worker.wait.side_effect=desktop.subprocess.TimeoutExpired('collector',0.1)
        with patch.object(desktop.reader,'PipeClient',Detached):
            desktop.detach('owner-instance',worker,timeout=1,exit_timeout=0.1)
        worker.wait.assert_called_once_with(0.1)

    def test_native_close_is_bounded_and_logged(self):
        source = (Path(__file__).resolve().parents[2] / 'desktop/native/Program.cs').read_text(encoding='utf-8')
        self.assertIn('CloseTimeout', source)
        self.assertIn('WaitAsync(CloseTimeout)', source)
        self.assertIn('Text="TailD · Closing"', source)
        self.assertIn('DesktopLog.Write(', source)
        self.assertIn('"desktop.log"', source)

    def test_existing_window_returns_before_busy_collector_probe(self):
        shell = Path(__file__).resolve()
        with patch.object(desktop.history, 'private_directory', return_value=shell.parent), \
             patch.dict(sys.modules, {'pywintypes': Mock(), 'win32api': Mock(), 'win32event': Mock()}), \
             patch.object(desktop.reader, 'current_sid', return_value='S-1-5-21-123'), \
             patch.object(desktop, 'activate_existing', return_value=True, create=True) as activate, \
             patch.object(desktop, 'server_pid', side_effect=AssertionError('occupied pipe must not be probed')), \
             patch.object(desktop.subprocess, 'run') as launch:
            self.assertEqual(desktop.main(['--shell', str(shell), '--history', str(shell.parent),
                '--reader-instance', 'test-reader']), 0)
        activate.assert_called_once()
        launch.assert_not_called()

    def test_native_window_exposes_instance_identity(self):
        source = (Path(__file__).resolve().parents[2] / 'desktop/native/Program.cs').read_text(encoding='utf-8')
        self.assertIn('"Darkaxt.TailD.Instance."+instance', source)
        self.assertIn('SetProp(Handle', source)
        self.assertIn('RemoveProp(Handle', source)


if __name__ == '__main__':
    unittest.main()
