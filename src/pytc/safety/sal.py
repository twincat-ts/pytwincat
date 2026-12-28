"""The safety logic in a TwinSAFE group's .sal file: networks of function blocks and the variables wired between them."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from enum import StrEnum


NAMESPACE = "{http://schemas.microsoft.com/dsltools/SafetyApplicationLanguage}"
"""The namespace of every .sal element, in ElementTree's `{uri}` tag form."""


def local_name(element: ET.Element) -> str:
    """The element's tag without the .sal namespace."""
    return element.tag.removeprefix(NAMESPACE)


class PortKind(StrEnum):
    """A function block port's role; the value is its element name in the .sal file."""

    Input = "inPort"
    Output = "outPort"
    Parameter = "parameterPort"


@dataclass(frozen=True)
class SalPort:
    """A port of a function block and its settings."""

    name: str
    kind: PortKind
    number: int
    """The port's position on the block (`portNum`)."""
    settings: dict[str, str] = field(default_factory=dict[str, str])
    """The port's other attributes, such as `channelInterface`, `deactivate1` or a parameter's `timing`."""

    @classmethod
    def from_element(cls, element: ET.Element, kind: PortKind) -> SalPort:
        known = {"Id", "name", "portName", "portNum"}
        settings = {key: value for key, value in element.attrib.items() if key not in known}
        return cls(
            element.get("name", ""),
            kind,
            int(element.get("portNum", "0")),
            settings,
        )


@dataclass(frozen=True)
class SalFunctionBlock:
    """A function block instance in a network of the safety logic."""

    network: str
    """The `name` of the owning network, which port monikers use."""
    kind: str
    """The block type as the .sal file names it, such as `fBEstop`."""
    function_name: str
    """The block type as the editor shows it, such as `safeEstop`."""
    name: str
    instance_name: str
    execution_order: int
    ports: tuple[SalPort, ...]

    @classmethod
    def from_element(cls, element: ET.Element, network: str) -> SalFunctionBlock:
        port_tags = {f"{NAMESPACE}{kind.value}": kind for kind in PortKind}
        ports: list[SalPort] = []
        for port in element.iter():
            kind = port_tags.get(port.tag)
            if kind is not None:
                ports.append(SalPort.from_element(port, kind))

        return cls(
            network=network,
            kind=local_name(element),
            function_name=element.get("functionName", ""),
            name=element.get("name", ""),
            instance_name=element.get("instanceName", ""),
            execution_order=int(element.get("orderOfExecution", "0")),
            ports=tuple(ports),
        )

    def moniker(self, port_name: str) -> str:
        """How variables refer to `port_name` on this block, such as `//Network1/FBEstop1/EStopIn1`."""
        return f"//{self.network}/{self.name}/{port_name}"

    def port(self, name: str) -> SalPort | None:
        """The port called `name`, or None when the block has none."""
        return next((port for port in self.ports if port.name == name), None)


@dataclass(frozen=True)
class SalNetwork:
    """A network of the safety logic and the function blocks it holds."""

    name: str
    """The network's `name`, which port monikers use."""
    display_name: str
    """The name the editor shows (`networkName`)."""
    order: int
    """The network's position among the group's networks (`networkOrderId`)."""
    function_blocks: tuple[SalFunctionBlock, ...]

    @classmethod
    def from_element(cls, element: ET.Element) -> SalNetwork:
        name = element.get("name", "")
        blocks: list[SalFunctionBlock] = []
        for holder in element.iter(f"{NAMESPACE}networkHasFunctionBlocks"):
            for block in holder:
                blocks.append(SalFunctionBlock.from_element(block, name))

        return cls(
            name,
            element.get("networkName", name),
            int(element.get("networkOrderId", "0")),
            tuple(blocks),
        )


@dataclass(frozen=True)
class AliasIoUsage:
    """One channel of an alias device; channel n is the IO whose `BitOffsData` is n - 1."""

    sds_id: int
    channel: int


@dataclass(frozen=True)
class PortUsage:
    """A function block port, by moniker."""

    moniker: str
    kind: PortKind


@dataclass(frozen=True)
class GroupPortUsage:
    """One of the group's own ports such as `ErrAck` or `RunStop`, by moniker (`//ErrAck`)."""

    moniker: str


type SalUsage = AliasIoUsage | PortUsage | GroupPortUsage


@dataclass(frozen=True)
class SalVariable:
    """A named connection that carries a signal from its sources to its targets."""

    name: str
    is_local: bool
    sources: tuple[SalUsage, ...]
    targets: tuple[SalUsage, ...]

    @classmethod
    def from_element(cls, element: ET.Element) -> SalVariable:
        return cls(
            name=element.get("name", ""),
            is_local=element.get("isLocal") == "true",
            sources=parse_usages(element.find(f"{NAMESPACE}sourceUsages")),
            targets=parse_usages(element.find(f"{NAMESPACE}targetUsages")),
        )

    @property
    def alias_sources(self) -> list[AliasIoUsage]:
        """The alias device channels the variable reads."""
        return [usage for usage in self.sources if isinstance(usage, AliasIoUsage)]

    @property
    def alias_targets(self) -> list[AliasIoUsage]:
        """The alias device channels the variable writes."""
        return [usage for usage in self.targets if isinstance(usage, AliasIoUsage)]


@dataclass(frozen=True)
class GroupAliasPort:
    """A port of the group itself, such as `ErrAck`, `RunStop` or `ModuleFault`."""

    name: str
    sds_id: int
    channel: int

    @classmethod
    def from_element(cls, element: ET.Element) -> GroupAliasPort:
        sds_id = int(element.get("sdsId", "0"))
        channel = int(element.get("channelId", "0"))
        return cls(element.get("name", ""), sds_id, channel)


@dataclass(frozen=True)
class SafetyLogic:
    """The parsed content of one .sal file."""

    networks: tuple[SalNetwork, ...]
    variables: tuple[SalVariable, ...]
    group_ports: tuple[GroupAliasPort, ...]

    @classmethod
    def parse(cls, sal_xml: str) -> SafetyLogic:
        root = ET.fromstring(sal_xml)
        networks = tuple(SalNetwork.from_element(network) for network in root.iter(f"{NAMESPACE}Network"))
        variables = tuple(SalVariable.from_element(variable) for variable in root.iter(f"{NAMESPACE}variable"))

        port_elements = [port for port in root.iter(f"{NAMESPACE}twinSAFEGroupAliasPort") if port.get("name")]
        group_ports = tuple(GroupAliasPort.from_element(port) for port in port_elements)
        return cls(networks, variables, group_ports)

    @property
    def function_blocks(self) -> list[SalFunctionBlock]:
        """Every function block, in network order."""
        blocks: list[SalFunctionBlock] = []
        for network in self.networks:
            blocks.extend(network.function_blocks)

        return blocks

    def variable_into(self, moniker: str) -> SalVariable | None:
        """The variable that drives the input port `moniker`."""
        usage = PortUsage(moniker, PortKind.Input)
        return next((variable for variable in self.variables if usage in variable.targets), None)

    def variable_from(self, moniker: str) -> SalVariable | None:
        """The variable that the output port `moniker` drives."""
        usage = PortUsage(moniker, PortKind.Output)
        return next((variable for variable in self.variables if usage in variable.sources), None)


def parse_usages(section: ET.Element | None) -> tuple[SalUsage, ...]:
    """The usages in a variable's `sourceUsages` or `targetUsages` section."""
    if section is None:
        return ()

    usages: list[SalUsage] = []
    for element in section.iter():
        match local_name(element):
            case "aliasDeviceIoUsage":
                sds_id = int(element.get("sdsId", "0"))
                channel = int(element.get("channelId", "0"))
                usages.append(AliasIoUsage(sds_id, channel))
            case "inPortMoniker":
                usages.append(PortUsage(element.get("name", ""), PortKind.Input))
            case "outPortMoniker":
                usages.append(PortUsage(element.get("name", ""), PortKind.Output))
            case "twinSAFEGroupAliasPortMoniker":
                usages.append(GroupPortUsage(element.get("name", "")))
            case _:
                pass

    return tuple(usages)
