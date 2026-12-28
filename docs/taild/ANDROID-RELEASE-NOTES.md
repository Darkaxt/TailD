## TailD Android 1.103.312.70

- Accounts: a long press on any account in the list, the current one included,
  offers "Remove from this device". Removing the current account signs this
  phone out of it; its custom DNS setting goes with it.
- The list updates at once after a removal, and a failed removal or switch
  says so instead of being ignored.
- Inherits TailDNS Android 1.103.312+90 with the verified shared core 2ab44e9
  (five upstream Go module updates).
- Audited by Astra 6.3 at bae4a2f: AUTHORIZE (0 findings fixed, 0 declined).

## TailD Android 1.103.312.69

- Firewall diagnosis: the DNS "Blocked" column now counts the replies your DNS
  resolver blocked. It always showed 0 with Control D, because TailD only
  recognized an optional error code that Control D does not send. It now also
  recognizes the 0.0.0.0 / :: answers and Control D's refusal of HTTPS lookups.
  Replies recorded before this version keep their old count and leave the
  24-hour view within a day.
- Same core as .68 (62999ef, TailDNS +89).
- Audited by Fable at 4b98282: AUTHORIZE (3 wording and test notes fixed).

## TailD Android 1.103.312.68

- Firewall: each app can now be blocked on mobile data only, beside the
  existing full block (Android 15 or newer, through Shizuku). It follows
  Android's metered setting, so metered Wi-Fi such as a phone hotspot is
  blocked too, and traffic through the TailD VPN is included.
- Blocks stay removable after the blocked app updates. Restarting the phone
  still ends every block; TailD now says so in a notification and restores
  them after one review.
- New-app prompt: when an app that can use the network is installed, a
  notification offers "Block mobile data" and "Block all". Each opens the
  review; nothing changes before Apply. It starts once the Firewall has
  connected to Shizuku in this version, and has a switch in the Firewall setup
  panel.
- App list: long press pins an app to the top; a filter menu shows blocked
  apps only or hides system apps and apps without network access; an empty
  result says so and clears in one tap.
- TailD records a rule as its own only when it can prove it set it: rules found
  after a restart, refused changes and lost replies no longer change ownership.
- Same core as .67 (62999ef, TailDNS +89). Design ideas from Athena
  (https://github.com/Kin69/Athena).
- Audited by Astra 6.3 at 614c7f0: AUTHORIZE (13 findings fixed, 0 declined).

## TailD Android 1.103.312.67

- Inherits TailDNS Android 1.103.312+89 with the verified shared core 62999ef
  (upstream base 1.107.0), covering +91: a relay (DERP) connection whose TLS
  check fails is now closed instead of left open, and compression coders are
  pooled with no change in behaviour. Keeps all .52 battery changes (10 s
  Wi-Fi hold before metered fallback, no remote log upload, 5-minute idle
  pause). No TailD behaviour changes.
- Audited by Fable at core 62999ef: AUTHORIZE (0 findings fixed, 1 nit
  declined).

## TailD Android 1.103.312.66

- Inherits TailDNS Android 1.103.312+88 with the verified shared core 0997981
  (upstream base 1.107.0), covering +90: an internal work queue that was shut
  down before first use now returns at once instead of blocking forever.
  Keeps all .52 battery changes (10 s Wi-Fi hold before metered fallback, no
  remote log upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.65

- Inherits TailDNS Android 1.103.312+87 with the verified shared core 20e1ddb
  (upstream base 1.107.0), covering +89: Taildrop shares keep their file URI
  and inline text as part of the queued transfer, so a new share with the same
  name and size is no longer merged into an earlier one; screen transitions
  now also animate predictive back gestures; core resolver, LocalBackend and
  route-check updates plus a Go toolchain bump. Keeps all .52 battery changes
  (10 s Wi-Fi hold before metered fallback, no remote log upload, 5-minute
  idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.64

- Inherits TailDNS Android 1.103.312+86 with the verified shared core cb1c4df
  (upstream base 1.107.0), covering +88: additional machine key types
  advertised to control, ts.net names routed through the base resolvers on
  split-DNS systems with a host resolver fallback, cheaper route-table and
  inactive-peer updates in the engine, and a tailscale/wf bump. Keeps all .52
  battery changes (10 s Wi-Fi hold before metered fallback, no remote log
  upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.63

- Inherits TailDNS Android 1.103.312+85 with the verified shared core a826dc4
  (upstream base 1.107.0), covering +86 to +87: leaner magicsock peer and
  endpoint bookkeeping (maps allocated on demand), DERP drop metrics, and
  streamed LocalAPI watch notifications. Keeps all .52 battery changes (10 s
  Wi-Fi hold before metered fallback, no remote log upload, 5-minute idle
  pause). No TailD behaviour changes.

## TailD Android 1.103.312.62

- Inherits TailDNS Android 1.103.312+84 with the verified shared core 336da1d
  (upstream base 1.107.0), covering +84 to +86: stale peer-relay challenge
  rejection, loopback connections kept across link changes, netstack loopback
  port binding, bart routing tables, wireguard-go and compression bumps, DERP
  status read under the status lock, and the upstream Android app's cached
  encrypted preferences and peer details keyed per node. Upstream's new nested
  settings navigation is adapted to TailD's own Preferences page. Keeps all .52
  battery changes (10 s Wi-Fi hold before metered fallback, no remote log
  upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.61

- Inherits TailDNS Android 1.103.312+83 with the verified shared core 8abf57a
  (upstream base 1.107.0), covering +83 to +84: the upstream multiTUN
  lifecycle rewrite (fixes a close-of-closed-channel panic during VPN
  handover) with the fork's held-write retry on the replacement tunnel kept,
  DNS resolver UDP truncation, stale DERP rebind ping handling and netcheck
  DERP port probes. Keeps all .52 battery changes (10 s Wi-Fi hold before
  metered fallback, no remote log upload, 5-minute idle pause). No TailD
  behaviour changes.

## TailD Android 1.103.312.60

- Inherits TailDNS Android 1.103.312+82 with the verified shared core 3ad7b75
  (upstream base 1.107.0), covering +82 to +83: DERP client updates, peer
  relay manager and disco/node key handling changes in the connection layer,
  plus golang.org/x/net, x/crypto and x/sys bumps. Keeps all .52 battery
  changes (10 s Wi-Fi hold before metered fallback, no remote log upload,
  5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.59

- Inherits TailDNS Android 1.103.312+81 with the verified shared core a178ec0
  (upstream base 1.107.0), covering +80 to +82, built with Go 1.27.5: local
  IPv6 endpoints are advertised on the matching port, local endpoint port
  selection is hardened, cached DNS answers are no longer rewritten during
  dial races, a login data race is fixed, plus tun/netmon/dialer and
  wireguard-go updates. Keeps all .52 battery changes (10 s Wi-Fi hold before
  metered fallback, no remote log upload, 5-minute idle pause). No TailD
  behaviour changes.

## TailD Android 1.103.312.58

- Inherits TailDNS Android 1.103.312+80 with the verified shared core 8f2ec87
  (upstream base 1.107.0), covering +78 to +80: transient errors no longer mark
  the connection layer as broken, the DNS-over-TCP query timeout is a
  per-forwarder setting, stale UDP sockets are closed under DERP-only
  debugging, and module updates. Keeps all .52 battery changes (10 s Wi-Fi
  hold before metered fallback, no remote log upload, 5-minute idle pause). No
  TailD behaviour changes.

## TailD Android 1.103.312.57

- Inherits TailDNS Android 1.103.312+78 with the verified shared core eaffbeb
  (upstream base 1.107.0): the control client is reset when the backend shuts
  down, network-map updates that arrive after the connection closed are
  ignored, and wireguard-go is updated. Keeps all .52 battery changes (10 s
  Wi-Fi hold before metered fallback, no remote log upload, 5-minute idle
  pause). No TailD behaviour changes.

## TailD Android 1.103.312.56

- Inherits TailDNS Android 1.103.312+77 with the verified shared core 852c2f1
  (upstream base 1.107.0): when the app knows none of a peer's addresses it now
  still asks that peer (at most every few seconds) to start a direct
  connection instead of staying relayed, DERP connections record whether they
  used post-quantum TLS, and golang.org/x/crypto is updated. User-installed CA
  certificates keep applying to DERP servers (now via upstream's own change).
  Keeps all .52 battery changes (10 s Wi-Fi hold before metered fallback, no
  remote log upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.55

- Inherits TailDNS Android 1.103.312+76 with the verified shared core 468a40f
  (upstream base 1.107.0): pinging a peer that has only an IPv6 address now
  falls back to that address instead of failing, the control connection
  prefers post-quantum HTTPS, WireGuard is updated, and status updates from
  the control server are delivered as a single notification. Keeps all .52
  battery changes (10 s Wi-Fi hold before metered fallback, no remote log
  upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.54

- Inherits TailDNS Android 1.103.312+75 with the verified shared core 144f3ad
  (upstream base 1.107.0): DERP health warnings no longer restart their
  grace period while the client is not polling the control server, audit-log
  restoration is skipped for profiles that have not been saved yet, and
  Service VIP addresses are tracked separately in the router configuration.
  Keeps all .52 battery changes (10 s Wi-Fi hold before metered fallback, no
  remote log upload, 5-minute idle pause). No TailD behaviour changes.

## TailD Android 1.103.312.53

- Inherits TailDNS Android 1.103.312+74 with the verified shared core c403025
  (upstream base 1.107.0): DNS keeps both the IPv4 and IPv6 addresses of
  Tailscale Service VIPs, peer address lookups no longer allocate, and
  WireGuard is updated (GSO packets that arrive without checksum offsets are
  segmented). Keeps all .52 battery changes (10 s Wi-Fi hold before metered
  fallback, no remote log upload, 5-minute idle pause). No TailD behaviour
  changes.

## TailD Android 1.103.312.52

Battery release; same shared core as .51 (1dc94ae, TailDNS 1.103.312+73).

- Wi-Fi flaps no longer wake the cellular radio. When Wi-Fi briefly lost
  validation or a Wi-Fi switcher moved to another access point, the always
  validated cellular network became TailD's chosen network for a few seconds:
  new sockets and the VPN's underlying network were bound to it, and Tailscale
  re-ran STUN, DERP and control traffic over cellular, then again over Wi-Fi.
  TailD now keeps the Wi-Fi network for up to 10 seconds before falling back
  to a metered network; switches to Wi-Fi are still immediate, and a real
  Wi-Fi loss only delays the fallback by those 10 seconds.
- Remote log upload to log.tailscale.com is disabled entirely (the equivalent
  of tailscaled `--no-logs-no-support`, which also disables network flow logs).
  Logs stay local (logcat and the on-device buffer). The legacy "remote
  logging" setting no longer has any effect.
- Pause while idle now engages after 5 minutes with the screen off instead of
  10, and the countdown uses short staged alarms so Android's inexact alarm
  delivery cannot push the pause several minutes late. Media playback and
  calls still defer the pause, and the VPN still reconnects on screen-on.

## TailD Android 1.103.312.51

- Inherits TailDNS Android 1.103.312+73 with the verified shared core 1dc94ae
  (upstream base 1.107.0): received Taildrop files are protected against
  symlink escapes, TLS certificates are verified for IP address server names,
  login errors are reported as connectivity problems, and LAN routes are
  updated after network changes whenever an exit node is in use. The account
  switcher marks the current profile as selected for accessibility services.
  No TailD behaviour changes.

## TailD Android 1.103.312.50

- Inherits TailDNS Android 1.103.312+72 with the verified shared core 47e5c10
  (upstream base 1.107.0), covering TailDNS +69 to +72: captive portal
  detection now runs asynchronously, once per network or connectivity change,
  with backoff retries while connectivity stays impaired; updated gVisor
  netstack and Go modules. The other changes in that span (Windows installer
  fixes, server/connector-only core code and a userspace-mode dial check that
  the Android tunnel never uses) do not change the app. No TailD behaviour
  changes.

## TailD Android 1.103.312.49

- Inherits TailDNS Android 1.103.312+68 with the verified shared core e0c03b1
  (upstream base 1.107.0): upstream serve configuration handling, PCP
  port-mapping updates and connector fixes. No TailD behaviour changes.

## TailD Android 1.103.312.48

- Inherits TailDNS Android 1.103.312+67 with the verified shared core 4f3a77f
  (upstream base 1.107.0, test-only core change): the upstream DNS settings
  screen now reads the DNS configuration from LocalAPI and refreshes it on
  self-node changes, alongside the retained local-DNS controls. No TailD
  behaviour changes.

## TailD Android 1.103.312.47

- Inherits TailDNS Android 1.103.312+66 with the verified shared core 1057748
  (upstream base 1.107.0): node-key expiry handling after wake, a fix for node
  keys moving between nodes, Tailscale-only bootstrap DNS fallback and an
  upstream check that the Go toolchain matches the shared core. No TailD
  behaviour changes.

## TailD Android 1.103.312.46

- Inherits TailDNS Android 1.103.312+65 with the verified shared core 7ecf387:
  upstream WireGuard status timestamps, safer app-connector hooks, an Android
  network-interface fallback and an early HTTP/2 control-connection check. No
  TailD behaviour changes.

## TailD Android 1.103.312.45

- Inherits TailDNS Android 1.103.312+64 with the verified shared core 55384a4:
  upstream network-monitor shutdown fix, removal of a decommissioned DERP
  fallback server and a wireguard-go update. No TailD behaviour changes.

## TailD Android 1.103.312.44

- Updating TailD in place no longer leaves the VPN down. Replacing the package
  stopped the VPN service and nothing restarted it, so the backend came back
  "Running" with no tunnel. TailD now reconnects after an update when the VPN was
  wanted or paused while idle; a VPN you disconnected stays off.
- The Connect switch now starts the VPN when the backend reports Running without
  a tunnel; previously it did nothing in that state.

## TailD Android 1.103.312.43

- Pause while idle: after the screen has been off for 10 minutes (Android may
  deliver the check up to about 7 minutes later) with no media playing and no
  call active, TailD disconnects the VPN, which stops keepalives, DERP and control
  traffic. It reconnects when the screen turns on, when audio playback starts, or
  from the "Paused while idle" notification's Connect action. Turn it off in
  Settings > Pause while idle.

## Earlier

TailD Android 1.103.312.40 includes the verified October 24 TailDNS/core updates
and supports an in-place upgrade from current TailDNS Android installations.
It retains the existing package and signing identity, settings, node identity,
local DNS configuration and SleepManager compatibility. New upstream LocalAPI
requests resolve the application backend per request and deliver provider errors
through the callback. TailD's scoped TailDrop history integration is preserved.

The existing Firewall analysis features remain: each app/shared-UID
row shows IN and OUT bytes for the last 24 hours and a compact hourly
graph. Apps sort by combined traffic descending, then alphabetically. Viewing
traffic and installed-app metadata does not require Shizuku; optional blocking
keeps its existing explicit setup and reviewed actions.
Refreshing preserves the search field and avoids stale failure banners. Expanded
setup appears below the search row so its controls stay visible.

The diagnosis icon opens a separate analysis page with a Vico hourly chart,
separate IN/OUT series, byte/time axes and sortable destination/DNS tables.
Destination traffic bars show concentration; DNS shows questions, replies and
observed blocked replies. App metadata, coverage and packet records open on demand.
Accessible hourly values and exact snapshot export remain available. Unknown and previous
installation identities stay separate. Resolver context never inflates app totals.
Dashboard Applications remains available.

Fix Control D's "Provider record is outside the requested scope" error when its
whole-second CSV response overlaps fractional request boundaries. TailD requests
an explicit whole-second envelope and retains only the exact local half-open
interval, preserving duplicate events and scope/resource checks.

These are observed VPN bytes, not guaranteed whole-device totals. Direct/excluded
traffic, encrypted/unobserved DNS and traffic blocked before the VPN remain outside
that observer. Endpoint DNS history alone cannot identify the originating APK.
Automatic light/dark mode, retained history, existing package/signing identity and
the separate Windows channel are preserved. No provider policy, app rule, routing
or device setting changes automatically.
