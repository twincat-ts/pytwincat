# PLC code and libraries

`plc.Application` and every folder in it create Structured Text objects:

```python
app = plc.Application
drives = app.CreateFolder("Drives")

drives.CreateInterface("I_Drive")
drive = drives.CreateFunctionBlock("FB_Drive", implements=["I_Drive"])
drive.CreateMethod("Start", "BOOL").Implementation = "Start := TRUE;"
drive.CreateProperty("Speed", "LREAL")

app.CreateEnumeration("E_Mode", ["Off := 0", "Auto", "Manual"], base_type="USINT")
app.CreateStruct("ST_Recipe", "Speed : LREAL;\nCount : UDINT;")
```

* **On an application or folder:** `CreateFolder`, `CreateProgram`, `CreateFunctionBlock`, `CreateFunction`, `CreateInterface`, `CreateStruct`, `CreateUnion`, `CreateEnumeration`, `CreateAlias`, `CreateGvl`.
* **On a program, function block or interface:** `CreateMethod`, `CreateProperty`. Programs and function blocks also have `CreateAction`.
* **Code:** set `Declaration` and `Implementation`. Each is the full text of that part, as the editor shows it.
* **Existing files:** `ImportFile(path)` copies in a `.TcPOU`, `.TcDUT`, `.TcGVL` or `.TcIO` file. `ImportFolder(directory)` does it for a folder and its subfolders.

Call `system_manager.SaveProject()` when you're done, or the `.plcproj` won't list the new objects.

## Libraries

```python
plc.Libraries.AddPlaceholder("Tc2_MC2")
plc.Libraries.AddLibrary("Tc2_Utilities", version="*")

for reference in plc.Libraries.References:
    print(reference.name, reference.version)
```

Both take a `distributor`, Beckhoff by default. An added library must be installed on your computer.

## Any other object

`CreateChild(name, cls, info)` creates every registered type. It hands `info` to TwinCAT, which wants a different form for each type. These are the forms that work with TcXaeShell 17:

| Class | `info` | Notes |
|---|---|---|
| `Folder` | `None` (the default) | |
| `Gvl`, `Interface`, `InterfaceMethod`, `PropertyGetter`, `PropertySetter`, `InterfacePropertyGetter`, `InterfacePropertySetter` | `""` | Property accessors get `PUBLIC`; they parse other strings as an unknown enum and rejected `"PRIVATE"` |
| `Interface` extending others | `"I_A, I_B"` | |
| `Program`, `FunctionBlock`, `Action` | `IecLanguage.ST` | |
| `FunctionBlock` with inheritance | `["1", "Extends", "FB_Base", "Implements", "I_A, I_B"]` | Either pair may be left out; the keywords are required |
| `Function` | `["1", "BOOL"]` | Language as a string, then the return type; a bare int is rejected |
| `Method` | `""` or `"BOOL"` | The return type; an int is rejected |
| `Property`, `InterfaceProperty` | `"INT"` | The property's type |
| `Enumeration`, `Struct`, `Union`, `Alias` | Full `TYPE ... END_TYPE` text | TwinCAT picks the kind from the text; anything else creates an `Alias`, which `CreateChild` reports as a `TypeError` |
