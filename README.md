# Automate TwinCAT from Python

**pytwincat** drives TwinCAT 3 XAE through its COM interfaces: create and build projects, write Structured Text, link I/O, and run the result on a PLC.

```python
from pytc.ide.xae import Xae

with Xae(use_existing=False) as xae:  # a hidden TcXaeShell of its own
    solution = xae.CreateSolution(r"C:\Temp\Demo", "Demo")
    system_manager = solution.AddTwinCatProject("Machine").SystemManager
    plc = system_manager.CreatePlcProject("Plc")

    conveyor = plc.Application.CreateFunctionBlock("FB_Conveyor")
    conveyor.Declaration = "FUNCTION_BLOCK FB_Conveyor\nVAR_INPUT\n\tSpeed : LREAL;\nEND_VAR"
    system_manager.SaveProject()

    result = solution.Build()
    print(result.succeeded, result.errors)
```

* **Builds you can script.** A build returns its errors and warnings with file, line and compiler code. [Open, build and save](https://github.com/twincat-ts/pytwincat/blob/main/docs/ide.md)
* **Your open IDE, or a hidden one.** Attach to the TcXaeShell you work in, or start a private one that closes itself.
* **The whole tree, typed.** Programs, methods, devices, terminals and safety groups each get [a class of their own](https://github.com/twincat-ts/pytwincat/blob/main/docs/tree.md), and type checkers know them.
* **PLC code from Python.** Create [POUs, data types, folders and library references](https://github.com/twincat-ts/pytwincat/blob/main/docs/plc-code.md), or import existing files.
* **I/O links and data types.** [Read and change links](https://github.com/twincat-ts/pytwincat/blob/main/docs/variables-and-types.md), and look up any type with its size and members.
* **TwinSAFE projects, read-only.** See [groups, alias devices and logic](https://github.com/twincat-ts/pytwincat/blob/main/docs/safety.md) as Python objects.
* **From build to running PLC.** [Activate, download, run](https://github.com/twincat-ts/pytwincat/blob/main/docs/running.md), and wait until each step has taken effect.

> pytwincat is an independent community project. It is not affiliated with, endorsed by, or supported by Beckhoff Automation. TwinCAT® is a registered trademark of Beckhoff Automation GmbH.

## Install

> [!NOTE]
> pytwincat isn't on PyPI yet.

You need Windows with TwinCAT 3.1 Build 4026 XAE (TcXaeShell 17), and Python 3.12 or later.

```sh
pip install git+https://github.com/twincat-ts/pytwincat.git
```

The package is called `pytwincat`, and you import it as `pytc`. The first `import pytc` takes a few seconds, because it generates wrappers for the TwinCAT version on your computer. It does so again after a TwinCAT update.

## Try the examples

With [uv](https://docs.astral.sh/uv/), in a clone of this repository:

| Command | Does |
|---|---|
| `uv run examples/create_project.py C:\Temp\Demo` | Creates a solution with a PLC project and a function block, and builds it |
| `uv run examples/build_solution.py PATH.sln` | Builds a solution and writes its PLC boot projects |
| `uv run examples/inspect_configuration.py` | Prints the configuration that is open in TcXaeShell. `--trees` and `--types` print more |

None of them touches a PLC.

## Documentation

* [Open, build and save](https://github.com/twincat-ts/pytwincat/blob/main/docs/ide.md)
* [The TwinCAT tree](https://github.com/twincat-ts/pytwincat/blob/main/docs/tree.md)
* [PLC code and libraries](https://github.com/twincat-ts/pytwincat/blob/main/docs/plc-code.md)
* [Variables, links and data types](https://github.com/twincat-ts/pytwincat/blob/main/docs/variables-and-types.md)
* [TwinSAFE projects](https://github.com/twincat-ts/pytwincat/blob/main/docs/safety.md)
* [Run on a target](https://github.com/twincat-ts/pytwincat/blob/main/docs/running.md)
* [Contributing](https://github.com/twincat-ts/pytwincat/blob/main/.github/CONTRIBUTING.md)

## Good to know

* **Activating changes a real PLC.** It replaces the target's configuration, and the restart stops whatever runs there. Check `system_manager.TargetNetId` first.
* **It isn't a safety tool.** pytwincat reads TwinSAFE projects. It doesn't change, verify or download them.
* Names follow TwinCAT's own COM interfaces, so methods and properties are `PascalCase`.

## License

[MIT](https://github.com/twincat-ts/pytwincat/blob/main/LICENSE)
