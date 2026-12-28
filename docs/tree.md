# The TwinCAT tree

Everything in a configuration is a tree item with a path, such as `TIPC^Plc^Plc Project^MAIN`. `SystemManager` is the way in:

```python
from pytc.plc import Method, Program

system_manager = solution.Projects[0].SystemManager

main = system_manager.LookupItem("TIPC^Plc^Plc Project^POUs^MAIN")  # raises TreeItemNotFoundError
if isinstance(main, Program):
    print(main.Declaration)

for plc in system_manager.PlcProjects:
    for method in plc.Application.DescendantsOfType(Method):
        print(method.TreePath)
```

| Member | Gives |
|---|---|
| `Children`, `Descendants` | The items below this one |
| `ChildrenOfType(cls)`, `DescendantsOfType(cls)` | Only those of one class |
| `Parent`, `Ancestors`, `NearestAncestor(cls)` | The items above |
| `Snapshot()`, `DumpInfo()` | A copy of the subtree as dataclasses, or printed |
| `ProduceXml()`, `ConsumeXml(xml)` | The item's settings as TwinCAT's XML |
| `ProjectFile` | The file the item is saved in |

Properties read from TwinCAT each time. For a large subtree, one `ProduceXml()` is faster than walking it.

TwinCAT can't hand out some items, such as a safety project's References. `Children` skips them.

## Classes

Each item gets the class registered for its type, such as `Program`, `FunctionBlock`, `IoDevice` or `Box`, and a plain `TreeItem` when there is none. Register your own for a type that has none:

```python
from pytc.sysman import TreeItemType
from pytc.sysman.tree_item import TreeItem


class NcAxis(TreeItem, item_type=TreeItemType.NCAXIS):
    """An NC axis."""
```

## Call a COM interface yourself

`As` returns any TwinCAT interface an item supports:

```python
import comtypes.gen.TCatSysManagerLib as TC

plc.As(TC.ITcPlcProject2).CompileProject()
```

To give your class such an interface for good, use `ComInterface`. It asks for the interface on first use:

```python
class PlcProjectMixin(TreeItem):
    __wrapped = ComInterface(TC.ITcPlcProject2)

    def CompileProject(self) -> None:
        self.__wrapped.CompileProject()
```
