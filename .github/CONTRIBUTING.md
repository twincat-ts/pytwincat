# Contributing

## Setting up

You need Windows with TwinCAT 3.1 Build 4026 XAE, and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run ruff check
uv run ruff format --check
uv run basedpyright
uv run pytest
```

Each must pass with no errors and no warnings. To run the first three before every commit, enable the hook once per clone: `git config core.hooksPath .githooks`.

**CI runs everything except the tests.** GitHub's machines have no TwinCAT, and `import pytc` needs its type libraries. Run both groups yourself:

| Command | Runs |
|---|---|
| `uv run pytest` | The unit tests, which use fake COM objects and open no TcXaeShell |
| `uv run pytest -m xae` | The tests in `tests/xae`, in a hidden TcXaeShell and a temporary project. They never attach to a shell you have open |
| `uv run --isolated --python 3.12 pytest` | The unit tests on the oldest supported Python |

## Code

* Wrapper classes copy TwinCAT's names, so their members are `PascalCase`. Everything else is `snake_case`.
* Each TwinCAT COM interface gets one mixin named after it, such as `PlcOnlineMixin` for `ITcPlcOnline`, bound to the interface's highest version. A registered class lists the mixins for what its item supports.
* A call that returns before TwinCAT has finished takes a `Wait`.
* `docs/` holds what a user needs to know, as it is now. The README is also the PyPI page, so its links are full addresses.

## Where things are

| Path | Holds |
|---|---|
| `src/pytc/ide` | TcXaeShell, solutions and projects |
| `src/pytc/sysman` | The system manager, tree items, variables, links and data types |
| `src/pytc/plc`, `src/pytc/io`, `src/pytc/safety` | Classes for one part of the tree each |
| `src/pytc/ads` | Runtime state over ADS |
| `src/pytc/interop` | COM plumbing: interface wrappers, call retries, generated code |
| `typings` | Type stubs for TwinCAT's COM interfaces |

## Generated code

comtypes needs a Python wrapper for each COM type library. `import pytc` generates them into `src/pytc/interop/gen`, which git ignores, and again when TwinCAT's libraries change. `pytc_comtypes_gen.pth` installs an import hook, so `comtypes.gen.TCatSysManagerLib` finds them in any import order. After a change to `src/_pytc_comtypes_gen.py`, run `uv sync --reinstall-package pytwincat`.

After a TwinCAT update, run `uv run scripts/code_generate.py`. It regenerates the wrappers, the stubs in `typings`, and the `TreeItemType` and `IecLanguage` enums. Commit the result.
