"""Tests for process image variables, their links, and the mapping export."""

from __future__ import annotations

from fake_tree import FakeNode, make_system_manager

from pytc.sysman.constants import TreeItemType, VariableDirection
from pytc.sysman.variable import MappingLink, Variable


MAPPING = """<?xml version="1.0"?><VarLinks>
<OwnerA Name="TIID^Device 1 (EtherCAT)"><OwnerB Name="TIID^Device 1 (EtherCAT)^Term 1 (EK1100)^Term 2 (EL6910)">
<Link VarA="Term 1 (EK1100)^Term 3 (EL1918)^Module 1 (FSOE)^FSoE Inputs^FSOE" VarB="ConnectionOutputs^Message_3 RxPDO"/>
</OwnerB></OwnerA>
<OwnerA Name="TIPC^PLC^PLC Instance"><OwnerB Name="TINC^NC-Task 1 SAF^Axes^X">
<Link VarA="PlcTask Inputs^MAIN.X.Axis.NcToPlc" VarB="Outputs^ToPlc"/>
<Link VarA="PlcTask Outputs^MAIN.X.Axis.PlcToNc" VarB="Inputs^FromPlc"/>
</OwnerB></OwnerA></VarLinks>"""

VAR_XML = """<?xml version="1.0"?><TreeItem><ItemName>FSOE</ItemName><VarDef>
<VarType GUID="{BE3C9C61-578C-35FF-B9EC-D29FB1CD6C63}">FSOE_777DEAE5</VarType><VarBitSize>56</VarBitSize><VarBitAddr>512</VarBitAddr><VarInOut>0</VarInOut>
</VarDef></TreeItem>"""


class LinkedNode(FakeNode):
    """A variable node that answers the ITcVariable2 calls."""

    def __init__(self, name: str, *links: str, xml: str = ""):
        super().__init__(name, TreeItemType.VAR)
        self.xml = xml
        self.links = links

    @property
    def LinkCount(self) -> int:
        return len(self.links)

    def GetPathOfLinkedVariable(self, index: int) -> str:
        return self.links[index]

    def GetLinkedVariableOffsSize(self, index: int) -> tuple[int, int, int, None]:
        return 0, 8, 56, None


def test_mapping_links_join_owner_and_variable_paths() -> None:
    links = MappingLink.parse(MAPPING)
    assert len(links) == 3
    assert links[0] == MappingLink(
        "TIID^Device 1 (EtherCAT)^Term 1 (EK1100)^Term 3 (EL1918)^Module 1 (FSOE)^FSoE Inputs^FSOE",
        "TIID^Device 1 (EtherCAT)^Term 1 (EK1100)^Term 2 (EL6910)^ConnectionOutputs^Message_3 RxPDO",
    )
    assert links[2].variable_b == "TINC^NC-Task 1 SAF^Axes^X^Inputs^FromPlc"


def test_info_reads_the_var_def_and_links() -> None:
    node = LinkedNode("FSOE", "TIID^Device 1 (EtherCAT)^ConnectionOutputs^Message_3 RxPDO", xml=VAR_XML)

    info = Variable(node, None).Info()  # pyright: ignore[reportArgumentType]
    assert (info.data_type, info.bit_size, info.bit_address, info.direction) == ("FSOE_777DEAE5", 56, 512, VariableDirection.Input)

    links = [(link.tree_path, link.linked_offset, link.size) for link in info.links]
    assert links == [("TIID^Device 1 (EtherCAT)^ConnectionOutputs^Message_3 RxPDO", 8, 56)]


def test_link_and_unlink_go_through_the_system_manager() -> None:
    root = FakeNode("TIPC", TreeItemType.LZSGRP, LinkedNode("MAIN.bStart"))
    system_manager, fake = make_system_manager(root)
    variable = system_manager.LookupItem("TIPC^MAIN.bStart")
    assert isinstance(variable, Variable)

    variable.LinkTo("TIID^Box^Input")
    variable.Unlink()
    assert fake.calls == [
        ("LinkVariables", ("TIPC^MAIN.bStart", "TIID^Box^Input", 0, 0, 0)),
        ("UnlinkVariables", ("TIPC^MAIN.bStart", "")),
    ]
