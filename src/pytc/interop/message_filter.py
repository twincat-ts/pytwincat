"""COM message filter that retries calls rejected by a busy out-of-process server."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from ctypes import POINTER, byref, c_void_p, oledll
from ctypes.wintypes import DWORD

from comtypes import GUID, STDMETHOD, COMObject, IUnknown


SERVERCALL_ISHANDLED = 0
SERVERCALL_RETRYLATER = 2
PENDINGMSG_WAITDEFPROCESS = 2
RETRY_DELAY_MS = 100
CANCEL_CALL = 0xFFFFFFFF


class IMessageFilter(IUnknown):
    _iid_ = GUID("{00000016-0000-0000-C000-000000000046}")
    _methods_ = [
        STDMETHOD(DWORD, "HandleInComingCall", [DWORD, c_void_p, DWORD, c_void_p]),
        STDMETHOD(DWORD, "RetryRejectedCall", [c_void_p, DWORD, DWORD]),
        STDMETHOD(DWORD, "MessagePending", [c_void_p, DWORD, DWORD]),
    ]


class RetryMessageFilter(COMObject):
    """Retries calls the server rejects as busy, for up to `timeout_ms`."""

    _com_interfaces_ = [IMessageFilter]

    def __init__(self, timeout_ms: int = 60_000) -> None:
        super().__init__()
        self.timeout_ms = timeout_ms

    def IMessageFilter_HandleInComingCall(self, this, call_type, htask_caller, tick_count, interface_info):
        return SERVERCALL_ISHANDLED

    def IMessageFilter_RetryRejectedCall(self, this, htask_callee, tick_count, reject_type):
        if reject_type == SERVERCALL_RETRYLATER and tick_count < self.timeout_ms:
            return RETRY_DELAY_MS

        return CANCEL_CALL

    def IMessageFilter_MessagePending(self, this, htask_callee, tick_count, pending_type):
        return PENDINGMSG_WAITDEFPROCESS


_CoRegisterMessageFilter = oledll.ole32.CoRegisterMessageFilter
_CoRegisterMessageFilter.argtypes = [POINTER(IMessageFilter), POINTER(POINTER(IMessageFilter))]


@contextmanager
def message_filter(timeout_ms: int = 60_000) -> Iterator[None]:
    """Register a `RetryMessageFilter` on this STA thread for the duration of the block."""
    new = RetryMessageFilter(timeout_ms).QueryInterface(IMessageFilter)
    old = POINTER(IMessageFilter)()
    _CoRegisterMessageFilter(new, byref(old))
    try:
        yield
    finally:
        _CoRegisterMessageFilter(old, byref(POINTER(IMessageFilter)()))
