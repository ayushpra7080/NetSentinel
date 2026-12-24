# NetSentinel 1.0.3 release candidate

- Compare the lookup server IP with active adapter DNS addresses. Unknown names, malformed headers and failed lookups cannot produce a mismatch on their own. Query answers are excluded. Toolkit shows when a comparison is unavailable.
- Remove the open-resolver claim. Local DNS output cannot establish whether arbitrary external clients can use that server.
- Show wildcard IPv4 TCP listeners as informational findings with process IDs and ports. They no longer reduce the score. Count established external IPv4 sessions per process ID and exclude private and loopback traffic. At 25 or more, one low-severity finding costs four points in total.
- Exclude informational findings from the dashboard warning count. The feed retains them for review.

# NetSentinel 1.0.2 release candidate

- Wired the new-device preference to watcher and discovery notifications. A muted observation stays recorded without a delayed notification.
- Shared normalized device history across concurrent observations. Fixed compact MAC parsing and kept distinct devices from suppressing one another.
- Replaced the last-three notification preview with a scrollable session history. New arrivals remain unread while reviewing an earlier snapshot.
- Changing alerts no longer rewrites the Windows startup setting or restarts performance sampling.
- Recheck connectivity and network identity before scoring. Propagate discovery exceptions to the audit failure handler.
- Added disk, concurrency, simulated audit, watcher scheduling and offscreen WPF regression tests.

# NetSentinel 1.0.1

- Failed, cancelled and disconnected audits show an unavailable score. Details appear in the activity log.
- Background checks monitor gateway and ARP observations and Wi-Fi security changes. Settings can pause these checks independently of telemetry.
- Paused telemetry stays paused across startup, network refresh and sampling changes.
- Multiple access points sharing a network name are informational. Informational findings no longer reduce the score.
- Gateway comparisons use separate network records. The old global address lacks a network identity, so version 1.0.1 ignores it and learns a new baseline on an eligible audit. Verify the first reading on each network.
- Added automated regression checks and MSI upgrade metadata checks.
