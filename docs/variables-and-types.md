# Variables, links and data types

## Process image variables

I/O variables aren't children of their device. Ask the item for them:

```python
from pytc.sysman import VariableDirection

for device in system_manager.IoDevices:
    for variable in device.Variables(VariableDirection.Input):
        print(variable.TreePath, variable.Info().data_type)
```

`Variables` covers the item and everything below it, for a device, a box or a PLC's `Instance`. An EtherCAT master lists every box on its bus as a child, but `IoDevice.Children` keeps only those connected to it directly.

## Links

| Call | Does |
|---|---|
| `variable.LinkTo(other)` | Links to another variable or tree path. `BitRange` links a part of it |
| `variable.Unlink()` | Removes its links, or only the one to a variable you name |
| `variable.Links`, `variable.LinkedVariables` | What it is linked to |
| `system_manager.Links` | Every link in the configuration |
| `system_manager.ExportLinks()`, `ImportLinks(xml)` | All links as XML, to save and restore |
| `system_manager.ClearLinks()` | Removes every link in the configuration |

## Data types

```python
types = system_manager.DataTypes
axis = types.Find("AXIS_REF")  # by name, or None

if axis is not None:
    print(axis.ByteSize, axis.IecDeclaration)
    for member in axis.Members:
        print(member)
```

`Lookup(guid)` finds a type by its GUID, and iterating `DataTypes` gives all of them.
