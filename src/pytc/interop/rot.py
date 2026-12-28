"""Look up objects registered in the COM Running Object Table."""

from __future__ import annotations

from ctypes import HRESULT, POINTER, byref, c_void_p, oledll
from ctypes.wintypes import DWORD, LPCWSTR

from comtypes import COMMETHOD, GUID, STDMETHOD, IUnknown


class IRunningObjectTable(IUnknown):
    _iid_ = GUID("{00000010-0000-0000-C000-000000000046}")
    _methods_ = [
        STDMETHOD(HRESULT, "Register", [DWORD, c_void_p, c_void_p, POINTER(DWORD)]),
        STDMETHOD(HRESULT, "Revoke", [DWORD]),
        STDMETHOD(HRESULT, "IsRunning", [c_void_p]),
        COMMETHOD(
            [],
            HRESULT,
            "GetObject",
            (["in"], POINTER(IUnknown), "pmkObjectName"),
            (["out"], POINTER(POINTER(IUnknown)), "ppunkObject"),
        ),
        STDMETHOD(HRESULT, "NoteChangeTime", [DWORD, c_void_p]),
        STDMETHOD(HRESULT, "GetTimeOfLastChange", [c_void_p, c_void_p]),
        STDMETHOD(HRESULT, "EnumRunning", [c_void_p]),
    ]


_GetRunningObjectTable = oledll.ole32.GetRunningObjectTable
_GetRunningObjectTable.argtypes = [DWORD, POINTER(POINTER(IRunningObjectTable))]

# The moniker is only passed through, so IUnknown stands in for IMoniker.
_CreateItemMoniker = oledll.ole32.CreateItemMoniker
_CreateItemMoniker.argtypes = [LPCWSTR, LPCWSTR, POINTER(POINTER(IUnknown))]


def get_running_object(item: str, delimiter: str = "!") -> IUnknown:
    """Return the object registered under the item moniker `{delimiter}{item}`; raises COMError if absent."""
    rot = POINTER(IRunningObjectTable)()
    _GetRunningObjectTable(0, byref(rot))
    moniker = POINTER(IUnknown)()
    _CreateItemMoniker(delimiter, item, byref(moniker))
    return rot.GetObject(moniker)  # pyright: ignore[reportAttributeAccessIssue]
