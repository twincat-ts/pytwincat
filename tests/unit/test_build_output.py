"""Tests for parsing the Build output pane into build messages."""

from __future__ import annotations

from pytc.ide.solution import BuildMessage, BuildResult, parse_build_output


# Captured from a TcXaeShell 17.0 build with `x := ;` in MAIN.
FAILED_BUILD = r"""Build started at 1:42 AM...
------ Build started: Application: Scratch.Plc -------
Typify code...
C:\Scratch\Plc\POUs\MAIN.TcPOU(5) : error: C0007: Expression expected instead of ';'
Compile complete -- 1 errors, 0 warnings
Build complete -- 1 errors, 0 warnings : No download possible
------ Build started: Project: Scratch, Configuration: Release TwinCAT OS (x64) ------
Error: Unspecified error (Exception from HRESULT: 0x80004005 (E_FAIL))
========== Build: 0 succeeded or up-to-date, 2 failed, 0 skipped ==========
"""


def test_located_and_plain_errors_are_parsed() -> None:
    assert parse_build_output(FAILED_BUILD) == (
        BuildMessage(
            "error",
            "Expression expected instead of ';'",
            r"C:\Scratch\Plc\POUs\MAIN.TcPOU",
            5,
            "C0007",
        ),
        BuildMessage("error", "Unspecified error (Exception from HRESULT: 0x80004005 (E_FAIL))"),
    )


def test_warnings_without_a_code_are_parsed() -> None:
    assert parse_build_output(r"C:\P\GVL.TcGVL(3) : warning: Unused variable 'x'") == (
        BuildMessage(
            "warning",
            "Unused variable 'x'",
            r"C:\P\GVL.TcGVL",
            3,
        ),
    )


def test_result_splits_errors_and_warnings() -> None:
    error = BuildMessage("error", "boom")
    warning = BuildMessage("warning", "hmm")
    result = BuildResult(1, (error, warning), "")
    assert not result.succeeded
    assert result.errors == [error]
    assert result.warnings == [warning]


def test_message_text_includes_location_and_code() -> None:
    assert (
        str(
            BuildMessage(
                "error",
                "boom",
                r"C:\P\MAIN.TcPOU",
                5,
                "C0007",
            )
        )
        == r"C:\P\MAIN.TcPOU(5): error: C0007: boom"
    )
