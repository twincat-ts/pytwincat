"""Tests for tree item up-casting, traversal and lookup, using fake COM nodes."""

from __future__ import annotations

import fake_tree
import pytest
from comtypes import COMError
from fake_tree import FakeNode, UncastableChildNode, create

from pytc.plc import (
    Folder,
    FunctionBlock,
    InterfacePropertyGetter,
    Method,
    PlcApplication,
    PlcDeclarationMixin,
    PlcProject,
    Pou,
    Program,
    Struct,
)
from pytc.sysman.constants import TreeItemType, VariableDirection
from pytc.sysman.system_manager import SystemManager
from pytc.sysman.tree_item import E_NOINTERFACE, TreeItem, TreeItemNotFoundError
from pytc.sysman.variable import Variable


def make_project() -> PlcProject:
    application = FakeNode(
        "PLC Project",
        TreeItemType.PLCAPP,
        FakeNode("DUTs", TreeItemType.PLCFOLDER, FakeNode("ST_A", TreeItemType.PLCDUTSTRUCT)),
        FakeNode(
            "POUs",
            TreeItemType.PLCFOLDER,
            FakeNode("FB_A", TreeItemType.PLCPOUFB, FakeNode("M_Run", TreeItemType.PLCMETHOD)),
            FakeNode("MAIN", TreeItemType.PLCPOUPROG),
        ),
    )
    project = FakeNode(
        "PLC",
        TreeItemType.PLCPROJECTDEF,
        FakeNode("PLC Instance", TreeItemType.TCOMPLCOBJECT),
        nested=application,
    )
    FakeNode("TIPC", TreeItemType.LZSGRP, project)
    item = create(project)
    assert isinstance(item, PlcProject)
    return item


def test_create_uses_registered_class_or_falls_back() -> None:
    assert type(create(FakeNode("MAIN", TreeItemType.PLCPOUPROG))) is Program
    assert type(create(FakeNode("x", TreeItemType.PLCLIBREF))) is TreeItem
    assert type(create(FakeNode("x", 9999))) is TreeItem


def test_duplicate_registration_is_rejected() -> None:
    with pytest.raises(TypeError, match="both register PLCPOUPROG"):

        class Duplicate(TreeItem, item_type=TreeItemType.PLCPOUPROG):
            pass


def test_project_children_start_with_nested_application() -> None:
    assert [type(child) for child in make_project().Children] == [PlcApplication, TreeItem]


def test_descendants_are_depth_first() -> None:
    names = [item.Name for item in make_project().Descendants]
    assert names == ["PLC Project", "DUTs", "ST_A", "POUs", "FB_A", "M_Run", "MAIN", "PLC Instance"]


def test_of_type_filters_by_class_and_mixin() -> None:
    project = make_project()
    assert [item.Name for item in project.DescendantsOfType(Pou)] == ["FB_A", "MAIN"]
    assert [item.Name for item in project.DescendantsOfType(PlcDeclarationMixin)] == ["ST_A", "FB_A", "M_Run", "MAIN"]
    assert [item.Name for item in project.Application.ChildrenOfType(Folder)] == ["DUTs", "POUs"]
    assert next(project.DescendantsOfType(Struct)).Name == "ST_A"


def test_ancestors_walk_up_through_the_nested_application() -> None:
    method = next(make_project().DescendantsOfType(Method))
    assert [item.Name for item in method.Ancestors] == ["FB_A", "POUs", "PLC Project", "PLC", "TIPC"]
    assert isinstance(method.Owner, FunctionBlock)
    project = method.NearestAncestor(PlcProject)
    assert project is not None and project.Name == "PLC"
    assert method.NearestAncestor(Struct) is None


def test_create_child_returns_the_requested_class() -> None:
    folder = create(FakeNode("POUs", TreeItemType.PLCFOLDER))
    assert type(folder.CreateChild("FB_A", FunctionBlock, 1)) is FunctionBlock


def test_create_child_rejects_a_different_kind() -> None:
    class AliasingNode(FakeNode):
        def CreateChild(self, name: str, item_type: int, before: str, info: object) -> FakeNode:
            return super().CreateChild(
                name,
                TreeItemType.PLCDUTALIAS,
                before,
                info,
            )

    folder = create(AliasingNode("DUTs", TreeItemType.PLCFOLDER))
    with pytest.raises(TypeError, match="instead of a Struct"):
        folder.CreateChild("ST_A", Struct, "")


def test_create_child_recovers_an_accessor_that_fails_to_return() -> None:
    class FailingReturnNode(FakeNode):
        def CreateChild(self, name: str, item_type: int, before: str, info: object) -> FakeNode:
            super().CreateChild(
                name,
                item_type,
                before,
                info,
            )
            raise COMError(E_NOINTERFACE, "No such interface supported", (None, None, None, 0, None))

    prop = create(FailingReturnNode("Value", TreeItemType.PLCITFPROP))
    assert type(prop.CreateChild("Get", InterfacePropertyGetter, "")) is InterfacePropertyGetter


def make_system_manager() -> SystemManager:
    tipc = FakeNode(
        "TIPC",
        TreeItemType.LZSGRP,
        FakeNode(
            "PLC",
            TreeItemType.PLCPROJECTDEF,
            FakeNode("PLC Instance", TreeItemType.TCOMPLCOBJECT),
            nested=FakeNode("PLC Project", TreeItemType.PLCAPP),
        ),
        FakeNode("Other", TreeItemType.PLCPROJECTDEF),
    )
    return fake_tree.make_system_manager(tipc)[0]


def test_lookup_item_resolves_a_path() -> None:
    assert type(make_system_manager().LookupItem("TIPC^PLC")) is PlcProject


def test_lookup_item_names_the_missing_child() -> None:
    with pytest.raises(TreeItemNotFoundError, match=r"'TIPC' has no child 'Plc' \(its children: 'PLC', 'Other'\)"):
        make_system_manager().LookupItem("TIPC^Plc^POUs")


def test_lookup_item_names_the_deepest_existing_ancestor() -> None:
    with pytest.raises(TreeItemNotFoundError, match=r"'TIPC\^PLC' has no child 'Nope' \(its children: 'PLC Project', 'PLC Instance'\)"):
        make_system_manager().LookupItem("TIPC^PLC^Nope^Deeper")


def test_lookup_child_names_the_missing_child() -> None:
    with pytest.raises(TreeItemNotFoundError, match=r"No tree item at 'TIPC\^PLC\^Nope': 'TIPC\^PLC' has no child 'Nope'"):
        make_system_manager().LookupItem("TIPC^PLC").LookupChild("Nope")


def test_lookup_item_names_an_unknown_root() -> None:
    with pytest.raises(TreeItemNotFoundError, match=r"'TIXX' is not a tree root \(roots: TIIC, "):
        make_system_manager().LookupItem("TIXX^PLC")


def test_lookup_item_notes_the_path_on_other_errors() -> None:
    class FailingSysManager:
        def LookupTreeItem(self, tree_path: str) -> FakeNode:
            raise COMError(E_NOINTERFACE, "No such interface supported", (None, None, None, 0, None))

    with pytest.raises(COMError) as raised:
        SystemManager(FailingSysManager()).LookupItem("TIPC^PLC")  # pyright: ignore[reportArgumentType]
    assert raised.value.__notes__ == ["Looking up tree item 'TIPC^PLC'"]


def test_children_skip_a_child_twincat_cannot_hand_out() -> None:
    folder = create(
        UncastableChildNode(
            "Safety Project",
            TreeItemType.SAF_APP,
            FakeNode("References", 0),
            FakeNode("GVLs", 0),
        )
    )
    assert [child.Name for child in folder.Children] == ["GVLs"]


def test_variables_come_from_var_not_from_children() -> None:
    box_node = FakeNode("Term 3 (EL1918)", TreeItemType.BOX)
    box_node.variables[VariableDirection.Input] = [FakeNode("FSOE", TreeItemType.VAR), FakeNode("WcState", TreeItemType.VAR)]
    box = create(box_node)
    assert box.ChildCount == 0
    assert [(type(variable), variable.Name) for variable in box.Variables(VariableDirection.Input)] == [(Variable, "FSOE"), (Variable, "WcState")]
    assert box.Variables(VariableDirection.Output) == []
