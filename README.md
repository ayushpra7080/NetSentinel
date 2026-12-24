# NetSentinel

NetSentinel is a Windows desktop app for reviewing network health, Wi-Fi conditions, latency, throughput and local devices. It uses WPF and .NET 10.

## Build and test

From the project root on Windows with the .NET 10 SDK, run

```powershell
dotnet build NetSentinel.slnx -c Release
dotnet run --project tests/NetSentinel.Tests -c Release --no-build
```

The regression suite is a console application. It exits with a nonzero code on the first failed check. It uses simulated network readings and does not run discovery or repair commands.

## Monitoring

The app runs a quick audit on startup. The score represents the last audit. Background checks send alerts separately and do not recalculate that score. Use a deep scan for a channel survey. A score cannot certify network safety. Available data depends on Windows permissions and adapter support.

Settings provides separate controls for continuous performance telemetry and background threat checks. To change the default 30-second wait between checks, close the app and edit `WatchIntervalSeconds` in `%APPDATA%\NetSentinel\settings.json`. Values are limited to 5–3600 seconds.

Gateway records use the network name, interface description and gateway IP. Two networks with identical values can share a record, especially on wired connections. The first eligible audit learns the observed address. Verify it against your router before relying on it. Use **Re-learn gateway** after verifying a router replacement.

## DNS and connection diagnostics in 1.0.3

Run the optional live checks on Windows with `dotnet run --project tests/NetSentinel.Tests -c Release --no-build -- --live`. This sends a diagnostic lookup to the configured resolver and reads the local connection table. It does not change adapter settings. It expects a readable resolver address and at least one wildcard IPv4 listener.

The comparison uses the server selected by nslookup. An unavailable comparison is inconclusive. The lookup does not measure every application’s DNS traffic. Listener inventory describes local socket bindings, not internet reachability.

## Device alerts in 1.0.2

The first time an untrusted MAC appears in discovery or in a dynamic local ARP row, the app can send an in-app notification. The watcher passively reads the cache and does not run a new sweep. Quiet devices may never enter the cache. A cached record does not prove the device just joined. A randomized address can look like a different device.

Use **Settings → Alert on first observation of an untrusted device**. Turning this off leaves first-seen classification active. Muted sightings enter history and do not replay when the switch is enabled. A first observation in the watcher consumes the first sighting before a subsequent audit. Known devices are shared across networks and stored in `%LOCALAPPDATA%\NetSentinel\known_devices.json`. The alert bell opens up to 200 entries from the current session. Notifications arriving while that window is open remain unread.

**Background threat checks** controls the periodic check only. Startup and manual discovery can still raise alerts. Pausing **Continuous telemetry** stops throughput and latency sampling separately.

## Package and validate

Packaging uses Python with Pillow and WiX Toolset 4.0.5 with its UI extension. Run in PowerShell on Windows with the Windows Installer service available.

```powershell
./installer/build.ps1
./tools/check-upgrade.ps1
```

The second command reads both MSI databases and checks product identity, upgrade actions, the upper version limit and application payload. For live upgrade testing, use an isolated Windows VM. Install an earlier release, pause telemetry, close the app, upgrade to 1.0.3 and confirm a single installed entry, preserved settings and paused telemetry. Check downgrade prevention and uninstall. Repeat a clean install from a fresh snapshot.
