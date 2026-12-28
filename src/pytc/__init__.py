"""pytwincat: a community Python toolkit for automating TwinCAT through its COM interfaces."""

# Loads or generates the comtypes wrappers before any pytc submodule imports from comtypes.gen.
from __future__ import annotations

from pytc import interop  # noqa: F401


__version__ = "0.1.0"

__all__ = ["__version__"]
