# Open, build and save

## Attach or launch

```python
from pytc.ide.xae import Xae

with Xae() as xae:  # the running TcXaeShell, or a hidden one when none runs
    solution = xae.Solution

with Xae(use_existing=False) as xae:  # always a hidden one
    solution = xae.OpenSolution(r"C:\Projects\Machine.sln")
```

| Call | Does |
|---|---|
| `Xae()` | Attaches to a running TcXaeShell, and launches a hidden one when there is none |
| `Xae(pid=1234)` | Attaches to one TcXaeShell by process id |
| `Xae(use_existing=False)` | Launches a hidden TcXaeShell |
| `xae.OpenSolution(path)` | Opens a solution and waits until every project has loaded |
| `xae.CreateSolution(directory, name)` | Creates and saves an empty solution |
| `solution.AddTwinCatProject(name)` | Adds a project from TwinCAT's template |

**A shell that pytwincat launched closes on exit and discards unsaved changes.** Call `system_manager.SaveProject()` first. A shell you attached to stays open.

While the shell is busy with a build or a dialog, it rejects calls. pytwincat retries them for up to 60 s.

## Build

```python
result = solution.Build()
for error in result.errors:
    print(error.file, error.line, error.code, error.text)
```

`Build` doesn't raise when the code has errors: check `result.succeeded`. It raises `TimeoutError` after `timeout_s`, 600 s by default. `result.output` is the full text of the Build output pane.

## Save

`system_manager.SaveProject()` saves the TwinCAT project and the PLC projects in it. TwinCAT writes a new object's file as soon as you create the object, but the `.plcproj` lists it only after a save.

## Logging

pytwincat logs with [loguru](https://loguru.readthedocs.io), which prints to the console by default. `setup_logging()` replaces that with a shorter console log and a detailed `logs/pytc.log` in the working directory:

```python
from pytc.log import setup_logging, timed

setup_logging()
with timed("Building"):  # logs how long the step took
    solution.Build()
```

It removes every other loguru sink, so leave it out of a program that sets up its own.
