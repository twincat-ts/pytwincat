# Run on a target

> [!WARNING]
> Activating replaces the target's configuration, and the restart stops everything that runs there. Never try this on a PLC that runs a machine.

```python
from pytc.sysman import PlatformType, PlcLoginFlags
from pytc.wait import Wait

system_manager.TargetNetId = "5.12.34.56.1.1"
system_manager.ActiveTargetPlatform = PlatformType.TwinCAT_RT_x64

if solution.Build().succeeded:
    system_manager.Activate()
    system_manager.StartRestartTwinCat()  # into Run mode

    application = system_manager.PlcProjects[0].Application
    application.Login(PlcLoginFlags.ForceDownload, Wait(timeout_s=20, attempts=3))
    application.Run()
```

Your computer needs an ADS route to the target.

## Waiting

TwinCAT returns from these calls before it has finished. pytwincat waits until the step has taken effect, and raises `TimeoutError` when it doesn't. Pass a `Wait` to change how long, or `None` not to wait:

| Field of `Wait` | Default | Means |
|---|---|---|
| `timeout_s` | 10 | How long to wait for the effect |
| `interval_s` | 0.25 | How often to check |
| `attempts` | 1 | How many times to send the command |
| `transient` | none | Errors that mean "not yet", such as an ADS timeout during a restart |

Two cases the built-in waits don't cover:

* **The target was already in Run.** `StartRestartTwinCat` can return before the restart begins, because the target still reports Run. Wait until `system_manager.IsRunMode` turns false and then true again.
* **`Run` right after a download.** `Login` can return while the download is still going on, and TwinCAT then ignores `Run`. Wait until `application.OnlineApplicationState` is no longer `NotLoggedIn`.

## Read the state over ADS

```python
from pytc.ads import AdsConnection, AdsPort

system_manager.IsRunMode  # or IsConfigMode, or TargetState

with AdsConnection("5.12.34.56.1.1", AdsPort.TC3PLC1) as plc:
    print(plc.State, plc.SymbolTableVersion)
```

Without a port, `AdsConnection` talks to the TwinCAT system service, whose state is that of TwinCAT itself. `SymbolTableVersion` needs a PLC port. It changes with every download and online change, so use it to notice them.
