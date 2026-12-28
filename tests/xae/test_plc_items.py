"""Tests that the typed helpers create Structured Text objects and that the wrappers read them back."""

from __future__ import annotations

from pathlib import Path

import comtypes.gen.TCatSysManagerLib as TC
import pytest

from pytc.plc import (
    Action,
    Enumeration,
    Folder,
    IecLanguage,
    InterfaceMethod,
    InterfaceProperty,
    InterfacePropertyGetter,
    InterfacePropertySetter,
    Method,
    PlcDeclarationMixin,
    PlcImplementationMixin,
    PlcProject,
    Property,
    PropertyGetter,
    PropertySetter,
)
from pytc.sysman.tree_item import TreeItem


pytestmark = pytest.mark.xae


def test_function_block_extends_and_implements(folder: Folder) -> None:
    folder.CreateFunctionBlock("FB_Base")
    folder.CreateInterface("I_A")
    folder.CreateInterface("I_B")
    fb = folder.CreateFunctionBlock("FB_Child", extends="FB_Base", implements=["I_A", "I_B"])
    assert "FUNCTION_BLOCK FB_Child EXTENDS FB_Base IMPLEMENTS I_A, I_B" in fb.Declaration


def test_interface_extends_several(folder: Folder) -> None:
    folder.CreateInterface("I_A")
    folder.CreateInterface("I_B")
    assert "INTERFACE I_Child EXTENDS I_A, I_B" in folder.CreateInterface("I_Child", extends=["I_A", "I_B"]).Declaration


def test_return_types(folder: Folder) -> None:
    fb = folder.CreateFunctionBlock("FB_A")
    assert fb.CreateMethod("M_Run", "BOOL").Declaration.strip().endswith(": BOOL")
    assert "F_A :BOOL" in folder.CreateFunction("F_A", "BOOL").Declaration


def test_bodies_are_structured_text_and_round_trip(folder: Folder) -> None:
    fb = folder.CreateFunctionBlock("FB_A")
    prop = fb.CreateProperty("Value", "INT")
    bodies = [fb, fb.CreateMethod("M_Run"), fb.CreateAction("A_Reset"), prop.Getter, folder.CreateProgram("P_A"), folder.CreateFunction("F_A", "INT")]
    assert all(isinstance(body, PlcImplementationMixin) and body.Language == IecLanguage.ST for body in bodies)
    fb.Implementation = "M_Run();"
    assert fb.Implementation == "M_Run();"


def test_members_and_their_owner(folder: Folder) -> None:
    fb = folder.CreateFunctionBlock("FB_A")
    method = fb.CreateMethod("M_Run")
    fb.CreateProperty("Value", "INT")
    fb.CreateAction("A_Reset")
    assert {type(member) for member in fb.Members} == {Method, Property, Action}
    assert method.Owner is not None and method.Owner.Name == "FB_A"


def test_property_accessors(folder: Folder) -> None:
    fb = folder.CreateFunctionBlock("FB_A")
    both = fb.CreateProperty("Both", "INT")
    only_get = fb.CreateProperty("OnlyGet", "INT", setter=False)
    only_set = fb.CreateProperty("OnlySet", "INT", getter=False)
    assert isinstance(both.Getter, PropertyGetter) and isinstance(both.Setter, PropertySetter)
    assert isinstance(only_get.Getter, PropertyGetter) and only_get.Setter is None
    assert only_set.Getter is None and isinstance(only_set.Setter, PropertySetter)
    getter = both.Getter
    assert getter.OwnerProperty is not None and getter.OwnerProperty.Name == "Both"
    assert getter.Owner is not None and getter.Owner.Name == "FB_A"


def test_interface_members_and_accessors(folder: Folder) -> None:
    itf = folder.CreateInterface("I_A")
    method = itf.CreateMethod("M_Run")
    prop = itf.CreateProperty("Value", "INT")
    assert {type(member) for member in itf.Members} == {InterfaceMethod, InterfaceProperty}
    assert method.Owner is not None and method.Owner.Name == "I_A"
    assert isinstance(prop.Getter, InterfacePropertyGetter) and isinstance(prop.Setter, InterfacePropertySetter)
    assert not prop.Getter.Implements(TC.ITcPlcDeclaration) and not prop.Getter.Implements(TC.ITcPlcImplementation)


def test_data_types_and_gvl(folder: Folder) -> None:
    assert ")UINT;" in folder.CreateEnumeration("E_A", ["Idle := 0", "Busy"], "UINT").Declaration
    assert "y : REAL;" in folder.CreateStruct("ST_A", "x : INT;\ny : REAL;").Declaration
    assert "STRUCT" in folder.CreateStruct("ST_Empty").Declaration
    assert "UNION" in folder.CreateUnion("U_A", "w : WORD;\nb : ARRAY[0..1] OF BYTE;").Declaration
    assert "INT;" in folder.CreateAlias("T_A", "INT").Declaration
    assert folder.CreateGvl("GVL_A").Declaration == ""


def test_walk_wraps_every_created_item(folder: Folder) -> None:
    fb = folder.CreateFunctionBlock("FB_A")
    fb.CreateMethod("M_Run")
    fb.CreateProperty("Value", "INT")
    fb.CreateAction("A_Reset")
    folder.CreateInterface("I_A").CreateProperty("Value", "INT")
    folder.CreateStruct("ST_A")
    walked = list(folder.Descendants)
    assert len(walked) == 11
    assert not [item for item in walked if type(item) is TreeItem]
    assert sum(isinstance(item, PlcDeclarationMixin) for item in walked) == len(walked) - 3
    assert walked[-1].NearestAncestor(PlcProject) is not None


def test_import_folder_mirrors_subfolders(folder: Folder, tmp_path: Path) -> None:
    nested = tmp_path / "Types"
    nested.mkdir()
    dut = """<?xml version="1.0" encoding="utf-8"?>
<TcPlcObject Version="1.1.0.1">
  <DUT Name="E_Imported" Id="{6c3f2b1a-5d4e-4f60-9a7b-1c2d3e4f5a6b}">
    <Declaration><![CDATA[TYPE E_Imported :
(
	Idle := 0,
	Busy
);
END_TYPE
]]></Declaration>
  </DUT>
</TcPlcObject>
"""
    (nested / "E_Imported.TcDUT").write_text(dut, encoding="utf-8")

    imported = folder.ImportFolder(tmp_path)
    assert [(type(item), item.Name, item.Parent.Name if item.Parent else None) for item in imported] == [(Enumeration, "E_Imported", "Types")]
    assert (nested / "E_Imported.TcDUT").read_text(encoding="utf-8") == dut
