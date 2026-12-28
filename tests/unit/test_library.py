"""Tests for reading and adding a PLC project's library references, using fake COM nodes."""

from __future__ import annotations

import comtypes.gen.TCatSysManagerLib as TC
import pytest
from fake_tree import FakeNode, com_error, create

from pytc.plc import BECKHOFF, LibraryManager, LibraryReference, PlcProject
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import E_NOINTERFACE


class FakeLibrary:
    """An `ITcPlcLibrary`: one resolved library, which is not a placeholder."""

    def __init__(self, name: str, version: str, distributor: str = BECKHOFF):
        self.Name = name
        self.LibraryName = name
        self.Version = version
        self.Distributor = distributor

    def QueryInterface(self, interface: object) -> FakeLibrary:
        if interface is not TC.ITcPlcLibrary:
            raise com_error(E_NOINTERFACE)

        return self


class FakePlaceholder:
    """An `ITcPlcPlaceholderRef` that resolves to `resolution`."""

    def __init__(self, name: str, resolution: FakeLibrary):
        self.Name = f"#{name}"
        self.PlaceholderName = name
        self.EffectiveResolution = resolution

    def QueryInterface(self, interface: object) -> FakePlaceholder:
        if interface is not TC.ITcPlcPlaceholderRef:
            raise com_error(E_NOINTERFACE)

        return self


class FakeLibraryManagerNode(FakeNode):
    """A References node that keeps the libraries and placeholders added to it."""

    def __init__(self, *references: FakeLibrary | FakePlaceholder):
        super().__init__("References", TreeItemType.PLCLIBMAN)
        self.References = list(references)

    def AddLibrary(self, name: str, version: str, distributor: str) -> None:
        self.References.append(FakeLibrary(name, version, distributor))

    def AddPlaceholder(self, name: str, library: str, version: str, distributor: str) -> None:
        self.References.append(FakePlaceholder(name, FakeLibrary(library, version, distributor)))


def make_manager(*references: FakeLibrary | FakePlaceholder) -> LibraryManager:
    manager = create(FakeLibraryManagerNode(*references))
    assert isinstance(manager, LibraryManager)
    return manager


def test_references_read_placeholders_through_their_resolution() -> None:
    manager = make_manager(
        FakePlaceholder("Tc2_Standard", FakeLibrary("Tc2_Standard", "3.4.7.0")),
        FakeLibrary("Tc2_Utilities", "3.10.9.0", "Acme"),
    )
    assert manager.References == [
        LibraryReference(
            name="Tc2_Standard",
            library="Tc2_Standard",
            version="3.4.7.0",
            distributor=BECKHOFF,
            is_placeholder=True,
        ),
        LibraryReference(
            name="Tc2_Utilities",
            library="Tc2_Utilities",
            version="3.10.9.0",
            distributor="Acme",
            is_placeholder=False,
        ),
    ]


def test_add_library_defaults_to_the_latest_beckhoff_version() -> None:
    manager = make_manager()
    manager.AddLibrary("Tc2_Utilities")
    assert manager.References == [
        LibraryReference(
            name="Tc2_Utilities",
            library="Tc2_Utilities",
            version="*",
            distributor=BECKHOFF,
            is_placeholder=False,
        ),
    ]


def test_add_placeholder_resolves_to_its_own_name_unless_given_a_library() -> None:
    manager = make_manager()
    manager.AddPlaceholder("Tc2_MC2")
    manager.AddPlaceholder("Motion", "Tc2_MC2", "3.3.75.0", "Acme")
    assert manager.References == [
        LibraryReference(
            name="Tc2_MC2",
            library="Tc2_MC2",
            version="*",
            distributor=BECKHOFF,
            is_placeholder=True,
        ),
        LibraryReference(
            name="Motion",
            library="Tc2_MC2",
            version="3.3.75.0",
            distributor="Acme",
            is_placeholder=True,
        ),
    ]


def test_project_finds_the_references_node_among_the_application_children() -> None:
    application = FakeNode(
        "Plc Project",
        TreeItemType.PLCAPP,
        FakeNode("DUTs", TreeItemType.PLCFOLDER),
        FakeLibraryManagerNode(),
    )
    project = create(FakeNode("Plc", TreeItemType.PLCPROJECTDEF, nested=application))
    assert isinstance(project, PlcProject)
    assert project.Libraries.Name == "References"


def test_project_without_references_node_raises() -> None:
    project = create(FakeNode("Plc", TreeItemType.PLCPROJECTDEF, nested=FakeNode("Plc Project", TreeItemType.PLCAPP)))
    assert isinstance(project, PlcProject)
    with pytest.raises(LookupError, match="no References node"):
        _ = project.Libraries
