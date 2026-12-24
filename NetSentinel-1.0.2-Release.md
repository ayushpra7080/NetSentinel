# NetSentinel 1.0.2 release candidate

**Disposition — ready for controlled testing. Hold public distribution.**

This note supersedes the new-device limitation and title-only alert suppression described in the 1.0.1 guide. The older guide and installers remain available for comparison.

## Notification behavior

The new-device switch controls in-app notifications for first observations during discovery and passive checks. A muted observation still enters the device history. Re-enabling alerts does not resend older sightings. Audits can still classify a first-seen device while notifications are off. If the watcher sees it first, later discovery treats it as known.

The passive watcher looks for dynamic neighbor records on the local IPv4 subnet. It skips trusted addresses, the local machine, gateway and invalid or group hardware addresses. The app cannot see every router association. Quiet or isolated devices can be missed. A cached record can outlast a connection, and address randomization can produce a new identity.

The session history holds the newest 200 alerts. The bell opens a snapshot. Events arriving while it is open stay unread. Up to three notifications appear on screen at once.

## Evidence

| Check | Result |
|---|---|
| Release solution and WiX build | Both passed with zero warnings and zero errors |
| Regression suite | 33 checks passed on three consecutive final runs |
| Offscreen WPF | Settings, dashboard, Threat Center, history, toast and badge checked with isolated settings |
| MSI upgrade metadata | Passed from both 1.0.0 and 1.0.1 |
| Administrative extraction | SHA-256 of each of 399 extracted files matched its published counterpart |
| Authenticode | Unsigned |

The MSI SHA-256 before signing is `ED0BB49568C75E0794B0D89C84D1EB0CCEB7D9BA0DEC822631CDFD12B0AB8A71`. Signing or rebuilding changes this value.

## Public release checklist

Record the Windows edition, build, network configuration, package hash, observed result and any failure logs for each trial.

- [ ] Sign the executable and installer with the publisher's credential. Verify both signatures and repeat package verification on the exact distribution build.
- [ ] In an isolated Windows VM, install on a clean snapshot. Verify shortcuts, launch, theme, startup preferences, connectivity, logs and uninstall.
- [ ] From separate snapshots with 1.0.0 and 1.0.1 installed, pause telemetry and upgrade. Verify one installed entry, correct version, preserved preferences, gateway behavior and downgrade blocking.
- [ ] On a managed LAN, observe a previously unseen device and compare the alert evidence with the router. Confirm repeated observations and a restart do not duplicate it. Repeat with a second untrusted device while muted, then a third after re-enabling.
- [ ] Test two real networks that share a gateway IP. Verify distinct records, mesh roaming, disconnect during a scan, reconnection, and a successful follow-up audit.
- [ ] Verify telemetry remains paused through refresh and restart. Observe real watcher timing and stop the app to confirm shutdown. Check standard-user and elevated behavior separately.

The automated checks use synthetic network inputs and offscreen controls. They do not establish real network coverage, end-to-end installation behavior or publisher identity.
