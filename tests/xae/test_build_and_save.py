"""Tests for building the scratch solution and saving created objects to disk."""

from __future__ import annotations

from pathlib import Path

import pytest

from pytc.ide.solution import Solution
from pytc.plc import Folder, PlcProject, Program
from pytc.sysman.system_manager import SystemManager


pytestmark = pytest.mark.xae


def test_clean_project_builds(solution: Solution, plc: PlcProject) -> None:
    result = solution.Build()
    assert result.succeeded, [str(message) for message in result.messages]
    assert result.errors == []


def test_compile_errors_come_back_with_location(solution: Solution, plc: PlcProject) -> None:
    main = plc.Application.LookupChild("POUs").LookupChild("MAIN")
    assert isinstance(main, Program)
    original = main.Implementation
    main.Implementation = "x := ;"
    try:
        result = solution.Build()
    finally:
        main.Implementation = original
    assert not result.succeeded
    error = next(message for message in result.errors if message.code)
    assert error.code == "C0007"
    assert Path(error.file).name == "MAIN.TcPOU"
    assert error.line > 0


def test_save_writes_new_objects_into_the_plc_project(system_manager: SystemManager, folder: Folder, plcproj_path: Path) -> None:
    folder.CreateFunctionBlock("FB_Saved")
    system_manager.SaveProject()
    assert "FB_Saved.TcPOU" in plcproj_path.read_text(encoding="utf-8-sig")
