# Type stubs

These files describe COM interfaces, so that type checkers and editors know them. They hold names, constants, signatures and the short descriptions from the type libraries, and no program code. [comtypes](https://github.com/enthought/comtypes) and `scripts/code_generate.py` generate them.

| Files | From |
|---|---|
| `TCatSysManagerLib.pyi`, `TcSysManRMLib.pyi` and the `_3C49D6C3...` and `_7B75909C...` files | Beckhoff's TwinCAT XAE. Beckhoff also publishes the `TCatSysManagerLib` interfaces as [Beckhoff.TwinCAT.TCatSysManager](https://www.nuget.org/packages/Beckhoff.TwinCAT.TCatSysManager), under the MIT license |
| `EnvDTE.pyi`, `EnvDTE80.pyi`, `stdole.pyi` and the `_80CC9F66...`, `_1A31287A...` and `_00020430...` files | Microsoft's Visual Studio automation model and Windows |

The long file names are the ids of the type libraries, which are the same on every computer. The `typelib_path` values are the default install locations. Nothing reads them: at runtime, comtypes finds each library through the Windows registry.

The installed package doesn't contain these files.
