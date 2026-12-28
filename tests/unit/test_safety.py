"""Tests for TwinSAFE tree item wrappers."""

from __future__ import annotations

from pathlib import Path

import pytest
from fake_tree import FakeNode, UncastableChildNode, create

from pytc.safety import AliasDevice, SafetyApplication, SafetyFile, SafetyProject, SalFile
from pytc.sysman.constants import TreeItemType


SDS = """<?xml version="1.0" encoding="utf-8"?>
<SafetyDeviceDesc><SDSID>4</SDSID><StandardAliasDevice><IO><Name>In</Name><BitOffsMessage>0</BitOffsMessage><DataType>BIT</DataType><BitSize>1</BitSize></IO>
</StandardAliasDevice></SafetyDeviceDesc>"""


def make_project() -> SafetyProject:
    aliases = FakeNode(
        "Alias Devices",
        TreeItemType.SAF_ALIASDEV,
        FakeNode("RunSafety.sds", TreeItemType.SAF_SDS_FILE),
        FakeNode("ResetSafety.sds", TreeItemType.SAF_SDS_FILE),
    )
    group = FakeNode(
        "TwinSafeGroup1",
        TreeItemType.SAF_GROUP,
        aliases,
        FakeNode("TwinSafeGroup1.sal", TreeItemType.SAF_SAL_FILE),
    )
    application = UncastableChildNode(
        "My Safety Project Project",
        TreeItemType.SAF_APP,
        FakeNode("References", 0),
        group,
        FakeNode("TargetSystemConfig.xml", TreeItemType.SAF_SYSTEMCONFIG),
    )
    node = FakeNode(
        "My Safety Project",
        TreeItemType.SAF_PROJECTDEF,
        FakeNode("Instance", TreeItemType.TCOMOBJECT),
        nested=application,
    )

    project = create(node)
    assert isinstance(project, SafetyProject)
    return project


def test_project_exposes_the_nested_application_first() -> None:
    project = make_project()
    assert isinstance(project.Application, SafetyApplication)
    assert [child.Name for child in project.Children] == ["My Safety Project Project", "Instance"]


def test_application_finds_groups_alias_devices_and_logic() -> None:
    application = make_project().Application
    group = application.Group("TwinSafeGroup1")
    assert [device.Name for device in group.AliasDevices] == ["RunSafety.sds", "ResetSafety.sds"]
    assert isinstance(group.LogicFile, SalFile)
    assert application.SystemConfig is not None


def test_unknown_group_lists_the_groups() -> None:
    with pytest.raises(LookupError, match=r"has no safety group 'Nope' \(groups: TwinSafeGroup1\)"):
        make_project().Application.Group("Nope")


def test_alias_device_info_reads_the_sds_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "RunSafety.sds"
    path.write_text(SDS, encoding="utf-8-sig")
    monkeypatch.setattr(SafetyFile, "ProjectFile", property(lambda self: path))

    device = make_project().Application.Group("TwinSafeGroup1").AliasDevices[0]
    assert isinstance(device, AliasDevice)

    info = device.Info()
    assert (info.name, info.sds_id, info.standard) == ("RunSafety", 4, True)
    signals = [(io.name, io.direction, io.data_type, io.bit_size) for io in info.ios]
    assert signals == [("In", None, "BIT", 1)]
