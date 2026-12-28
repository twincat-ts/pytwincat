# TwinSAFE projects

pytwincat reads TwinSAFE projects. It doesn't change, verify or download them. TwinCAT's COM interface shows only the project tree, so pytwincat parses the project's files for the rest.

```python
for project in system_manager.SafetyProjects:
    for group in project.Application.Groups:
        logic = group.LogicFile.Logic()
        devices = group.AliasDeviceInfos()
        print(group.Name, len(devices), "alias devices")
```

| Object | Holds |
|---|---|
| `SafetyProject.Application.Groups` | The project's TwinSAFE groups |
| `SafetyGroup.LogicFile.Logic()` | The group's `.sal` file: networks, function blocks and their ports, and the variables that connect them |
| `SafetyGroup.AliasDeviceInfos()` | The signals of each alias device, from its `.sds` file, by the device's SDS id |

In the logic, a variable refers to an alias device's signal by channel. Channel n is the signal whose bit offset is n - 1, and `AliasDeviceInfo.io_for_channel(direction, n)` finds it.
