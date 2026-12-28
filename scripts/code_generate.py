"""Regenerate this machine's comtypes wrappers, the committed .pyi stubs under typings/, and the TreeItemType and IecLanguage enums."""

from __future__ import annotations

import importlib
import shutil
import sys
from pathlib import Path

from pytc.interop import GEN_DIR, ensure_wrappers
from pytc.interop.codegen import generate
from pytc.log import logger, setup_logging


STUB_DIR = Path(__file__).resolve().parents[1] / "typings" / "comtypes" / "gen"


def main() -> None:
    setup_logging()
    # Importing pytc already loaded the wrappers; drop the files and the cached modules so GetModule really regenerates.
    shutil.rmtree(GEN_DIR)
    for name in [name for name in sys.modules if name.startswith("comtypes.gen.")]:
        del sys.modules[name]
    importlib.invalidate_caches()
    ensure_wrappers()
    logger.info(f"Wrappers in {GEN_DIR}")
    generate(STUB_DIR)


if __name__ == "__main__":
    main()
