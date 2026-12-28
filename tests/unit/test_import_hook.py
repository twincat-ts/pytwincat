"""Tests that the .pth import hook resolves comtypes.gen to pytc's wrappers in a fresh interpreter."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from pytc.interop import GEN_DIR


def test_wrappers_import_before_pytc() -> None:
    script = "import sys, comtypes.gen.TCatSysManagerLib as m, comtypes.client; print(m.__file__); print(comtypes.client.gen_dir); print('pytc' in sys.modules)"
    lines = subprocess.run(
        [sys.executable, "-c", script],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    assert Path(lines[0]).parent == GEN_DIR
    assert Path(lines[1]) == GEN_DIR
    assert lines[2] == "False"


def test_hook_does_not_load_comtypes_at_startup() -> None:
    script = "import sys; print('comtypes' in sys.modules)"
    assert (
        subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        == "False"
    )
