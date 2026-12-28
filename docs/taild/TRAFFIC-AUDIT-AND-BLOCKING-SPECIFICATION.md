# Android traffic audit and app blocking (R33)

Authoritative contract for app/IP traffic auditing, domain attribution estimates and
app blocking in TailD for Android. It extends the
[Android specification](ANDROID-EXPANSION-PROPOSAL.md). Status and open work are in
the repository's issues, not here. F0 is app/UID control; F2 is the traffic audit.

## Integration design

Source pin: ShizuWall `8a51d90ec7fed3d2e53e027fe997052403ec6859`.
`FirewallCommands.kt` controls chain 3 and package networking;
`PerUidFirewall.kt` resolves profile-aware package keys to UIDs, deduplicates rules
per UID and dispatches per-operation outcomes through Shizuku, local ADB or root.
`ShizuWallUserService.kt` calls the platform UID firewall method; it does not
provide destination flow or byte counters. Its foreground-task watcher is not a
network socket-owner lookup. Preserve this distinction in implementation/UI.

Integrated product design:

1. A narrowly scoped ShizuWall-style app/UID control integration, inside TailD's
   native app: not a second VPN or a requirement to run a separate ShizuWall app.
   Explicit optional Shizuku support only; do not add multiple privilege backends
   speculatively.
2. Identify an app by Android user/profile + UID + package(s), preserving shared
   UIDs and unknown ownership. On API 29+, assess the active VpnService's supported
   `ConnectivityManager.getConnectionOwnerUid` TCP/UDP tuple lookup first. Shizuku
   is not inherently required for this lookup. A UID is not proof that exactly
   one package issued the flow. Do not use foreground-app state as attribution.
3. Add passive local byte observations to the existing Tailscale packet path.
   The core's `net/tstun.Wrapper.SetConnectionCounter` has one consumer slot, used by
   the netlog logger. Do not overwrite it, enable cloud network logging
   or reuse raw diagnostic packet capture as a permanent collector.
   Its byte count is the observed IP packet length (including IP/transport headers),
   not decrypted application payload or encrypted WireGuard/DERP transport overhead.
4. Join measured app/IP/direction bytes to local resolver replies and matching
   Control D endpoint/client facts. `Resolver.Query` sees local/forwarded replies,
   but currently supplies no TailD observation feed. Export only DNS metadata,
   not packet payloads; keep queueing/storage off the packet/resolver hot path and
   expose dropped observations/unknown coverage. Shared-core changes need their
   normal trusted integration path, not edits to the module cache.
5. Show Applications -> selected app -> measured upload/download, destination IPs,
   candidate domains and separately labeled estimated bytes. Domain totals retain
   equal weights and an unmatched group. Explicit app block/unblock uses
   the optional privileged backend, independently of audit opt-in or DNS policy.

Coverage must remain visible: Tailscale path counts cover configured captured
routes; excluded traffic has no flow/domain evidence there. For the requested per-APK usage view, first evaluate Android
NetworkStatsManager as the separate whole-app historical total, with actual
usage-access and OEM/VPN accounting proof. Verify whether an already authorized
Shizuku backend can provide the needed stats or a supported Usage Access grant
is required; do not assume shell privilege supplies every stats API. Show total
app usage separately from the subset with Tailscale flow/domain evidence. These
totals cannot identify domains and must never be silently added to overlapping
Tailscale counters. Verify Android VPN UID reassignment before aggregating app
usage: the VPN-owner UID and original app UIDs can represent overlapping work.
No routing change, exit-node activation, system-wide redirection, privileged grant
or device mutation is authorized merely to fill these metrics.

Do not copy ShizuWall's global chain disable/reset or clone-mirroring behavior into
TailD. Rule ownership/coexistence, reboot/backend loss and explicit recovery require
real proof. Review its GPL-3.0 source obligations before copying implementation;
tracker data is separately licensed and not required for this integration.

Sources: [ShizuWall commands](https://github.com/AhmetCanArslan/ShizuWall/blob/8a51d90ec7fed3d2e53e027fe997052403ec6859/app/src/main/java/com/arslan/shizuwall/firewall/FirewallCommands.kt),
[per-UID backend](https://github.com/AhmetCanArslan/ShizuWall/blob/8a51d90ec7fed3d2e53e027fe997052403ec6859/app/src/main/java/com/arslan/shizuwall/firewall/PerUidFirewall.kt),
[user service](https://github.com/AhmetCanArslan/ShizuWall/blob/8a51d90ec7fed3d2e53e027fe997052403ec6859/app/src/main/java/com/arslan/shizuwall/shizuku/ShizuWallUserService.kt),
[Android connection ownership](https://developer.android.com/reference/android/net/ConnectivityManager#getConnectionOwnerUid(int,%20java.net.InetSocketAddress,%20java.net.InetSocketAddress)),
[Android historical UID statistics](https://developer.android.com/reference/android/app/usage/NetworkStatsManager).

## F0 Android control implementation contract

Use the official Shizuku 13.1.5 API/provider and one non-daemon, typed UserService.
No arbitrary shell/command RPC, second VPN, foreground-app watcher or copied
ShizuWall implementation is required. ShizuWall informs the platform integration;
its chain-3 global reset/disable behavior is deliberately not imported. Bundle
the Shizuku API's MIT notice. The existing minimum API remains 26; the optional
firewall backend requires actual capability/readback proof (initial target API
33+ platform interfaces), with an explicit unavailable state elsewhere.

Select OEM deny chain 2 (platform chain 8) for TailD's own rules, avoiding the
chain 3 used by ShizuWall. This does not imply exclusive OS ownership. Read the
complete chain membership and enabled state through the platform's TrafficController
dump plus typed ConnectivityService calls before any write. Reject unsupported,
partial or contradictory evidence. If a disabled chain contains existing deny
rules, refuse to activate it: doing so would change someone else's effective
policy. Activation of an empty chain is part of the user's explicit reviewed
first block. Never globally disable/reset a chain or replace its rule list.
Removing the final TailD rule can leave its empty chain enabled; that has no
blocked UID and avoids disabling concurrent external policy.

App control has its own main
attribution. Show the same destination in bottom navigation and the wide/landscape
rail; preserve selected-state semantics, automatic theme tint and minimum touch
targets. Dashboard Applications is the destination for F2 traffic metrics.
Optional Shizuku setup is explicit; basic dashboards and audit-only use remain
available without it. Select Android profile explicitly and group packages by
full UID. Show all packages affected by a shared UID. Identity comprises profile,
UID, sorted package names, signing certificates and installation/update generation.
Never infer ownership from the foreground app or permit blocking TailD's own UID
or platform/system UIDs. Re-read identity and rules before applying the reviewed
change; reject a changed profile/package/UID or stale rule snapshot.

Persist a private intent/ownership record before the single platform mutation.
Block only an initially permitted UID; do not claim an existing deny rule as
TailD-owned. Remove only a recorded TailD block with unchanged identity and
expected state. A recorded-rule recovery action inspects the record's full UID/profile, including
when opened from another profile's view, and selects that verified profile for
subsequent review. Retain pending/unknown outcomes after service loss or ambiguous
readback, disable further writes until explicit reconciliation, and never retry a
mutation automatically. Existing Android APIs provide no atomic compare-and-swap
against independent tools: preflight/readback detects observable conflicts, while
identical concurrent writes remain indistinguishable. Describe the observed TailD
rule rather than promising global Internet permission across all other policies.

Binding/setup/view refresh and process restart are read-only. No boot-time
Shizuku provisioning, permission grant, automatic re-block or hidden daemon is
added. On backend loss, existing blocks may remain; show their unknown effective
state and a reconnect/restore path. After reboot, query actual state and show
inactive requests instead of silently reapplying them. Recovery must work by
reconnecting Shizuku and removing only recorded blocks; verify the isolated OS
reboot behavior separately. Keep this ownership journal separate from opt-in
analytics/history and provider credentials.

Acceptance requires a real optional Shizuku connection and native app selection,
reviewed block, independently observed prevented fixture traffic, readback,
unblock and restored fixture traffic. Include shared UID, another Android profile,
preexisting other-chain and same-chain rules, stale identity, pending failures,
process restart, backend loss and reboot recovery. Only task-owned emulator apps
and policies may be changed during these checks.

## F2 Android implementation contract

Use the existing Android `tun.Device` boundary in `libtailscale/net.go`: wrap
its real kernel descriptor, observe returned Read packets and only successfully
written Write packets, and preserve every return value/device event/lifecycle.
Read is upload; Write is download. The pinned unmonitored Android NativeTun returns
bytes from Write despite its interface documentation describing packets. Preserve
that actual return value; account successful complete writes and retain partial
success bytes without inventing packet/destination identity. Replacement-device retries must not count a
failed write as delivered. Do not replace the core's connection counter, resolver,
netlog consumer or shared-core pin for this observation seam.

The native observer is off by default and follows Collect analytics. Use one
bounded metadata queue per recording session and an off-path worker; no UID
lookup, JNI call, persistence or blocking send belongs on the packet path. Copy
only bounded DNS-message data for off-path metadata parsing; discard it after
parsing and never persist/export payloads. Preserve packet lengths, protocol,
addresses/ports, observation time, recording/session and immutable TUN route/DNS
configuration identity. Stamp the existing physical-network change generation on
observations and invalidate DNS joins across that generation; network events are
zero-byte coverage records, never fabricated packets. Count unsupported parsing, missing ownership, queue loss
and ambiguous sink outcomes explicitly. Turning recording off or deleting history
invalidates the old session without changing the VPN or replaying a batch.

Use the active VPN owner's public API 29+ TCP/UDP tuple lookup off the packet
path. Preserve the lookup time/method, invalid/missing owner and system-resolver
ownership; never substitute a foreground app or relabel old facts after UID or
installation reuse. Snapshot the UID's package set/certificate/install generation
when available; shared UIDs stay grouped. Declare package-query visibility only
for the required app/UID audit view. API 26-28 and unsupported tuples remain
measured but unassigned. A later socket lookup is source evidence with its
inherent timing limits, not a packet-embedded UID.

Keep local traffic in its own version-1 private SQLite/WAL file, serialized by
the existing history writer, leaving existing activity/DNS databases intact.
Recording, deletion and callback acknowledgement use that actor's boundary.
Persist session sequence/readback and counter updates transactionally so a batch
cannot add bytes twice. Retain at most seven days and a bounded fact budget;
record pruning/loss coverage. Aggregate measured facts in bounded source time
buckets with first/last observation times and candidate-set identity. Exact-window
queries include wholly contained facts and separately report overlapping boundary
buckets as unallocated range coverage; never silently clip or prorate counters.
Freeze the selected result/window/revision for detail and export.

Local DNS metadata includes actual questions, answer addresses/TTL, response codes
and resolver address. Join question/reply evidence within its recording/TUN/resolver
scope, retaining unknown query ownership. DNS stub ownership does not identify the
calling app. Device/profile DNS candidate evidence can be shared across apps only
within its proven matching capture scope. Use only preceding eligible answers,
strict versioned ASCII DNS comparison (preserving raw names), the 300-second
analytical window constrained by observed TTL, distinct candidate names and exact
1/N rational estimates. Keep unmatched measured bytes and rounded display totals
separate from those exact estimates. NXDOMAIN or no answer alone is not proof of
blocking. A resolver Block signal is shown as such, on a matched reply: EDE code
15; only unspecified addresses (0.0.0.0 or ::); or REFUSED/NXDOMAIN whose SOA
names `dns.controld.com`. Otherwise preserve the raw DNS outcome.
Provider decisions remain separately
scoped; do not assign them to an app or use their answers for byte attribution
without verified matching device/client/resolver evidence.

Ruling (2026-12-23, user report): the earlier text also excluded a zero address.
Control D never sends EDE, so every block it made was counted as 0 while its own
history showed Blocked. Cost if wrong: a domain whose owner publishes only a zero
address, which no app can reach either, counts as blocked.

Dashboard Applications shows this device's observed VPN traffic: app/UID groups,
received/sent bytes, IP/protocol destinations, candidate domains, equal-weight
estimates, unassigned data and source coverage. App detail links to separately
labeled Control D history for cross-checking the same selected period. Native
search, drill-down and private export use the selected immutable snapshot. App
blocking remains in the main Firewall tab and is independent of collection.

Evaluate Android NetworkStatsManager through the ordinary app's optional Usage
Access grant for broader app totals. Prefer this public path over adding privileged
stats RPC. Show its OS time-bucket/snapshot scope and current-versus-historical UID
identity limitations separately from TUN facts. Prove VPN-owner/app accounting in
the owned fixture; do not sum overlapping sources or present missing permission,
unsupported network types or delayed OS counters as zero. Usage Access is explicit,
revocable and unnecessary for retained/basic DNS views or TUN audit collection.

Acceptance first proves the complete real path using existing testcontrol/DERP,
a tsnet peer, real fixture apps and the actual TailD VPN: packet bytes -> UID ->
observed DNS/candidates -> Applications/detail/export. Include explicit blocked
DNS evidence versus pre-TUN app-block unknowns, shared UID, loss, opt-out/delete,
retention, restart/network/scope changes, source overlap and live automatic theme.
Then finish broader OS-usage capability/accounting acceptance and integrated
regressions. No mock counter or manually seeded database replaces that real path.
All live changes remain confined to the owned isolated emulator/test tailnet.

## Required product behavior

1. Show source-observed app-to-IP traffic, with time,
   direction, protocol and byte counters where genuinely provided. Preserve
   unknown app identity and source coverage. Distinguish a connection attempt,
   firewall permit/block decision, established flow and measured transferred bytes.
2. Prefer passive observations inside the existing Tailscale resolver and VPN
   packet/flow path for traffic that actually traverses that path.
3. Link traffic to locally observed DNS questions/answers when available, using
   Control D device/client-aware history as another separately attributed source.
   Display the measured IP/app evidence and the candidate domain evidence together.
4. Assign equal conditional weight to every distinct eligible domain candidate;
   provide optional estimated per-domain byte allocations without multiplying
   physical traffic totals. Unsupported/ambiguous association is acceptable when
   honestly represented; deterministic domain attribution is not a prerequisite.
5. Provide explicit user-selected app-level block/unblock controls,
   with verified effectiveness, ownership and recovery. Recording or
   opening a dashboard never implicitly blocks an app or changes routing.
6. Retain local privacy, opt-in acquisition, bounded storage, retention/deletion,
   responsive controls and matching scoped drill-down/export. Audit-only use must
   not require enabling enforcement.

## Preferred observation design and coverage

Tailscale is a VPN. Its configured routes determine the traffic carried through
it. Default split-tunnel operation does not mean all public Internet traffic
crosses its TUN; an enabled exit node supplies default routes, subject to explicit
exclusions. Resolver handling and data routing are separate settings.

Do not add a second Android
VpnService, redirect all traffic, enable an exit node or change split tunneling
merely to populate a dashboard. Existing-path measurement can be narrower than
whole-device measurement and must be labeled accordingly.

The inspected shared core exposes DNS request/response processing in
`net/dns/resolver/tsdns.go` (`Resolver.Query`) and packet filter hooks in
`net/tstun/wrap.go`. These establish source seams, not an already implemented or
validated analytics API. Existing hooks have engine/netstack/filter consumers;
never overwrite them or make slow persistence/UI operations block packet handling.
Prefer small passive metadata observations over raw payload capture. Any change
to the separately maintained core requires its existing fork/pin/integration gates.

Record app/UID or process identity only when supported by the observation boundary.
Android's active VPN connection-owner API can associate observable TCP/UDP tuples
with UIDs on API 29+, but TailD's current Android minimum is API 26; older versions
need a separately proven supported path or an explicit unavailable capability.
Shared UIDs, work profiles, process/UID reuse and missing identities remain visible.
Do not assign all app traffic to an arbitrary package sharing its UID.

Each observation records source, host/profile, app identity quality, address
family, route/interface scope, time range, available counters, counter/reset
semantics and allow/block/attempt/flow meaning. Canonical measured totals count a
fact once; overlapping source counters are not summed. Tunnel payload and encrypted
transport overhead must not be silently mixed. Unseen traffic is not zero traffic.

## DNS evidence and equal-weight attribution

An observed resolver reply establishes that a question received particular IP
answers. A later IP packet establishes its destination IP, not the original DNS
name chosen by the application. Several queried names can share the same answer;
cached results, direct IP use and HTTP connection reuse can also leave ambiguity.
Even locally observed DNS improves evidence without creating an application-layer
domain field in every packet. No TLS interception/decryption is required or planned.

Candidate selection must match the traffic's actual host/profile and resolver
binding, endpoint/client scope where applicable, parsed destination IP, and a
preceding resolution within the recorded analytical time window. Start with the
300-second analytical default, recorded with the result and
configurable through the existing bounded query contract. This is an inference
window, not a networking timeout, a DNS TTL claim or a flow-cancellation deadline.
Local observed TTLs may constrain their own evidence; missing TTL is unknown.
Never use a future DNS reply to retrospectively label an earlier flow. Scope or
resolver changes partition candidate selection. Shared endpoint data without a
verified matching client cannot masquerade as this device's DNS history.

Normalize names with a versioned comparison rule and retain original spellings
and source records. Deduplicate candidate **names**, not DNS events: repeated
lookups of one name do not make it more probable than another name. Preserve
genuine repeated DNS events in DNS request totals. Merge matching local/provider
evidence without treating it as independent votes for a name.

For N eligible distinct names, each candidate gets the exact rational weight
`1/N`. This is the user's equal-probability model **conditional on the candidate
set**, not a calibrated probability that the traffic truly belongs to that name.
The candidate set itself can be incomplete. N=1 has all candidate weight but is
still not proof of domain attribution; N=0 stays unmatched/unknown.

Example: one app/IP fact has 12 MB of measured traffic and three eligible names.
Show the measured fact once, list all three names at 1/3 weight, and optionally
show 4 MB estimated attribution to each. Never report 12 MB measured usage for
each domain or 36 MB overall. If allocation is fractional, retain exact rational
amounts and reconcile display rounding without changing measured totals.

Required presentation: `Observed destination`, `DNS candidates`,
`Equal-weight estimate`, analytical window, evidence source/time, ambiguity and
coverage. Preserve the raw measured IP-level view and a separate unknown group.
Give this derived metric its own algorithm/version, such as
`equal-domain-candidate-v1`.

Keep three facts distinct: a provider/local DNS Block decision, an app's current
UID firewall rule, and an individually observed traffic attempt/outcome. Show
blocked DNS entries in an app view only when app identity is supported by the
corresponding observation; endpoint identity alone does not identify an app. A
blocked DNS answer may have no destination IP, so an IP-only join cannot attribute
it. A system resolver/proxy UID is not evidence that a particular caller app
issued the lookup. Preserve unassigned DNS decisions separately. App/IP domain
candidates stay estimates under the rules above. Attempts stopped before the
Tailscale observation path have unknown domain/attempt coverage; do not invent
per-app blocked-domain counts from a deny rule or past successful connections.

Estimated domain candidates must never automatically generate IP/domain/app
blocking rules. Blocking an app, an IP and a Control D profile-domain rule have
different effects and must be explicitly described and selected.

## Blocking design

Prefer a small optional system-firewall integration informed by ShizuWall when
an explicitly authorized Shizuku/ADB/root backend is available and validated.
This avoids claiming another VPN slot and can operate independently of data
being routed through Tailscale. Do not require privileged setup for basic DNS
dashboards or audit viewing, silently select a backend, start a daemon, or change
the existing Android minimum SDK just to copy a reference project.

Verify device/OS/OEM support, shared-UID and cross-profile scope, current firewall
state, rule ownership, reboot/backend-loss behavior and real block/unblock
effectiveness before accepting this path. A successful shell/Binder return alone
does not prove enforcement. Preserve other firewall tools' rules and chain state;
do not copy global disable/reset behavior that clears unrelated policy. Keep a
defined recovery path if backend access disappears with a block still active.

Filtering within the existing Tailscale packet path remains a candidate for
explicitly scoped routed traffic. It is not whole-device blocking unless all
required traffic paths are covered and that routing arrangement is authorized.
Unsupported operation is visible and cannot be relabeled successful enforcement.

## Source review: supplied Android projects

Source review only; neither app was installed, run or built.

| Project/pin | Useful precedent | Integration limit |
| --- | --- | --- |
| FireWall-Blocks `8bca2c22eca77ad0675da35865af5936878a34e2` | TCP/UDP tuple parsing, Android UID lookup and a live attempted-access log; separate Shizuku-based app blocking. | Monitoring routes IPv4 into its own VPN and reads/logs packets without a forwarding path. It does not provide transparent bidirectional byte metering. Normal blocking routes selected blocked apps into a sink. A second VPN conflicts with Tailscale ownership. |
| ShizuWall `297b673fe15c5aec0cf454c57cebe572692ab675` | System app/UID firewall commands, Shizuku/ADB/root control paths, work-profile handling and per-operation outcomes. Better reference for optional non-VPN app blocking. | Reviewed paths set app/UID firewall policy; they do not supply destination-IP flow counters. Backend permissions and OS/OEM support need real proof. Chain ownership and recovery cannot be copied blindly. |

FireWall-Blocks' LICENSE contains permissive MIT-style terms, although GitHub's
license API reports NOASSERTION. ShizuWall declares GPLv3; its bundled tracker data
has a separate ODbL license. Check exact component licenses, dependencies, source
distribution and notices before importing code. Tracker scanning is outside R33.

## Acceptance

| Stage | Required verification |
| --- | --- |
| F0: Android app/UID control | Explicit optional Shizuku setup -> profile/UID-aware app selection -> authorized isolated block -> real prevented connection -> effective readback -> unblock/recovery; backend loss, reboot and owned-rule coexistence. |
| F2: Android app/IP audit and weighted domain view | Real traffic through the current Tailscale path -> UID/app identity where supported -> measured IP/counters -> local/provider DNS candidates -> weighted semantics -> native dashboard/drill-down/export. Verify excluded routes, version capabilities, process restart, network transitions and unchanged VPN/DNS behavior. |

Simulated enforcement never substitutes for real boundaries. Audit evidence must
identify exactly which traffic is seen, attributed, counted or blocked.

## Pinned evidence

- [FireWall-Blocks VPN/monitor parser](https://github.com/shynoiddev/FireWall-Blocks/blob/8bca2c22eca77ad0675da35865af5936878a34e2/app/src/main/java/com/shayan/firewall/FirewallVpnService.kt), lines 208–249, 256–320; only IPv4 TCP/UDP parsing at 274–286 and DNS-query parsing at 299–301.
- [FireWall-Blocks Shizuku control](https://github.com/shynoiddev/FireWall-Blocks/blob/8bca2c22eca77ad0675da35865af5936878a34e2/app/src/main/java/com/shayan/firewall/ShizukuManager.kt).
- [FireWall-Blocks monitoring record](https://github.com/shynoiddev/FireWall-Blocks/blob/8bca2c22eca77ad0675da35865af5936878a34e2/app/src/main/java/com/shayan/firewall/MonitoringLog.kt) and [license](https://github.com/shynoiddev/FireWall-Blocks/blob/8bca2c22eca77ad0675da35865af5936878a34e2/LICENSE).
- [ShizuWall commands](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/app/src/main/java/com/arslan/shizuwall/firewall/FirewallCommands.kt), [per-UID handling](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/app/src/main/java/com/arslan/shizuwall/firewall/PerUidFirewall.kt), [routing executor](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/app/src/main/java/com/arslan/shizuwall/shell/PerUidRoutingExecutor.kt), [Shizuku user service](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/app/src/main/java/com/arslan/shizuwall/shizuku/ShizuWallUserService.kt), [README](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/README.md) and [license](https://github.com/AhmetCanArslan/ShizuWall/blob/297b673fe15c5aec0cf454c57cebe572692ab675/LICENSE.md).
- Android `libtailscale/net.go` route construction; shared core `net/dns/resolver/tsdns.go` and `net/tstun/wrap.go`.
- [Android VPN connection ownership](https://developer.android.com/reference/android/net/ConnectivityManager#getConnectionOwnerUid(int,%20java.net.InetSocketAddress,%20java.net.InetSocketAddress)).
- [Tailscale split-tunnel/exit-node routing](https://tailscale.com/docs/features/exit-nodes) and [HTTP/2 multi-origin connection reuse](https://www.rfc-editor.org/rfc/rfc9113.html#section-9.1.1).
