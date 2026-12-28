"""Tests for the system manager's type system and the files tree items report, on the scratch project."""

from __future__ import annotations

import pytest

from pytc.plc import PlcProject
from pytc.sysman.system_manager import SystemManager


pytestmark = pytest.mark.xae


def test_type_system_finds_and_looks_up_builtin_types(system_manager: SystemManager) -> None:
    data_types = system_manager.DataTypes
    boolean = data_types.Find("BOOL")
    assert boolean is not None and boolean.ByteSize == 1
    assert data_types.Lookup(boolean.Guid).Name == "BOOL"
    assert len(data_types) > 100


def test_pou_reports_the_file_it_is_saved_in(plc: PlcProject) -> None:
    main = plc.Application.LookupChild("POUs").LookupChild("MAIN")
    assert main.ProjectFile is not None and main.ProjectFile.name == "MAIN.TcPOU"


def test_a_fresh_project_has_no_links(system_manager: SystemManager) -> None:
    assert system_manager.Links == []
