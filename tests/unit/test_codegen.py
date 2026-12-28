"""Tests for the stub and enum generators."""

from __future__ import annotations

from enum import IntEnum
from types import ModuleType
from typing import Any

from pytc.interop.codegen import enum_class_source, replace_class, stub_source


WRAPPER = """
from typing import TYPE_CHECKING
import comtypes.gen._3C49D6C3_0_3_4

class ITcThing(comtypes.gen._3C49D6C3_0_3_4.IUnknown):
    _iid_ = 1
    if TYPE_CHECKING:
        def _get_Name(self) -> str: ...

ITcThing._methods_ = []
_check_version('1.4.17', 0)
assert True
"""


def test_stub_hoists_type_checking_and_drops_runtime_only_statements() -> None:
    stub = stub_source(WRAPPER)
    assert "def _get_Name(self) -> str" in stub
    assert "TYPE_CHECKING:" not in stub
    assert "_methods_" not in stub
    assert "_check_version" not in stub
    assert "assert" not in stub


def test_stub_flattens_wrapper_references() -> None:
    stub = stub_source(WRAPPER)
    assert "from comtypes.gen import _3C49D6C3_0_3_4" in stub
    assert "class ITcThing(_3C49D6C3_0_3_4.IUnknown)" in stub
    assert "comtypes.gen._3C49D6C3" not in stub


def test_stub_reexports_imports() -> None:
    stub = stub_source("from comtypes.automation import IDispatch\nfrom ctypes import *\nfrom comtypes import GUID as Guid\n")
    assert "from comtypes.automation import IDispatch as IDispatch" in stub
    assert "from ctypes import *" in stub
    assert "from comtypes import GUID as Guid" in stub


def test_enum_keeps_aliases_and_notes() -> None:
    module = ModuleType("fake")
    module.__dict__.update(
        ITEM_B=2,
        ITEM_A=1,
        ITEM_ALIAS=2,
        OTHER=9,
    )
    source = enum_class_source(
        module,
        "ITEM_",
        "Item",
        notes={2: "Two."},
    )
    namespace: dict[str, Any] = {"IntEnum": IntEnum}
    exec(source, namespace)
    item = namespace["Item"]
    assert [(member.name, member.value) for member in item] == [("A", 1), ("ALIAS", 2)]
    assert item.B is item.ALIAS
    assert '    """Two."""' in source
    assert "OTHER" not in source


def test_replace_class_keeps_the_rest_of_the_module() -> None:
    source = 'from enum import IntEnum\n\n\nclass Before:\n    pass\n\n\nclass Item(IntEnum):\n    OLD = 1\n    """Note."""\n\n\nclass After:\n    pass\n'
    replaced = replace_class(source, "class Item(IntEnum):\n    NEW = 2")
    assert replaced == "from enum import IntEnum\n\n\nclass Before:\n    pass\n\n\nclass Item(IntEnum):\n    NEW = 2\n\n\nclass After:\n    pass\n"
