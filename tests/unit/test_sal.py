"""Tests for parsing a TwinSAFE group's .sal and .sds files."""

from __future__ import annotations

from sal_fixture import SAL, alias_devices

from pytc.safety import AliasIoUsage, GroupPortUsage, PortKind, PortUsage, SafetyLogic


def test_networks_blocks_and_ports() -> None:
    logic = SafetyLogic.parse(SAL)
    network = logic.networks[0]
    assert (network.name, network.display_name) == ("Network1", "Doors")

    block = logic.function_blocks[0]
    assert (block.kind, block.function_name, block.name, block.instance_name) == ("fBEstop", "safeEstop", "FBEstop1", "EStop")
    kinds = [(port.name, port.kind) for port in block.ports]
    assert kinds[-2:] == [("EStopOut", PortKind.Output), ("Delay Time (ms)", PortKind.Parameter)]

    port = block.port("EStopIn1")
    assert port is not None and port.number == 4
    assert port.settings["deactivate2"] == "Make Contact (NO)"


def test_variables_record_every_kind_of_usage() -> None:
    door, feedback, contactor, *_ = SafetyLogic.parse(SAL).variables
    assert door.sources == (AliasIoUsage(3, 3),)
    assert door.targets == (PortUsage("//Network1/FBEstop1/EStopIn1", PortKind.Input),)
    assert feedback.alias_sources == [AliasIoUsage(5, 1)]
    assert contactor.targets == (GroupPortUsage("//ErrAck"),)


def test_variables_are_found_by_the_port_they_connect() -> None:
    logic = SafetyLogic.parse(SAL)
    block = logic.function_blocks[0]

    into = logic.variable_into(block.moniker("EStopIn1"))
    out = logic.variable_from(block.moniker("EStopOut"))
    assert into is not None and into.name == "Door_Left"
    assert out is not None and out.name == "Contactor"
    assert logic.variable_into(block.moniker("EStopIn2")) is None


def test_group_ports() -> None:
    logic = SafetyLogic.parse(SAL)
    assert [port.name for port in logic.group_ports] == ["ErrAck"]


def test_alias_channels_count_from_the_safe_data_bit() -> None:
    devices = alias_devices()
    safe_inputs = devices[3]
    channel_3 = safe_inputs.io_for_channel("In", 3)
    assert channel_3 is not None and channel_3.name == "FSIN Module 2.Input"
    assert safe_inputs.ios[0].data_bit_offset is None
    assert safe_inputs.io_for_channel("Out", 3) is None

    standard = devices[5].io_for_channel("In", 7)
    assert devices[5].standard and standard is not None and standard.name == "In"
