"""Tests that a library placeholder added through the References node resolves its types in a build."""

from __future__ import annotations

import comtypes.gen.TCatSysManagerLib as TC
import pytest

from pytc.ide.solution import BuildResult, Solution
from pytc.plc import BECKHOFF, Folder, PlcProject, Program


pytestmark = pytest.mark.xae

UNKNOWN_TYPE = "C0077"
"""Compiler code for an unknown type."""
PLACEHOLDER = "Tc2_MC2"
"""Placeholder the test adds to the session's PLC project and removes again."""
FB_AXIS = """FUNCTION_BLOCK FB_Axis
VAR
\taxis : AXIS_REF;
END_VAR
"""


def unknown_types(result: BuildResult) -> list[str]:
    return [str(message) for message in result.errors if message.code == UNKNOWN_TYPE]


def test_tc2_mc2_placeholder_resolves_axis_ref(solution: Solution, plc: PlcProject, folder: Folder) -> None:
    folder.CreateFunctionBlock("FB_Axis").Declaration = FB_AXIS
    main = plc.Application.LookupChild("POUs").LookupChild("MAIN")
    assert isinstance(main, Program)
    original = main.Declaration
    # TwinCAT compiles only what a task reaches, so MAIN must instantiate the block.
    main.Declaration = original.replace("VAR", "VAR\n\tfbAxis : FB_Axis;", 1)
    added = False
    try:
        assert unknown_types(solution.Build()), "AXIS_REF resolved before Tc2_MC2 was referenced"

        plc.Libraries.AddPlaceholder(PLACEHOLDER)
        added = True
        reference = next(reference for reference in plc.Libraries.References if reference.name == PLACEHOLDER)
        assert reference.is_placeholder
        assert (reference.library, reference.distributor) == (PLACEHOLDER, BECKHOFF)
        assert reference.version[0].isdigit()

        result = solution.Build()
        assert unknown_types(result) == []
        assert result.succeeded, [str(message) for message in result.errors]
    finally:
        try:
            main.Declaration = original
        finally:
            # Removing only what this test added keeps an early failure from turning into a removal error.
            if added:
                plc.Libraries.As(TC.ITcPlcLibraryManager).RemoveReference(PLACEHOLDER)

    assert PLACEHOLDER not in [reference.name for reference in plc.Libraries.References]
