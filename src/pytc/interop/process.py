"""Win32 process helpers for the shells pytc launches."""

from __future__ import annotations

import ctypes
from ctypes import wintypes


SYNCHRONIZE = 0x00100000
PROCESS_TERMINATE = 0x0001
WAIT_TIMEOUT = 0x00000102

_user32 = ctypes.WinDLL("user32", use_last_error=True)
_user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
_user32.GetWindowThreadProcessId.restype = wintypes.DWORD

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
_kernel32.OpenProcess.restype = wintypes.HANDLE
_kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_kernel32.WaitForSingleObject.restype = wintypes.DWORD
_kernel32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
_kernel32.TerminateProcess.restype = wintypes.BOOL
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
_kernel32.CloseHandle.restype = wintypes.BOOL


def window_process_id(hwnd: int) -> int:
    """The ID of the process that owns the window `hwnd`."""
    pid = wintypes.DWORD()
    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    return pid.value


def wait_or_terminate(pid: int, timeout_s: float) -> bool:
    """Wait up to `timeout_s` for `pid` to exit, then terminate it; True if it had to be terminated."""
    handle = _kernel32.OpenProcess(SYNCHRONIZE | PROCESS_TERMINATE, False, pid)
    if not handle:
        return False

    try:
        if _kernel32.WaitForSingleObject(handle, int(timeout_s * 1000)) != WAIT_TIMEOUT:
            return False

        _kernel32.TerminateProcess(handle, 1)
        return True
    finally:
        _kernel32.CloseHandle(handle)
