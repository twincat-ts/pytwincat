"""Tests for the snapshot tree renderer."""

from __future__ import annotations

import io
from dataclasses import dataclass

from rich.console import Console

from pytc.dump import dump, title


@dataclass(frozen=True)
class Node:
    name: str
    io_count: int
    children: tuple[Node, ...] = ()


def test_title_expands_acronyms() -> None:
    assert title("plc_projects") == "PLC Projects"
    assert title("target_net_id") == "Target Net ID"
    assert title("io_count") == "I/O Count"


def test_dump_nests_children_of_the_same_type() -> None:
    buffer = io.StringIO()
    dump(Node("root", 2, (Node("leaf", 0),)), console=Console(file=buffer, width=80, color_system=None))
    lines = [line.rstrip() for line in buffer.getvalue().splitlines()]
    assert lines[0] == "root"
    assert any("I/O Count: 2" in line for line in lines)
    assert any(line.endswith("leaf") for line in lines)
    assert not any(line.endswith("Children") for line in lines)


@dataclass(frozen=True)
class Target:
    net_id: str
    started: bool


@dataclass(frozen=True)
class Machine:
    name: str
    target: Target


def test_dump_expands_a_nested_dataclass_into_a_branch() -> None:
    buffer = io.StringIO()
    dump(Machine("root", Target("1.2.3.4.1.1", True)), console=Console(file=buffer, width=80, color_system=None))
    lines = [line.rstrip() for line in buffer.getvalue().splitlines()]
    assert lines[1].endswith("Target")
    assert lines[2].endswith("Net ID: 1.2.3.4.1.1") and lines[3].endswith("Started: True")
    assert not any("Target(" in line for line in lines)


@dataclass(frozen=True)
class DetailedNode(Node):
    state: str = ""


def test_dump_hangs_base_type_children_off_a_subclass_node() -> None:
    buffer = io.StringIO()
    dump(
        DetailedNode(
            "root",
            2,
            (Node("leaf", 0),),
            state="Run",
        ),
        console=Console(file=buffer, width=80, color_system=None),
    )
    lines = [line.rstrip() for line in buffer.getvalue().splitlines()]
    assert any(line.endswith("leaf") for line in lines)
    assert not any(line.endswith("Children") for line in lines)


def test_dump_shows_an_empty_collection_instead_of_omitting_it() -> None:
    buffer = io.StringIO()
    dump(Node("root", 2, (Node("leaf", 0),)), console=Console(file=buffer, width=80, color_system=None))
    lines = [line.rstrip() for line in buffer.getvalue().splitlines()]
    assert lines[-1].endswith("Children: -")


@dataclass(frozen=True)
class Item:
    name: str
    sub_type: int | None
    children: tuple[Item, ...] = ()


@dataclass(frozen=True, kw_only=True)
class OnlineItem(Item):
    logged_in: bool


def test_dump_lists_extra_fields_before_children_and_skips_none() -> None:
    buffer = io.StringIO()
    root = Item(
        "PLC",
        None,
        (
            OnlineItem(
                "App",
                3,
                (Item("POUs", None),),
                logged_in=True,
            ),
            Item("Instance", None),
        ),
    )
    dump(root, console=Console(file=buffer, width=80, color_system=None))
    lines = [line.rstrip() for line in buffer.getvalue().splitlines()]
    assert [line.lstrip("│├└─ ") for line in lines] == [
        "PLC",
        "App",
        "Sub Type: 3",
        "Logged In: True",
        "POUs",
        "Children: -",
        "Instance",
        "Children: -",
    ]
