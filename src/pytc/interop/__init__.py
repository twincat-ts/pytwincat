"""COM plumbing: call retries, the Running Object Table, and the comtypes wrappers generated for this machine."""

from __future__ import annotations

from pathlib import Path

from comtypes import client, gen

from pytc.interop.message_filter import RetryMessageFilter, message_filter


GEN_DIR = Path(__file__).parent / "gen"

# (module name, typelib GUID, major, minor); LoadRegTypeLib picks the highest registered minor for the major.
TYPE_LIBRARIES = [
    ("EnvDTE", "{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}", 8, 0),
    ("EnvDTE80", "{1A31287A-4D7D-413E-8E32-3B374931BD89}", 8, 0),
    ("TCatSysManagerLib", "{3C49D6C3-93DC-11D0-B162-00A0248C244B}", 3, 0),
    ("TcSysManRMLib", "{7B75909C-BB93-4B6C-814B-6378D36C2C58}", 1, 0),
]


def ensure_wrappers() -> None:
    """Import the wrappers, generating any that are missing or were generated against other type library builds."""
    GEN_DIR.mkdir(exist_ok=True)
    client.gen_dir = str(GEN_DIR)
    if str(GEN_DIR) not in gen.__path__:
        gen.__path__.insert(0, str(GEN_DIR))
    for _, guid, major, minor in TYPE_LIBRARIES:
        client.GetModule((guid, major, minor))


ensure_wrappers()

__all__ = ["GEN_DIR", "TYPE_LIBRARIES", "RetryMessageFilter", "ensure_wrappers", "message_filter"]
