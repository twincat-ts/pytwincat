"""A small .sal and .sds pair in the shape TwinCAT writes: one E-stop block fed by a safe input terminal and a standard input."""

from __future__ import annotations

from pytc.safety import AliasDeviceInfo


def usage(tag: str, name_or_ids: str) -> str:
    """One entry of a variable's usages section; `tag` is `aliasDeviceIoUsage` or a moniker element."""
    if tag == "aliasDeviceIoUsage":
        return f"<aliasDeviceIoUsage {name_or_ids} />"

    moniker = f'<r><{tag} name="{name_or_ids}" /></r>'
    if tag == "twinSAFEGroupAliasPortMoniker":
        return f"<groupPortUsage><twinSAFEGroupAliasPort>{moniker}</twinSAFEGroupAliasPort></groupPortUsage>"

    return f"<fbPortUsage><functionBlockPort>{moniker}</functionBlockPort></fbPortUsage>"


def variable(name: str, source: str, target: str) -> str:
    """A `<variable>` with one source and one target usage, nested as TwinCAT nests them."""
    sources = f"<sourceUsages><s><variableUsages><usages><u>{source}</u></usages></variableUsages></s></sourceUsages>"
    targets = f"<targetUsages><t><variableUsages><usages><u>{target}</u></usages></variableUsages></t></targetUsages>"
    return f'<safetyApplicationHasVariables><variable name="{name}" isLocal="false">{sources}{targets}</variable></safetyApplicationHasVariables>'


VARIABLES = "".join(
    [
        variable("Door_Left", usage("aliasDeviceIoUsage", 'sdsId="3" channelId="3"'), usage("inPortMoniker", "//Network1/FBEstop1/EStopIn1")),
        variable("Feedback", usage("aliasDeviceIoUsage", 'sdsId="5" channelId="1"'), usage("inPortMoniker", "//Network1/FBEstop1/EDM1")),
        variable("Contactor", usage("outPortMoniker", "//Network1/FBEstop1/EStopOut"), usage("twinSAFEGroupAliasPortMoniker", "//ErrAck")),
        variable("Group_Run", usage("aliasDeviceIoUsage", 'sdsId="6" channelId="1"'), usage("twinSAFEGroupAliasPortMoniker", "//RunStop")),
        variable("Group_FbRun", usage("twinSAFEGroupAliasPortMoniker", "//FbRun"), usage("aliasDeviceIoUsage", 'sdsId="7" channelId="1"')),
    ]
)

ESTOP_IN_1 = 'name="EStopIn1" portNum="4" channelInterface="Single-Channel Both Activated" deactivate1="Break Contact (NC)" deactivate2="Make Contact (NO)"'

SAL = f"""<?xml version="1.0" encoding="utf-8"?>
<safetyApplication xmlns="http://schemas.microsoft.com/dsltools/SafetyApplicationLanguage">
  <networks><safetyApplicationHasNetworks>
    <Network name="Network1" networkName="Doors" networkOrderId="0">
      <functionBlocks><networkHasFunctionBlocks>
        <fBEstop name="FBEstop1" instanceName="EStop" orderOfExecution="1" functionName="safeEstop">
          <inPorts>
            <functioBlockHasInPorts><inPort {ESTOP_IN_1} /></functioBlockHasInPorts>
            <functioBlockHasInPorts><inPort name="EStopIn2" portNum="5" channelInterface="Both Deactivated" /></functioBlockHasInPorts>
            <functioBlockHasInPorts><inPort name="EStopIn3" portNum="6" channelInterface="Two-Channel 1 Activated" deactivate1="Break Contact (NC)" /></functioBlockHasInPorts>
            <functioBlockHasInPorts><inPort name="EDM1" portNum="13" /></functioBlockHasInPorts>
          </inPorts>
          <outPorts>
            <functionBlockHasOutPorts><outPort name="EStopOut" portNum="11" /></functionBlockHasOutPorts>
          </outPorts>
          <parameterPorts>
            <functionBlockHasParamPorts><parameterPort name="Delay Time (ms)" portNum="8" timing="100" /></functionBlockHasParamPorts>
          </parameterPorts>
        </fBEstop>
      </networkHasFunctionBlocks></functionBlocks>
    </Network>
  </safetyApplicationHasNetworks></networks>
  <twinSAFEGroupAliasPorts>
    <safetyApplicationHasTwinSAFEGroupAliasPort><twinSAFEGroupAliasPort name="ErrAck" sdsId="0" channelId="0" /></safetyApplicationHasTwinSAFEGroupAliasPort>
  </twinSAFEGroupAliasPorts>
  <variables>{VARIABLES}</variables>
</safetyApplication>
"""

SAFE_INPUTS_SDS = """<?xml version="1.0" encoding="utf-8"?>
<SafetyDeviceDesc><SDSID>3</SDSID><SafetyAliasDevice><Messages>
  <IO><Name>FSoE Command</Name><Direction>In</Direction><DataType>USINT</DataType><BitSize>8</BitSize><BitOffsMessage>0</BitOffsMessage><BitOffsData>-1</BitOffsData></IO>
  <IO><Name>FSIN Module 1.Input</Name><Direction>In</Direction><DataType>BIT</DataType><BitSize>1</BitSize><BitOffsMessage>8</BitOffsMessage><BitOffsData>0</BitOffsData></IO>
  <IO><Name>FSIN Module 1.Module Fault</Name><Direction>In</Direction><DataType>BIT</DataType><BitSize>1</BitSize><BitOffsMessage>9</BitOffsMessage><BitOffsData>1</BitOffsData></IO>
  <IO><Name>FSIN Module 2.Input</Name><Direction>In</Direction><DataType>BIT</DataType><BitSize>1</BitSize><BitOffsMessage>10</BitOffsMessage><BitOffsData>2</BitOffsData></IO>
  <IO><Name>FSIN Module 1.ErrAck</Name><Direction>Out</Direction><DataType>BIT</DataType><BitSize>1</BitSize><BitOffsMessage>8</BitOffsMessage><BitOffsData>0</BitOffsData></IO>
</Messages></SafetyAliasDevice></SafetyDeviceDesc>
"""


def standard_sds(sds_id: int, io_name: str) -> str:
    """A standard alias device with one BIT signal."""
    io = f"<IO><Name>{io_name}</Name><BitOffsMessage>0</BitOffsMessage><DataType>BIT</DataType><BitSize>1</BitSize></IO>"
    return f'<?xml version="1.0" encoding="utf-8"?><SafetyDeviceDesc><SDSID>{sds_id}</SDSID><StandardAliasDevice>{io}</StandardAliasDevice></SafetyDeviceDesc>'


def alias_devices() -> dict[int, AliasDeviceInfo]:
    """The alias devices that `SAL` refers to, keyed by SDS ID."""
    infos = [
        AliasDeviceInfo.parse("Term 3 (EL1918) - Module 1 (FSOE)", SAFE_INPUTS_SDS),
        AliasDeviceInfo.parse("Feedback", standard_sds(5, "In")),
        AliasDeviceInfo.parse("Group Run", standard_sds(6, "In")),
        AliasDeviceInfo.parse("Group FbRun", standard_sds(7, "Out")),
    ]
    return {info.sds_id: info for info in infos}
