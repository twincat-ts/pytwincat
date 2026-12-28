"""Print snapshot dataclasses as a titled tree, colored when the terminal supports it."""

from __future__ import annotations

import io
from dataclasses import fields, is_dataclass
from enum import Enum, IntFlag
from typing import TYPE_CHECKING, Any

from loguru import logger
from rich.console import Console
from rich.text import Text
from rich.tree import Tree

from pytc.log import FILE_ONLY


if TYPE_CHECKING:
    from _typeshed import DataclassInstance


ACRONYMS = {"id": "ID", "io": "I/O", "nc": "NC", "plc": "PLC", "xml": "XML", "twincat": "TwinCAT"}

KEY_STYLE = "cyan"
BRANCH_STYLE = "bold blue"
LABEL_STYLE = "bold"
GUIDE_STYLE = "dim"
LOG_WIDTH = 240


def title(field_name: str) -> str:
    """`plc_projects` -> `PLC Projects`."""
    return " ".join(ACRONYMS.get(word, word.capitalize()) for word in field_name.split("_"))


def _format_value(value: Any) -> Text:
    if isinstance(value, Enum):
        return Text.assemble((value.name, "yellow"), (f" ({value.value})", "dim"))

    if isinstance(value, (bool, int, float)):
        return Text(str(value), "magenta")

    if value is None or value == "" or value == ():
        return Text("-", "dim")

    if isinstance(value, (tuple, list)):
        return Text(", ".join(str(item) for item in value), "green")

    return Text(str(value), "green")


def _label(info: DataclassInstance) -> Text:
    return Text(str(getattr(info, "name", type(info).__name__)), LABEL_STYLE)


def _add_fields(node: Tree, info: DataclassInstance) -> None:
    """Add `info`'s fields under `node`, skipping None (not applicable) and putting collections of dataclasses last."""
    collections: list[tuple[str, tuple[DataclassInstance, ...]]] = []
    for field in fields(info):
        value = getattr(info, field.name)
        if field.name == "name" or value is None:
            continue

        if is_dataclass(value) and not isinstance(value, type):
            _add_fields(node.add(Text(title(field.name), BRANCH_STYLE)), value)
        elif isinstance(value, tuple) and all(is_dataclass(item) for item in value):
            collections.append((field.name, value))
        else:
            node.add(Text.assemble((f"{title(field.name)}: ", KEY_STYLE), _format_value(value)))

    for name, items in collections:
        if not items:
            node.add(Text.assemble((f"{title(name)}: ", KEY_STYLE), _format_value(items)))
            continue
        # Items related to the node's own type, such as tree item children, hang directly off the node instead of under a branch.

        related = all(isinstance(item, type(info)) or isinstance(info, type(item)) for item in items)
        parent = node if related else node.add(Text(title(name), BRANCH_STYLE))
        for item in items:
            _add_fields(parent.add(_label(item)), item)


def dump(info: DataclassInstance, label: str | None = None, console: Console | None = None) -> None:
    """Print `info` as a tree rooted at `label`, or at its `name` field, and write a plain copy to the log file."""
    root = Tree(Text(label, LABEL_STYLE) if label else _label(info), guide_style=GUIDE_STYLE)
    _add_fields(root, info)
    (console or Console()).print(root)

    buffer = io.StringIO()
    Console(file=buffer, width=LOG_WIDTH, color_system=None).print(root)
    text = "\n".join(line.rstrip() for line in buffer.getvalue().splitlines())
    logger.opt(depth=1).bind(**{FILE_ONLY: True}).info(text)


def flags_string(value: IntFlag) -> str:
    """Return a human-readable string for an IntFlag value, listing all set flags."""
    if value == 0:
        return "None"

    flags: list[str] = []
    for flag in type(value):
        if flag in value and flag.value != 0:
            if flag.name:
                flags.append(flag.name)
            else:
                flags.append(str(flag.value))

    return " | ".join(flags) if flags else ""
