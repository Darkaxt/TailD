# TailD staged execution

## December 17 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+87/core
a826dc4c013ef1f5786d3f43800a1f21586aaede (Darkaxt/tailscale PR #86: magicsock
lazy peer/endpoint maps, inline disco-key owners and DERP drop clientmetrics,
localapi streamed watch JSON, tsvet httpmethod analyzer, listpkgs) and Android
1.103.312+85/source 4e172c4c125dda4d4b9289b9f5d4c6cc3bf9948e (core pin only).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261217.

## December 16 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. TailD Windows is
retired (2026-12-15); the PC runs the TailDNS Windows client. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+85/core
d2717cbb3d288d01857620152f0786a11646964d and 1.107.0+86/core
336da1d7853af81c10614059dbe732c0b7ed2cfc (Darkaxt/tailscale PRs #83-#85:
k8s-operator; magicsock stale relay challenges, tsdial link changes, bart Txn
routing, netstack loopback binding, wireguard-go/compress bumps, publicdns
Mullvad removal; magicsock/wgengine status DERP read under the AsOf lock,
tailssh in-flight policy cancellation, proxy-to-grafana tagged nodes, CLI help) and
Android 1.103.312+84/source 8adf53b1fd6e579be18d99fe71f8fe4dbe23ded6
(tailscale-android nested settings/exit-node graphs #994, peer details keyed on
nodeId #992, cached EncryptedSharedPreferences #993, androidvmtest #998).
TailD keeps its flat typed NavHost with fork-owned routes (taild/TailDRoutes.kt).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261216.

## December 13 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+84/core
8abf57abd190cf112acb098fcc2c010ee87439e9 (Darkaxt/tailscale PR #82: QNAP
tarball updates, run0 root command, DNS resolver UDP truncation, magicsock
stale DERP rebind pings, netcheck DERPPort, tstun fake-TUN stats, Funnel
TLS-ALPN-01 tightening) and Android 1.103.312+83/source
8d1a4e08ce2365251b3a2db4d376ebe94ca2e521 (PR #85: upstream multiTUN lifecycle
rewrite with the fork's held-write handover retry kept; PR #86: core pin). No
overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261213.

## December 12 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+83/core
3ad7b75755a1ddc0960b08ba789d034b864160fa (Darkaxt/tailscale PR #81: DERP
client/server, magicsock relay manager, UDP relay server, ipnlocal web client,
tailssh forwarding monitor, types/key, wasm, k8s and module bumps) and Android
1.103.312+82/source 4437f93f85c47e3b5898f929c245bcd2c518e772 (PR #84: core pin
and module bumps). No overlay source file or VERSION.txt (1.107.0) changed, so
only core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261212.

## December 11 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+82/core
a178ec0f92787f4236cddf5b465494180ced2e75 (Darkaxt/tailscale PR #80: Go
toolchain 1.27.5, magicsock IPv6 local endpoints and hardened port selection,
wireguard-go bump, net/pktinfo Windows support, dnscache raceDial fix,
controlclient login data-race fix, conn25 transit-IP checks, acme, ssh and
k8s changes; it also carries core +81 / 44cb0a3 which TailD never pinned) and
Android 1.103.312+81/source 54e8f18e9f39ae029ddbe36347a49fc638ed1f50 (PR #83:
core pin, Go 1.27.5 and module bumps). No overlay source file or VERSION.txt
(1.107.0) changed, so only core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261211.

## December 8 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+80/core
8f2ec87aaba69ff9448af2891d3a585fa9be4022 (Darkaxt/tailscale PR #78: upstream
magicsock no longer marks itself broken on transient errors, DNS forwarder TCP
query timeout became a forwarder field, Windows admin required to enable
Tailscale SSH, conn25 Magic IP ICMP, health, module bumps, k8s/Alpine/OpenBSD
ssh tests) and Android 1.103.312+80/source
8bf14c237853c73782ded8d19f30af63599f212a (PR #82: core pin and module bumps;
upstream's duplicate ExtraRootCAs removal was already applied by the fork). No
overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Compact receipts:
D:/Projects/TailD-support/maintenance/20261208.

## December 7 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+79/core
b7d720be326727c61fff21559865c35fdae8a1a7 (Darkaxt/tailscale PR #77: upstream
magicsock closes old UDP sockets under TS_DEBUG_ALWAYS_USE_DERP, winutil/s4u
limitInfo pin, Restart Manager code removed and restartmgr_windows.go renamed
to subprocess_windows.go (fork extraEnv session-launch helper carried over),
winnet calls the network list manager directly without go-ole, certstore and
ethtool bumps) and Android 1.103.312+79/source
9a61f4ac8aa75a73e616e60ea850141235cbe104 (PR #81: core pin and module bumps
only). No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Compact receipts:
D:/Projects/TailD-support/maintenance/20261207.

## December 6 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+78/core
eaffbebabfeea07235330e1dcec11afd391f86ab (Darkaxt/tailscale PR #76: upstream
feature/acme P-384 key rotation, kubestore/acme shared key refresh, ipnlocal
resets the control client on shutdown, magicsock ignores netmaps on a closed
Conn, wireguard-go bump, SSH registration moved to feature/condregister, test
variant recompile check) and Android 1.103.312+78/source
c832c23ea352e83d6eaa791b80939a3d196ec906 (PR #80: core pin and wireguard-go
only). No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Compact receipts:
D:/Projects/TailD-support/maintenance/20261206.

## December 5 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+77/core
852c2f1d3fc436be95aafe16186d48c7cbdb2fb8 (Darkaxt/tailscale PR #75: upstream
DERP connect TLS post-quantum metrics, blind CallMeMaybe discovery when no peer
endpoints are known, jsonformat SSH durations, x/crypto bump, SSH session
monitor, derper/k8s/serve changes) and Android 1.103.312+77/source
e36d8b4b72245d460835629428bff5d63d22691b (PR #79: upstream user-installed CA
certificates for DERP servers; the fork's equivalent ExtraRootCAs line was
dropped as a duplicate; core pin). No overlay source file or VERSION.txt
(1.107.0) changed, so only core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261205.

## December 4 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+76/core
468a40f789b1cbd59c0cfd5f108c4bdc0389c19b (Darkaxt/tailscale PR #74: upstream
5e622e4 with WireGuard session protocol reporting, post-quantum controlhttp
preference, ML-DSA SSH host keys, wireguard-go 5d2f71d, portmapper metrics and
Windows captive-portal probes bound to the physical interface; the conflict with
the fork's captive-detection binding was resolved on upstream's netns helpers,
keeping IPv6 probe binding) and Android 1.103.312+76/source
da84b0b5312f45461e30b6b96a0274c9242dcd8e (PR #78: IPv6 peer-ping fallback,
core pin). No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Compact receipts:
D:/Projects/TailD-support/maintenance/20261204.

## December 3 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+75/core
144f3ad9c12140a51ed8b95b6cb1c60709e1cc4c (Darkaxt/tailscale PR #73: Service
VIPs kept in the Linux stale-address sweep, Windows subprocess client-metric
upload, Windows MSI updater keeps the client after a failed update, DERP
health warnables keep TimeToVisible outside map poll, auditlog profile-ID guard, conn25
proto/port filter, vet/staticcheck fixes, k8s) and Android 1.103.312+75/source
efcadc433c3fbce4be70db3a493e80343a40ff7b (PR #77: core pin only). No overlay
source file or VERSION.txt (1.107.0) changed, so only core/module/checksum/
overlay-pin constants advance. Compact receipts:
D:/Projects/TailD-support/maintenance/20261203.

## December 2 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+74/core
c403025106c75570b54ab5520e3c0301b62f78e2 (Darkaxt/tailscale PR #72: Service
VIP extraDNS keeps IPv4 and IPv6, allocation-free nodeAddrForNetwork,
wireguard-go bump, taildrop FileOps without Close, k8s-operator recorder
changes) and Android 1.103.312+74/source
5a7f68d2640b131134630187198341e4bc50af02 (PR #76: core pin, wireguard-go,
androidvmtest light/dark smoke tests). No overlay source file or VERSION.txt
(1.107.0) changed, so only core/module/checksum/overlay-pin constants
advance. Compact receipts: D:/Projects/TailD-support/maintenance/20261202.

## December 1 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+73/core
1dc94aeb4e53400ac4494a7664a3f2bd1411b0da (Darkaxt/tailscale PR #71: Taildrop
symlink-escape fix, tlsdial IP server-name verification, per-profile
exit-node/DNS/subnet policy scope, login errors as connectivity health, LAN
routes on link change with any exit node; linkChange conflict kept the
captive-portal reconfigure trigger) and Android
1.103.312+73/source efa13a33714bc80d2ecf621882b7ee6482fecf19 (PR #75: core
pin, androidvmtest tests, UserView selected semantics, x/net direct
requirement, no-op androidFileOps.Close for the new taildrop.FileOps
io.Closer). No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Inheritance run 46607749102 verified and promoted merge 981177f. Signer
closure 81592e116d05eef66cf757bcadca212a40f413de changes the reviewed
scripts/taild tooling from 93c434d only in core/module/checksum/overlay-pin
constants. Compact receipts: D:/Projects/TailD-support/maintenance/20261201.

## November 30 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+72/core
47e5c1070945cedb19b114c44e85f31cb8940c31 (Darkaxt/tailscale PR #70: upstream
captive portal detection coalesced, async and run once per network or
connectivity change; gvisor and six module bumps) and Android
1.103.312+72/source e6362af4f45e5742209e8a96d9b51ae2c6932aab (core pin plus
gvisor/sftp module bumps). No overlay source file or VERSION.txt (1.107.0)
changed, so only core/module/checksum/overlay-pin constants advance.
Inheritance run 46380421816 verified and promoted merge 47c1649. Signer
closure 93c434d27aca6d21e901cd0420890320d52e87cf changes the reviewed
scripts/taild tooling from 4cb9ede only in core/module/checksum/overlay-pin
constants. Compact receipts: D:/Projects/TailD-support/maintenance/20261130.

## November 29 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+71/core
cf5f64d362688ab4e31d9186abfbd03f7d1edcf3 (Darkaxt/tailscale PR #69: upstream
net/tsdial refuses userspace-mode dials to Tailscale routes without a netstack
peer) and Android 1.103.312+71/source 537d094a069197e5f56f65ea306ac0ccbf6bf69c (core pin only).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Inheritance run
46258846602 verified and promoted merge 2542662. Signer closure
4cb9ede6729226828fbd9becaecfa801297c5e2a changes the reviewed scripts/taild
tooling from 842ea69 only in core/module/checksum/overlay-pin constants.
Compact receipts: D:/Projects/TailD-support/maintenance/20261129.

## November 28 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+70/core
2566adb8232fc583ab6aed317b836ee0cb62078e (Darkaxt/tailscale PR #67 refreshed on
main: netstack illumos ping, promvarz varz filtering, conn25 protocol admission,
envknob Setenv/RegisterInt; the November 27 installer fix is preserved) and
Android 1.103.312+70/source b8a0fbcc1853d3b4dd1b024f20818e5fc105cae9 (test-only
androidvmtest smoke tests plus the core pin).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance. Inheritance run
46125041762 verified and promoted merge 6409f05. Signer closure
842ea6994448f276c03d370dba2f99ef76d5d5a0 changes the reviewed scripts/taild
tooling from e0f432f only in core/module/checksum/overlay-pin constants.
Compact receipts: D:/Projects/TailD-support/maintenance/20261128.

## November 27 installer fix maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. The +76
auto-update failed on a locked core image and every failed core step or
rollback left the service stopped; recovery then found TailD.Background
relaunched by the restarted tray. Independently verified prerequisite releases
are TailDNS Windows 1.107.0+69/core 784d139320ac795a153c9d6ac873acacd287f47c
(Darkaxt/tailscale PR #68: retried locked-image replacement, service restart
after a failed rollback) and Android 1.103.312+69/source
6e2fed9cfa35438d9a6a170e0ac912e76e7fac49 (core pin only). The core delta
touches only cmd/taildns-installer; no overlay source file or VERSION.txt
(1.107.0) changed, so only core/module/checksum/overlay-pin constants advance.
TailD recovery now repeats the cooperative collector stop after an actual core
rollback. Inheritance run 45993889370 verified and promoted merge 693651f.
Signer closure e0f432f92500cac51ca63f91b9b5bd59a91bc1f9 changes the reviewed
scripts/taild tooling from ff589bb in core/module/checksum/overlay-pin
constants and the recovery re-quiesce (4731cf7). Compact receipts:
D:/Projects/TailD-support/maintenance/20261127-fix.

## November 27 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+68/core
e0c03b1bb0b6eaf3d1002199f17d2fb615d492eb and Android 1.103.312+68/source
558529f016edc49191da128ea346dd55682af405. No device, provider-policy or
production-history actions are authorized by this maintenance.

The core delta is upstream serve, PCP port-mapping, derpserver test and conn25
changes; none of the 13 overlay source files or VERSION.txt (1.107.0) changed,
so the reviewed overlay output is unchanged and only core/module/checksum/
overlay-pin constants advance. The TailDNS Android upstream delta touched only
Slack-notification tooling and the fork-deleted smoke-test workflow (kept
deleted; Darkaxt/TailDNS PR #70). Inheritance run 45964243435 verified and
promoted merge 39a1935. Signer closure
ff589bb2a0e4273a0a620842c902b30c442b0c06 changes the reviewed scripts/taild tooling from 67bcaad only in
core/module/checksum/overlay-pin constants. Compact receipts:
D:/Projects/TailD-support/maintenance/20261127.

## November 26 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+67/core
4f3a77ffebf14f2fa9207b89d17ba5a77da1b63d and Android 1.103.312+67/source
0890c255164847b1791930bcbc48933dbf03e79d. No device, provider-policy or
production-history actions are authorized by this maintenance.

The core delta is test-only (wgengine/magicsock/endpoint_test.go); all 13
overlay source files and VERSION.txt (1.107.0) are byte-identical, so the
reviewed overlay output is unchanged and only core/module/checksum/overlay-pin
constants advance. TailDNS Android resolved upstream workflow and DNS settings
conflicts manually (Darkaxt/TailDNS PR #69): upstream now reads the DNS
configuration from LocalAPI dns-config keyed on self-node updates, alongside
the retained local-DNS controls. Inheritance run 45789822829 verified and
promoted merge d06a6d8. Signer closure
67bcaad6aa37cb5d2fffcd0e8e8554227b1e32a3 changes the reviewed scripts/taild tooling from 860e0e0 only in
core/module/checksum/overlay-pin constants. Compact receipts:
D:/Projects/TailD-support/maintenance/20261126.

## November 25 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+66/core
1057748f30600db9ae2ca3ce5f0448e854dbee9b and Android 1.103.312+66/source
821a9ac9703d2c941c17d36ddc2454fa1cb99ce3. No device, provider-policy or
production-history actions are authorized by this maintenance.

Upstream core moved its base to 1.107.0, so the reviewed build, core-manifest
and release-signer base constants advance from 1.105.0 (the release channel
already accepts a non-decreasing base with a higher global subversion). The
core merge resolved three conflicts manually (Darkaxt/tailscale PR #64). Of
the 13 overlay source files only client/systray/systray.go changed (upstream
clean shutdown on termination signals); the reviewed overlay transforms apply
unchanged and only that overlay member differs. Inheritance run 45575594155
verified and promoted merge 341f566. Signer closure
860e0e03c30a6010be6bfa8b0b70e18f8cdb0795 changes the reviewed scripts/taild
tooling from 2d03aa9 only in core/module/checksum/overlay-pin and 1.107.0 base
constants (with their focused tests). Compact receipts:
D:/Projects/TailD-support/maintenance/20261125.

## November 24 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+65/core
7ecf3879f4c7ce0af92f21b921996342c2c838af and Android 1.103.312+65/source
274551a29c48ecb9c46e208728bc6a26db870d1d. No device, provider-policy or
production-history actions are authorized by this maintenance.

Compatible require/replace/checksum and overlay/build pins are prepared from
0843000. The core delta (wgengine Status.AsOf, tstun app-connector hooks,
androidbin cgo fallback, ts2021 HTTP/2 check, module bumps and CI) touches none
of the 13 overlay source files. Pin commit 3c7a4b0 was followed by 2d03aa9,
which only removes an accidentally committed bytecode file. Inheritance run
45354028143 verified and promoted merge 4b77a5c. Signer closure
2d03aa9fb54016cb717a004ff307e5f347d88d81 changes the reviewed scripts/taild
tooling from 1f34e64 only in core/module/checksum/overlay-pin constants. Compact receipts:
D:/Projects/TailD-support/maintenance/20261124.

## November 23 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+64/core
55384a43275a1eea64a7d745dd232ba498a12481 and Android 1.103.312+64/source
46d1262cffc3935a47dd910893b8c20ee6a36206. No device, provider-policy or
production-history actions are authorized by this maintenance.

Compatible require/replace/checksum and overlay/build pins are prepared from
2a2858f. The core delta (netmon, dnsfallback, wireguard-go, tests and CI)
touches none of the 13 overlay source files. Inheritance run 45140034439
verified and promoted merge d953fb6. Signer closure
1f34e64c60e6283ea8ab3c78e158633b05151d45 differs from 9644b52 only in
core/module/checksum constants and the reviewed 886c5bf reconciliation entry.
Compact receipts:
D:/Projects/TailD-support/maintenance/20261123.

## November 21 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+63/core
4de429b3bd229acaa4dccd8fbc424c60a5a016df and Android 1.103.312+61/source
886c5bfd4abe0f8eb824234fff22f7627a802dc3. No device, provider-policy or
production-history actions are authorized by this maintenance.

Compatible require/replace/checksum and overlay/build pins are prepared from
42186ba. All 14 immutable overlay inputs and 18 overlay outputs equal the
previous verified source; the full backend suite passes (428, 1 skipped).
TailDNS 886c5bf inherits upstream tailscale-android #959, which conflicts with
TailD's Notifier.kt. 737cb54 adopts upstream's InitialStatus/SelfChange
structure while keeping TailD's prefs/health resets and observation hook; the
reviewed resolution keeps that file (3fe7c636) and is bound to the exact three
blobs. Inheritance run 44913855335 then verified and promoted merge bd3b3b0.
Signer closure 9644b52f6bb9981a6f2f7268efa2b14aa609eb02 differs from b1cee79
only in core/module/checksum constants and is unchanged through bd3b3b0.
Compact receipts: D:/Projects/TailD-support/maintenance/20261121.

## November 20 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+62/core
28dc39f56bd0d969e6c62df71896f506cc75813d and Android 1.103.312+60/source
2746a72e3823f7de9468fd777877c6265a8689e4. No device, provider-policy or
production-history actions are authorized by this maintenance.

Compatible require/replace/checksum and overlay/build pins are prepared from
51e08be. All 14 immutable overlay inputs and 18 overlay outputs equal the
previous verified source; the full backend suite passes (428, 1 skipped).
TailDNS 2746a72 adds one integration-test sentence to the TailDNS README,
which conflicts with TailD's own product README. As for c2a979e, the reviewed
resolution keeps TailD README b3a1a985 byte-identical (it has no inherited
integration-test section) and is bound to the exact three blobs.
Inheritance run 44702051238 then verified and promoted merge eef9466.
Signer closure b1cee79298cd46f32c55a6395d5bdcd2ec1b435a differs from 0bc335d
only in core/module/checksum constants and is unchanged through eef9466.
Compact receipts: D:/Projects/TailD-support/maintenance/20261120.

## November 19 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+61/core
ac39fdc0f1c4642213b92822d76c3192c5e5bc76 and Android 1.103.312+59/source
e6c4c0ec0af83ea441258b92ea9d1fc534fa7e89. No device, provider-policy or
production-history actions are authorized by this maintenance.

Pins are prepared in 0bc335d; all 14 immutable overlay inputs and 18 overlay
outputs are unchanged. Inheritance run 44485827804 correctly refused the one
unreviewed MainActivity.kt conflict: upstream moved About/MDM/ManagedBy returns
to backTo<SettingsRoute>() and gave UserSwitcherView explicit remembered
UserSwitcher/LoginActions data sources. The reviewed resolution keeps the fork
backToPreferences returns and takes the canonical user-switcher block; it is
bound to the exact three blobs for e6c4c0e and guarded by
test_user_switcher_takes_canonical_data_sources_with_fork_returns.
Inheritance run 44486903144 then verified and promoted merge 464b0e8.
Signer closure 0bc335d00b736ee821e9e8c39603403ac6875476 differs from 82690736
only in core/module/checksum constants and is unchanged through 464b0e8.
Compact receipts: D:/Projects/TailD-support/maintenance/20261119.

## November 18 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.105.0+60/core
3b3c23a841a2f2b7bd1cef45005e642cccfb6e6a and Android 1.103.312+58/source
ff6792294c4d11ba191236a307b04e1cfb28cefa. No device, provider-policy or
production-history actions are authorized by this maintenance.

Compatible require/replace/checksum and overlay/build pins are prepared in
82690736. All 14 immutable overlay inputs and 18 overlay outputs equal the
previous verified source; the full backend suite passes (424, 1 skipped).
Signer closure 82690736ee90305f60874c7339c5fda9e2af0b68 differs from b513dbe only
in core/module/checksum constants. The first +66 attempt (run 44268833938)
correctly refused signing because the closure was still bound to b513dbe.
Compact receipts: D:/Projects/TailD-support/maintenance/20261118.

## November 16 upstream maintenance — normal Windows +61 verified

Normal [windows-v1.105.0+61](https://github.com/Darkaxt/TailD/releases/tag/windows-v1.105.0%2B61)
ships exact checked source `19c60c4e72311c7cf154334b1859f50c8b33e332` through43854940845.
All eight fresh backend, Windows production, isolated install/upgrade/rollback/
uninstall, failed-migration recovery, protected signing and publication gates pass.
No installer evidence is reused. Independent public retrieval verifies all eight
assets and 444 payload members, pinned release/package/core Ed25519 signatures
and key identities, source/core/base/sequence/AMD64/schema4, all five core PE
stamps, runtime identities/notices, exact UI assets and compiled R45-R47 behavior.
Installer 117632480 bytes, SHA256 `a3fe358d95ef0fc766f2d954dd5e4ba35b529b3a40487598780fb27fedf5a3a2`.
Executables remain without Authenticode signatures; Ed25519 signs the manifests.

GitHub-owned inheritance43851581144 verifies inherited Android/core/Windows
and promotes the independently reconstructed complete tree `e91e97ef7de7e828a5c6c9a5a394af8d0f24707c`.
Exact-main focused/CodeQL checks 43854551630, 43854551923 pass. The pin-only Android merge
adds exact TailDNS history `8868553df1c27fc6581511f09740854d655de55d` without further tree changes after
compatible require/replace/checksum preparation. All14 immutable overlay inputs
and18outputs remain identical. Immutable signer `b513dbe37e698ada5d8e3be837232222bcc2e67f` changes only
core/module/checksum constants in its import closure; key pins and signing logic
are unchanged. Disabled inherited workflows, scoped writers, isolated production
keys, TailD product/analytics changes and separate update channel remain intact.

TailDNS Windows 1.105.0+59/core `e0ce3e67bf04503317ea4c16f88f899ca49fd12d` and
Android 1.103.312+57/code299137520 independently verify. SleepManager
0.8.0.5/code575 and unchanged Helper1.1.7.1/code1122 independently verify from
history-preserving source `2985185bf6acbf7857a8e88a55c45066628f0a8c` through43841874217.
Its badge-only upstream merge preserves application/shared/Helper/update behavior,
package IDs, persistent common signer, protected pairing, settings and fork origin.
The new core candidate arrived after that paired release and was then promoted
through the complete dependency-ordered core/Android/TailD cycle.

No maintenance blocker or tracked deferral remains. Stage10 remains the sole
ACTIVE TailD product stage. B12, real rollout/rollback/final reconciliation and
original TD-10 device acceptance remain open. No device was installed/controlled,
provider policy changed or production history modified. Previous verified releases
remain. Compact receipts: `D:/Projects/TailD-support/maintenance/20261116`.
This evidence-only closure changes no payload and requires no extra release.

## November 14 upstream maintenance — normal Windows +60 verified

Normal [windows-v1.105.0+60](https://github.com/Darkaxt/TailD/releases/tag/windows-v1.105.0%2B60)
ships exact checked source `ff29b645cf858d7eb0d9e14692c1eb17f582ffe0` through43654635079.
All eight fresh backend, Windows production, isolated install/upgrade/rollback/
uninstall, complete-product failed-migration recovery, signing and publication
gates pass. No installer evidence is reused. Independent public retrieval verifies
all eight assets and 444 payload members, pinned release/package/core
Ed25519 signatures and key identities, exact source/core/base/sequence/AMD64/schema4,
every core PE stamp, bundled runtimes/notices, unchanged Windows UI assets and
compiled R45-R47 history/collector/retention behavior. Installer 117633471
bytes, SHA256 `eadb86b65ff738859506aff881557a5a87465800e5304532dcc0a264194ff27f`. Signing status remains accurately
represented by the manifests; publication performs no device installation.

Original inheritance43651071260 failed before promotion because TailD's hourly
chart retained Vico1 APIs after the canonical Vico3.3.1 migration. The narrow
prepared companion preserves both identity-filtered series, stacking/theme colors,
88/132dp heights, byte/hour labels, full-width noninteractive layout and existing
empty/zero/accessibility behavior. Exact Gradle/companion inputs and complete
outputs validate atomically before writes. The sole dependency conflict preserves
both canonical Coil3 networking and TailD OkHttp/Shizuku/AIDL/UI-test dependencies.
Focused regressions and independent full tree5f5e9583 pass; corrected GitHub
inheritance43653179092 passes Android/core/Windows gates and isolated FF promotion.
Exact-main focused43654408569 and CodeQL43654407303 pass. Both histories, exact
TailDNS65f924c4/core09218454 pins, immutable signer8d0f239e, disabled inherited
workflows, scoped writers, production signing isolation and separate channel remain.

TailDNS Windows1.105.0+58 and Android1.103.312+56/code299116020 independently verify.
SleepManager0.8.0.4/code574 and unchanged Helper1.1.7.1/code1122 independently verify
from exact history-preserving source `505118b2680b4b189e9195de8bb47c4c33dce316`. Its two upstream badge
commits change no application/shared/Helper/updater/signing behavior. Permanent
common certificate, paired permissions, settings and fork origin remain intact.

This maintenance is verified; no maintenance blocker or deferral remains.
Stage10 remains the sole ACTIVE TailD product stage; B12, real rollout/rollback/
final reconciliation and original TD-10 device acceptance remain open. No device,
provider-policy or production-history action occurred. Previous verified releases
are retained. Compact receipts: `D:/Projects/TailD-support/maintenance/20261114`.
This evidence-only reconciliation changes no payload and requires no extra release.

## November 13 upstream maintenance — normal Windows +59 verified

Normal [windows-v1.105.0+59](https://github.com/Darkaxt/TailD/releases/tag/windows-v1.105.0%2B59)
ships exact checked source `bea5f544996cea670f7915a8a100558dcc6d2c69` through43396989833.
All8fresh backend, production-build, isolated install/upgrade/rollback/uninstall,
complete-product failed-migration recovery, signing and publication gates pass;
no installer evidence is reused. Independent public retrieval verifies8assets/
444members, pinned release/package/core Ed25519 signatures and identities,
exact source/core/base/sequence/AMD64/schema4, all core PE stamps, runtimes/notices,
unchanged UI assets and compiled R45-R47 background-retention/collector behavior.
Installer117610713bytes, SHA256`6c8e386d8154b502ec0ddadb3004ff1bb168ed278a47062b752e3e741cac6faf`.
Signing status is unchanged and accurately described by the manifests.

GitHub inherit43393847269 preserves both histories and the independently
reconstructed tree, exact verified TailDNS298ce62b/core82faf5dc pins, TailD settings,
navigation, DNS overrides, isolated writer/signer boundaries and separate channel.
Checked Dependabot PR2 updates only compatible development lockfile entries;
GitHub alert26 is fixed. Inherited release/detection workflows remain disabled.

TailDNS Windows1.105.0+57 and Android1.103.312+55/code299092630 independently verify.
SleepManager0.8.0.3/code573 and unchanged Helper1.1.7.1/code1122 independently verify
from exact history-preserving merge `e557bdb59e8bada826433e51a00ed4d39a4b1e3b`. Package IDs, permanent
common certificate, signature-protected pairing, settings and fork origin remain.
Previous releases are retained. Stage10 remains the sole ACTIVE TailD product
stage; B12 and original TD-10 acceptance remain open. No device installation,
provider-policy change, live-history operation or new device acceptance occurs.
Compact receipts: `D:/Projects/TailD-support/maintenance/20261113`.
This evidence-only reconciliation requires no additional payload release.

## November 12 upstream maintenance

All four normal releases are published and independently verified: TailDNS Windows
1.105.0+56, Android1.103.312+54/code299078090, TailD Windows1.105.0+58 and
SleepManager0.8.0.2/code572 with unchanged Helper1.1.7.1/code1122. Stage10 remains
the sole ACTIVE TailD product stage; B12 and remaining real rollout/rollback/final
reconciliation stay open. No device, provider-policy or production-history actions
occurred. Previous verified releases, identities and separate channels remain.

Core PR54/b179c166 passes trusted43169180673, including newly required netns tests,
before merge0ecf80badaf971f6859dafda1156e1706586efe7. Canonical netns ControlContext behavior preserves
namespace-first socket setup, caller context/hooks and error/proxy/disabled semantics.
Fork DNS/tray/installer/updater/rollback/branding/version source remains intact.
Isolated43169636215 ships4independently verified assets, pinned Ed25519 manifest/key,
exact source/base/sequence/architecture/notices and all5PE hashes/source stamps.

Android capture43171244622 exposed an already-resolved workflow-only conflict being
sent to the strict source resolver. Repair51e11871 checks MERGE_HEAD and invokes
the unchanged strict resolver only while Git source stages remain. Four real Git
cases and exact upstream composition preserve both parents/fork policy; unknown
source conflicts still abort. Refreshed43173035159 succeeds. PR44/263e9822 passes
trusted43173233548 and all exact Android/tidy/license gates before merge
4932e51d1f82e959c9d0f3a07f6bd0277e9d1b0d. Canonical changes are integration-test diagnostics/artifacts;
product code is unchanged and exact verified core pins/sums update together.
Isolated43175644235 publishes7independently verified assets: package/brand/name/code,
pinned APK signer,4ABI core identities, provenance and companion Windows payloads.
Frozen Android base1.103.312 is preserved.

TailD preparation/sign closurefcd7bcd9 changes only exact core/module/sum constants;
all14immutable inputs and18overlay outputs equal the previous verified source.
GitHub43177170242 checks inherited Android/core/Windows and ordinarily promotes
14e64d2ef53db99704b1db92fe5aebbdaecf89b9, exact parents2c6da055+4932e51/tree56cf4c60. Independent
Git reconstruction matches. Exact-main focused43179750404 and CodeQL43179750284
pass. Disabled inherited workflows, scoped writers/isolated signing, R45-R47
runtime/history/UI, source-aware labels and separate update channel are preserved.
Normal43180103229 passes all8fresh backend/production-build/isolated lifecycle/
failed-migration/signing/publication gates; no installer evidence is reused.
Independent retrieval verifies8assets/444members, pinned release/package/core
signatures/key identities, exact source/core/base/sequence/AMD64/schema4, allPE
stamps, runtimes/notices, exact UI and compiled R45-R47 behavior. Installer
117603161bytes, SHA256`7c059c059908a25c445116ddfaae7d44bed7c825ff7b9ce57eb96eba8aa0455f`.

SleepManager merges all3exact upstream badge/documentation commits through
1be00c5680d729d17b51908e427f75466712c17a without conflict or runtime changes.
Actual upstream stays0.8.0/code570; fork Main0.8.0.2/code572 and unchanged Helper
1.1.7.1/code1122 preserve package-aware VPN selection/exact restore tokens, settings,
signature permissions, persistent common signer and Darkaxt-only updates.
Clean signed pair, focused integration/updater/UI-state contracts, Python artifact
tests and lint-vital pass via native readiness3c09b9d2/attempt1/workflow3dc7a9d9,
with actual required resource profile and whole-tree/daemon exit verified.
GitHub43183000541 passes signing, Helper compatibility, instrumentation/emulator
E2E/responsive-UI and normal publication fromf9b8be4065a3ad67655ee142533161bb524d47dc. Four independently
downloaded assets verify package IDs/names/codes/common signer/v2/permissions,
hashes/manifest URLs/source/tag; upstream history has zero behind.

Scoped private signing input and spent build/cache/native/public verification output
are transactionally removed after their last consumers; compact source/signature/
terminal receipts remain at `D:/Projects/TailD-support/maintenance/20261112`. Original keys/credential stores
are unchanged and retained evidence has no plaintext signing input. Evidence-only
reconciliation changes no payload and requires no additional release. CI is not
real-device Stage10/B12 or TD-10 acceptance.

## November 11 upstream maintenance

All four normal releases are published and independently verified: TailDNS Windows
1.105.0+55, Android1.103.312+53/code299063650, TailD Windows1.105.0+57 and
SleepManager0.8.0.1/code571 with unchanged Helper1.1.7.1/code1122. Stage10 remains
the sole ACTIVE TailD product stage; B12 and remaining real rollout/rollback/final
reconciliation stay open. No device, provider-policy or production-history actions
were performed; previous verified releases and separate update channels remain.

The failed core capture exposed workflow-policy and captive-dial conflicts.
Repair3e0c96e restores only the exact fork workflow tree before accepting one
three-blob-bound captive hunk. It preserves canonical ControlContext and the fork
network-family argument plus every non-conflicting merged byte; unknown source
conflicts still fail. Real Git and focused regressions pass. Trusted42975137496
checks exact PR53/e736888; mergefeff6ade5be38f10c48e8c644b8881ed1bb21b7b ships through isolated42976274027.
Independent retrieval verifies four assets, checksums, pinned Ed25519 manifest/key,
source/base/sequence/architecture and all five daemon/CLI/resolver/tray/installer PEs.

Android PR43/acb22dd passes trusted42977064601 and all exact Android/tidy/license
checks before merge3a192a84f81d4eaa2aa2e5adb74f2b9d452ba5de. Canonical peer/managed-by modernization
retains the TailDNS deep-link scheme and DNS contracts. Isolated42979467536 ships
seven verified assets, the pinned APK signer/package/brand/name/code, four ABI core
identities and companion Windows payloads/notices. Frozen upstream base1.103.312
is preserved; shared core is exactfeff6ade5be38f10c48e8c644b8881ed1bb21b7b.

TailD pin/signer preparation0d7dc2e preserves14immutable inputs/18overlay outputs.
The one peer-details conflict integrates canonical lifecycle/data-source/ping/
favorites/TV behavior with DevicePresenceName and all five TailD detail rows.
Exact common/prepared/upstream blob reconciliation rejects drift. Focused regression,
canonical-matching formatter and real Git composition pass. GitHub42981466399
verifies full inherited Android/core/Windows and ordinarily promotes exact
e471ec5e7b025729223d44e7e1998b5dc3814b2a, parentsd780807+3a192a8/treefc8069ca. Exact-main focused
42983299983 and CodeQL42983299506 pass. Disabled inherited workflows, isolated
writers/signers, source-aware UI and R45-R47 history/background behavior survive.

Normal TailD42983616464 passes all eight fresh backend/production-build/isolated
install-upgrade-rollback-uninstall/failed-migration/signing/publication jobs; no
installer evidence is reused. Independent public verification covers all eight
assets/444members, pinned release/package/core signatures/key identities, exact
source/core/base/sequence/AMD64/schema4, runtime identities/notices, UI assets and
compiled R45-R47 behavior. Installer117602219bytes, SHA256
`21516e933f3ed40b25e5c6e9304aed2d02351bd3f9ff66c1a82bba4a54f4f2a2`. Existing truthful executable signing status is retained.

SleepManager merges two exact commits through76d1f0ca689a259bdbf87ca40fe526ae1cc0190b,
including actual upstream0.8.0/code570. Optional Key Mapper4.7+ owned pause/restore
and worker-based Home refresh integrate normally. Four document/version conflicts
preserve fork history, identities and monotonic0.8.0.1/code571. Tailscale/TailDNS
active-client/restore contracts, Helper/shared source, signature permissions,
permanent common signer and fork-only update origin stay unchanged. Local clean
signed pair, integration/updater/UI-state tests and lint-vital pass through native
readinessb0967b37/workflow543a7b5e with verified tree/daemon exit and resource profile.
GitHub42987228718 passes all signing/emulator/publication gates from
76b4c17e6c5abbb6c4715a58c6c1e6fa096b1307. Four independently retrieved public assets verify both package
IDs, versions/codes, common signer, v2 signatures, protected permissions, hashes,
manifest URLs and exact source/tag; upstream ancestry has zero behind.

Spent task builds/caches/downloads/extractions and scoped private signing-input
JSON are transactionally cleaned after their consumers exit. Retained evidence
contains no plaintext signing input; original credentials and keys stay unchanged.
Compact exact-source/signature/terminal verification receipts: `D:/Projects/TailD-support/maintenance/20261111`.
This evidence-only reconciliation changes no payload and requires no new release.

## November 10 upstream maintenance

All four normal releases are published and independently verified: TailDNS
Windows1.105.0+54, TailDNS Android1.103.312+52/code299049310, TailD Windows1.105.0+56,
and SleepManager0.7.3.3/code570 with unchanged Helper1.1.7.1/code1122.
Stage10 remains the sole ACTIVE TailD product stage. B12 and R47 installed-startup
acceptance remain separately open; this heartbeat does not replay expired consent,
install/control a device, change provider policy or operate on live history.

Core PR52 trusted42596577154 verifies exact9924d8e before mergef892debf74644b4b61dc979008a3e2c62e878e41.
Reviewed changes preserve DNS/tray/installer/updater/rollback/branding/version
contracts. Release42769972767 and independent public checks verify checksums,
pinned manifest signature/key, exact source/base/sequence/architecture and payloads.

Android capture first exposes exact workflow/interface/module conflicts. Repair
993c856 restores fork-owned workflows before source reconciliation and restricts
interface resolution to three reviewed blob identities. Failed candidateee61abcd
is never merged: Kotlin detects its missing non-conflicting Application callback.
Correction64526f8 resolves only the reviewed conflict hunk in the merged interface,
preserving every non-conflicting member. Exact Git proof and focused regressions
pass. Trusted42773597661 and ordinary Android/license/tidy checks verify336efa22;
the label-gated Integration job is intentionally skipped. Normal mergea6c4eb78670f9f3ced50f92880f8b2a0d1f48202
and signing42775965596 ship Android+52. Independent verification confirms seven
assets, pinned signer/package/name/code, branding, four ABI embedded core identities,
companion payloads and notices. Frozen upstream Android base remains1.103.312.

TailD core preparation88a78fe changes only the verified core/module/sum constants
and matching overlay/build pins. All14 immutable inputs and18 outputs match reviewed
inventory; immutable signer closure changes only those constants. Actual GitHub
inheritance42777817200 verifies Android/shared-core/Windows and ordinarily promotes
exact3ed0b37f2b57e72fc05c63d96aa4f99b0ca0f7a0, parents51449d3+a6c4eb7 and independently
reconstructed tree6a26eff4. Exact-main focused/CodeQL checks pass. Disabled inherited
workflows, scoped writers and separate update channel remain intact.

Normal TailD42780614488 passes all eight fresh isolated backend/production-build/
install/upgrade/rollback/uninstall/failed-migration/signing/publication jobs. No
installer evidence is reused. Public verification checks eight assets,444 members,
three pinned Ed25519 signatures/key identities, exact source/core/base/sequence/
AMD64/schema4, all core PE stamps, runtimes/notices, unchanged native-tested UI and
compiled R45–R47 methods. Installer117564265 bytes, SHA256
`d26ffa9b96e44e259cef66f247ddeabcdbccce149b8570bb30477245338e2834`. Ed25519 verification is distinct from executable
Authenticode status; the existing truthful manifest status is retained.

SleepManager incorporates three exact upstream commits through90419395a08f591c965e4b8c49a11b36c14835dc,
adding upstream GPL text and README/badge updates. The badge writer stays scoped to
Baggio94/SleepManager. Runtime, Helper, package IDs, signing pin, active-VPN ownership,
restore tokens, settings and fork-only updater are unchanged. Local clean signed
pair, focused contracts and lint-vital pass through native readinessc860b42c /
workflow28c91193 with verified process-tree/daemon exit and required resource profile.
GitHub42783487376 passes required signing/emulator/publication gates. Public normal
release0.7.3.3 verifies both packages/codes/common pinned signer/permissions, all
asset hashes, source/tag and manifest update URLs. Exact upstream history is present.

No device acceptance is inferred from CI. Prior verified releases remain intact.
Spent download/extraction/tool/input/build artifacts are cleaned through reviewed
transactions; a protected temporary local readiness-input cleanup residual is
recorded in the private support checkpoint for manual resolution. It contains no
additional product change and does not require another release. Compact source,
signed metadata and terminal verification receipts: `D:/Projects/TailD-support/maintenance/20261110`.

## November 10 R47 — device history and catch-up

Current delivery: normal `windows-v1.105.0+55`, source
`8a4660cb64c3893d0f9c7e617868ad57463e0d55`, passes all eight jobs in
`42744741061`. Independent public download verifies eight assets, all 444 payload
members, the pinned release/package/core signatures, exact source/core/version,
unchanged native-tested UI assets and compiled coverage/startup corrections.
Installer SHA256: `5eac8da2c647bac74dea237dc4201bba0776dc9caaab4625e9ef676a3a04d0e4`;
size 117562184 bytes. Historical protected broker request
`255d1354f5f25793277318bdedf7733f1f4c8bdf9f154201847347764e400b6e`
returned `approval_timeout`, `launched=false`.

After renewed user direction on November10, preflight independently finds normal
1.105.0+56 already installed from exact3ed0b37 before any retry. No installer is
submitted or replayed. Current read-only verification matches all444 signed
package members and public metadata, active signed f892 core/CLI payloads, correct
uninstall registration and signed installed+55 rollback. With the GUI closed, all
16 authorized endpoints report automatic polling; secondary history is two hours,
main history seven days, and the main retained query returns100 rows. No selected
acquisition or GUI-open signal is used. Node/VPN/DNS preferences, settings, owner/
data binding, READ credential hash, history identity and main sentinel match the
preserved pre-upgrade baseline. Collector/tray working directories are stable.
Maximum observed recent read is14.265seconds; instant reads are not established.

Current installed operation is verified. The historical+56 installer actor/exit
and its original automatic-start receipt are not established by this retry;
broader B12 rollout/rollback/final reconciliation remains open. Compact current
evidence is `D:/Projects/TailD-support/validation/recent-count-20261110/deployment/`.
The superseded task-owned+55 download is removed through its original reviewed
cleanup transaction; installed rollback and previous public releases are preserved.

Stage10 remains the sole ACTIVE stage. Already authorized by the reported defect,
standing reliability repair authority, and the direct request for two hours on
every device/seven days on the main. Beacon is the current main provider endpoint.
Broader B12 remains open. No second product stage, new daemon or schedule.

R47 source work: make the existing primary DNS acquisition perform fair bounded
secondary-endpoint rounds without any GUI; preserve optional selected refresh.
Prioritize visible pending windows, retain unexpired continuations, bound the
round to16 CSV requests, and apply scoped two-hour secondary retention through
the existing maintenance loop. Recent reads/UI expose two-hour/seven-day horizons
and retrieve the latest100 without whole-week materialization.

Integrated validation follows whole-scope source readiness: focused synthetic
collector/ingestion/history/Recent DNS and frontend checks, native rendered
window/count/status evidence and authenticated read-only provider comparisons.
Then exact-main CI, one normal signed release with fresh isolated lifecycle and
failed-migration gates, independent public verification, supported installed
update/verification with genuine administrator consent, and reviewed cleanup.

Current evidence: installed+53 / sourceadef652; BeaconEdge provider148 vs stored43
for the same interval; pending catch-up beginsNovember5 while only00:59/01:00
facts are stored. Main Beacon's417 stored vs427 provider reflects its current
poll cutoff. Two focused regressions fail on missing recent rows and stale
first-read bounds, confirming the scheduling defect. No production mutation.
Source ready for validation (scope `r47-background-dns-history`, existing stage
`stage10`, requirementR47). Required source paths are integrated: runtime.py reuses
the existing primary DNS worker for fair inventory-driven rounds, shared16-request
budgets and endpoint status; ingestion.py services selected dense slices newest
first; recent continuations retain unexpired children and clip expired two-hour
work. history.py adds bounded source-specific expiry using existing schema4
suppression watermarks within the fixed-cutoff maintenance sweep. Recent DNS uses
indexed bounded SQL pages, exact committed horizon metrics and explicit main-week
selection; the existing desktop controls expose the window/count/main binding.
Read-only auth, account scope, shutdown/opt-in and signing/update boundaries remain
in place. Release notes describe the complete R47 behavior. No known source wiring
gap remains; correctness is not yet verified. Source hashes are captured with the
first validation/readiness receipt in the private evidence directory.

First integrated check found test-fixture gaps (missing shared fixture method,
an outdated dense-window threshold and a synthetic clock outside the provider's
calendar-month boundary). These are corrected without changing provider error
semantics. Source review also found that automatic and explicit acquisitions
could own the same endpoint continuation; an exact binding claim now serializes
those paths and transfers background status to an opened view. A held-read
regression covers opening that endpoint while collection is active. This is the
same R47 scope, with updated source hashes before affected revalidation; no
native compilation ticket has yet been issued.

Prepared checks: focused runtime/selection/background/ingestion/history/Recent DNS
regressions (including populated-week bounded reads); existing frontend contracts,
one production Angular build, managed Debug native shell build, and actual native
selection/window/count/stale-reply/viewport validation. Then established full CI,
fresh normal release gates and independent public/installed delivery verification.
Integrated R47 verification: the failing visible-window regressions now pass;
automatic account rounds, fair shared budget, exact binding ownership, pause,
denial/Retry-After, durable restart and source-scoped expiry pass. Bounded SQL
retrieves the latest100 from100005 main-week facts with exact question/type
metrics, without whole-window materialization. Existing affected history,
scheduling and concurrent snapshot checks remain applicable.

Locked frontend contracts/typecheck/production assets pass. Managed native Debug
build uses original receiptdf8ae014cfa237d6f6d90508a0480505, attempt1,
workflow498603d66a53bf5eddfa0eafe818c8de; native exit0 and whole-tree exit verified.
Actual WebView2 at https://taild.local/index.html verifies selected rows, main-week
selection, secondary two-hour totals, counts, stale endpoint replies and850px fit;
no renderer errors. Real authenticated inventory/CSV populates all16 authorized
endpoint sources and15 durable secondary continuations with no GUI, in isolated
history. Initial acquisition is bounded and incomplete coverage remains explicit;
this does not claim all historical catch-up is already complete. An assertion
initially compared fractional capture time with whole-second API boundaries;
inspection of the original persisted reads confirms the actual scoped bounds,
without replaying provider requests or changing production history.

Design-debt reconciliation: existing collector worker, snapshot/history schema,
continuation files and maintenance loop are reused. Exact endpoint ownership is
needed by the two existing acquisition paths; no new service, timer, general
scheduler, schema or credential boundary is introduced. No material current-scope
refactoring requirement or tracked deferral remains.

Normal+54 (source88e97f7) passes42738810214 and independent verification of8assets,
all444payload members, pinned release/package/core signatures, core/base/sequence,
exact native-tested assets and compiled R47 methods. Approved installer request
2488b67aee628c89d4fc37e6d15265cc2fb534457d5a73e23ea1bd363c1a2376 exits0.
Installed payload and preserved identity/settings/history checks pass before live
verification finds two outstanding issues: its first installer-dispatched owner
exits before acquisition, and main Recent DNS disconnects while secondary reads
work. Supported owning-user background start restores collection, without GUI.
The exact-source diagnostic startup also succeeds. Do not call startup resolved
solely from that restoration; reconcile original launch evidence.

Read-only root-cause measurement:165361 coverage attempts create a19176959byte
response, over the16777216byte IPC frame; observations themselves occupy114149
bytes. The Recent-only coverage calculation now streams revision-ordered runs
once for both horizons and returns exact counts/partial flags, preserving later
correction and deletion semantics without full attempt arrays. Source ready for
affected validation: regression for170000 attempts, canonical coverage parity,
real read-only response measurement and original installed read failures. The
frontend and native source/assets are unchanged and their inspected acceptance
remains applicable; no new native build is needed for the Python-only correction.
One corrective normal release must pass its full fresh isolated gates and public/
installed verification. Stage10 stays the sole ACTIVE stage; no tracked deferral.

Startup evidence: the still-running installed tray's actual CWD is
runtime/installer/is-LBIO2B5MZ1.tmp/{app}; its original collector has exited. A
supported owning-user launch with stable runtime CWD starts the actual installed
binary and keeps collection, ETW and the main stream active. No Application Error
event establishes the original exception; AppControl's first bounded interval is
truncated and does not establish an exit cause. The confirmed lifetime/path defect
is corrected at its source: delivery launches core helpers from the installed
parent, the enabled background parent enters its installed directory, and frozen
collector children receive an explicit installed CWD. No sleep, retry, duplicate
writer or new lifecycle service. Do not claim CWD is proven the sole first-exit
cause. Acceptance requires normal installer-started background operation after
the correction, without a supported-start workaround.

Coverage regressions pass, including170000 attempts and canonical correction/
gap/deletion parity. The actual read-only response falls from19176959bytes to
112736bytes, retaining100 rows and exact165347attempt/42unresolved counts; the
observed read is1.84seconds. The minor fixture correction includes the existing
live-observation attempt in its expected count. All source paths for the cohesive
coverage/startup correction are now ready for affected validation. Frontend/native
source is unchanged. The original Stage10/scope identity is retained.

Affected launch, packaged opt-in, shared startup serialization, fixed maintenance
stop and delivery/recovery contracts now pass. The delivery test runner initially
lacked its required private output variable; the fixture environment was corrected
and affected checks pass. No production policy, history reset or credential change.
Coverage and source hashes remain applicable; frontend/native evidence is reused
only for unchanged assets. The next normal release includes the cohesive coverage
and lifetime/path correction and requires fresh isolated acceptance.

Advancement blockers: final corrective public/installed delivery, internal and
being implemented; ordinary installed startup is still unverified for the correction.
R47 remains incomplete. B12 broader real rollout/rollback acceptance stays open.
Tracked deferrals: none. Private evidence:
D:/Projects/TailD-support/validation/recent-count-20261110.

## Current maintenance — upstream promotion, November 9

The bounded maintenance cycle is COMPLETE and independently verified. Stage10
remains the sole ACTIVE stage; B12 real-device rollout/rollback/final reconciliation
remains separately open. No maintenance blocker or tracked deferral remains.

Core PR51 exposes a real Windows captive-login API incompatibility after the
original trusted toolchain download failure recovers. Narrow repair e61d658 joins
the exact selected MibIfRow2 LUID to its adapter address snapshot, preserving
physical-interface/identity/DNS rules. Focused Windows regressions and trusted
42465414003 attempt3 pass exact repaired head. Normal merge5353c2ba publishes
independently verified TailDNS Windows1.105.0+53 through42575284995. The reviewed
WireGuard duplicate-handshake update preserves authentication. DNS/tray/installer/
updater/rollback/branding/version contracts remain intact.

Android PR41 exactb5c9642a changes only matching core requirement/replacement and
checksums. Trusted42576026690 and ordinary Android/tidy/license checks pass.
Normal mergee3ae0bf6 publishes Android1.103.312+51 through42578112471;
public package/code299034740, permanent signer, branding, four ABI
and embedded core identities, companion binaries and notices independently verify.

TailD's five pin/build guards and immutable signerb0f9071 match verified core5353.
All14 public overlay inputs and18 output sources are unchanged. Original inheritance
42579772792 passes product contracts but encounters repeated public-release-edge
HTTP504 downloading exact Gradle/Go distributions. Repair95318c7 uses GitHub's
official immutable asset-ID API only in the read-only validation job, enforcing
asset size/digest and the unchanged source-pinned Gradle checksum. Actual repaired
inheritance42581265475 verifies the complete inherited Android/DNS/
shared Windows-core path and ordinarily promotes exact parents as
`adef652e5cc5115a70b8cbee3a40585e511e328d`. Its tree independently matches prepared source; no conflict
exception or write/signing-boundary change. Exact-main checks42583131292 and
42583130670 pass. Inherited release/detection workflows remain disabled; update
channels remain separate.

Normal TailD Windows1.105.0+53 through42583467943 passes all eight fresh
isolated backend/production-build/install/upgrade/rollback/uninstall/failed-migration/
signing/publication gates, without installer evidence reuse. Independent retrieval
through the official asset-ID API verifies all eight assets and
444 payload members, three pinned Ed25519 signatures
and key identities, exact source/core/base/sequence/AMD64/schema4, every core PE stamp,
bundled runtimes/notices, native-tested UI assets and compiled R45/R46 behavior.

SleepManager incorporates all four upstream commits throughae74e8b4 without rewriting
history. Their changes concern README/badges only; the upstream badge writer is
scoped to its own repository. Main0.7.3.2/code569 retains actual upstream0.7.3;
unchanged Helper1.1.7.1/code1122 retains its existing version. Local focused tests,
release lint-vital and clean signed paired assemblies pass through the installed
Gradle gate with verified daemon exit. GitHub42586298740 passes the full signing
and emulator regression path. Normal paired release0.7.3.2 independently verifies
packages/versions/codes/common pinned signer/hashes/fork-only update URLs and source.
All application/Helper/shared code, active-VPN selection, exact restore ownership,
settings and signature-protected Helper contracts are preserved.

No device installation/control, provider write or live-history operation occurs;
CI is not B12 device acceptance. Previous verified releases remain intact. The
closure assessment finds no acceptance-relevant consolidation requirement.
Compact signed metadata, source verification and reviewed cleanup receipts:
`D:/Projects/TailD-support/maintenance/20261109/upstream`. Documentation receipts require no additional payload release.

## Current maintenance — upstream promotion, November 8

The bounded maintenance cycle is COMPLETE and independently verified. Stage 10
remains the sole ACTIVE stage; B12 real-device rollout/rollback/final reconciliation
remains separately open. No maintenance blocker or tracked deferral remains.

Core PR50 exact7c452474 passes trusted42357133183, merges asb2e34084 and publishes
TailDNS Windows1.105.0+52 through42455498095. Reviewed IPN watcher suspension is
opt-in, preserving existing watch behavior and backend/policy ownership; conn25
reset generations reject stale assignments; older openresolv empty-list handling
preserves signal/stderr errors. Windows DNS/tray/installer/updater/rollback,
branding/version contracts stay intact. Android capture42455881471 creates PR40
exact0788b27a with only matching core requirement/replacement and checksum lines.
Trusted42455978524 and ordinary Android/tidy/license gates pass. Normal merge
64b9ab3e publishes Android1.103.312+50 through42457241747; public package, unchanged
pinned signer, branding, four native ABI/core identities, companions, notices and
monotonic versionCode299020230 independently verify.

TailD's five core pin/build guards match exact verified source/module/sums.
All14 public overlay inputs and18 outputs remain unchanged; focused real-source
overlay/signer contracts pass without skips. Immutable signere027bbc487b7
changes only three core constants in its trusted import closure; keys and signing
logic remain unchanged. GitHub inheritance42458023634 passes merged
backend, Android/DNS/shared Windows-core checks and ordinarily promotes both
parents as `fcca1d8f626dfda5713c75823b540228a2392795`. Its independently reconstructed tree equals
the prepared tree; no conflict exception or new repair is required. Exact-main
checks 42459552593, 42459552186 pass. Inherited detection/releases remain disabled and update
channels separate.

Normal Windows1.105.0+52 through42459694349 passes all eight fresh isolated
backend/build/install/upgrade/rollback/uninstall/failed-migration/signing/publication
gates. Independent public retrieval verifies all eight assets and
444 payload members, pinned release/package/core
Ed25519 signatures/key identities, exact source/core/base/sequence/AMD64/schema4,
all core PE stamps, bundled runtimes/notices, unchanged native-tested UI assets
and compiled R45/R46 behavior. PACKAGING.md records installer size/hash.

SleepManager remains17ahead/0behind with unchanged verified normal0.7.3.1 assets
and healthy current workflow; no redundant release. Scope includes no device
installation/control, provider writes or live-history operations. No CI-to-B12
acceptance claim. The closure assessment finds no scope-relevant consolidation
requirement: pin/overlay/signing mechanisms are reused unchanged. Compact signed
metadata, verification and cleanup receipts: `D:/Projects/TailD-support/maintenance/20261108/upstream`.

## Current maintenance — upstream promotion, November 7

The maintenance release is COMPLETE and independently verified. The existing
Stage 10 remains the sole ACTIVE stage and B12 remains separately open. No required
maintenance implementation blocker or tracked deferral remains.

Core PR49 passes exact trusted checks, merges as `15b8d25f` and publishes verified
TailDNS Windows 1.105.0+51 through 42347360533. Actual Android capture 42347715976
fails on the fork-owned core requirement/checksums; narrow repair `fd57bbf` passes
focused rejection/preservation tests and exact real-merge reproduction. Repaired
capture 42348119462 succeeds. PR39 exact `9b38696` passes trusted 42348230022 and all
ordinary Android/tidy/license checks, merges as `c2a979e` and publishes independently
verified Android 1.103.312+49 through 42349565504, versionCode 299005820. Package,
stable signer, branding, native ABI/core/module identities and notices verify.

TailD's first capture 42350479800 fails before promotion on README/Avatar/SettingsView.
Reviewed preparation preserves product attribution, 48dp avatar actions and labels,
embedded header suppression, analytics/history controls, MDM exit-node guards and
source health while adopting the explicit upstream TV/component APIs. Existing
fork switch semantics remain. Only the exact complete reviewed conflict-blob set
is reconciled; unknown inputs fail closed. Source guards and full merged backend,
Android/DNS/shared Windows core checks pass through inheritance 42350775421.
GitHub-owned promotion preserves both parents and the independently reconstructed
tree `ff815fa49900c81b4536f12708e01ae02c476fab`. Exact-main contracts 42351822107 and
CodeQL 42351821390 pass. Signer `0a6ccd96` changes only reviewed core constants in
its trusted import closure; keys/signing logic stay unchanged.

Normal Windows 1.105.0+51 through release 42352019250 contains exact
source `99b1d5c80976bb1157fd62cfabba0bdc4e7bebeb`. All eight fresh isolated release gates
and independent public signatures/payload/source verification pass. PACKAGING.md
records the exact installer hash/size. R45/R46 Windows runtime, history, analytics
and native UI assets remain unchanged. SleepManager remains 17 ahead / 0 behind with
unchanged independently verified 0.7.3.1 assets/current workflow; no duplicate release.

Closure review finds no further consolidation required for this maintenance scope.
The bounded resolvers preserve explicit ownership and reject unknown conflicts;
no additional Windows runtime or UI refactor is needed for the verified outcome.

Scheduled scope remains source integration and normal release publication only:
no host/device control, provider writes or live-history operations. CI does not
close broader B12 device acceptance. Compact receipts and cleanup evidence:
`D:/Projects/TailD-support/maintenance/20261107/upstream`.

## Current maintenance — upstream promotion, November 6

The maintenance cycle is COMPLETE and independently verified through the normal
Windows +50 release; the existing Stage 10 remains the sole ACTIVE stage and B12
remains separately open. No tracked deferrals or remaining maintenance blockers.
Core PR48 merges as c9777dc3970f after exact trusted checks and publishes verified
TailDNS Windows 1.105.0+50. Android PR38 merges as fb92cde78c48 after exact trusted
and ordinary checks and publishes verified 1.103.312+48, versionCode 298991510. Its initial
runner dependency-retrieval failure is resolved by rerunning only the failed job
on unchanged source. Package/signer/base-version/branding/core identities verify.

TailD's actual inheritance conflict is diagnosed in three typed-navigation files;
reviewed preparation preserves its shell, actual-origin preference return, device
deep links and presence labels. Capture accepts only the exact upstream revision
and complete common/prepared/upstream blob set before resolution. Unknown inputs
fail closed. Synthetic Git rejection/ancestry and source guards pass; full merged
contracts, inherited Android/DNS/shared Windows core and protected promotion pass
through run 42182148476. Exact c6322e4ba7483d6ea27bd64e3f2c33b9be71a4d0 retains both
parents and the prepared tree; promoted-main contracts42184386447 and
CodeQL42184386328 pass. The isolated signer closure changes only reviewed core
constants; production signing keys and signing logic remain unchanged.

Normal release 42184714213 publishes Windows 1.105.0+50 with all eight fresh isolated
release gates. Independent retrieval verifies signatures/key identities, every
asset/payload member, source/core/base/sequence/AMD64/schema4, five core version
stamps, bundled runtimes/notices, native-tested assets and compiled R45/R46 behavior.
PACKAGING.md contains the exact installer hash/size and source record. SleepManager
remains synchronized (17 ahead/0 behind); its unchanged v0.7.3.1 assets and current
workflow match independently verified evidence, so no duplicate release is made.

Scheduled scope remains source integration and normal release publication only:
no host/device installation or control, provider writes or live-history operations.
Broader B12 device rollout/rollback/final reconciliation is not closed by CI.
Private compact verification/cleanup receipts:
`D:/Projects/TailD-support/maintenance/20261106/upstream`.

## Current execution — selected-endpoint DNS, R46

Stage10 remains the sole ACTIVE stage; B12 remains separately open. The user's
reported selector defect authorizes this correction and its normal final release.
Authoritative scope: PRODUCT-SPECIFICATION.md R46. No tracked deferrals.

Acceptance work within this stage:
1. Reproduce provider/local mismatch and incorrect cross-endpoint stream status:
   verified on installed1.105.0+48. BeaconEdge has513 recent provider rows/five
   matching the supplied search; local Recent DNS returns zero for all15 other
   endpoints while labeling each connected to Beacon's stream.
2. Implement and integrate selected-endpoint read acquisition, scoped resumable
   progress, truthful status/partial metrics and native selection lifecycle.
3. Verify the complete selected-provider/native workflow, race/lifecycle and
   existing collection/history/privacy contracts. Preserve Beacon collection.
4. Reconcile R46; commit and pass exact-source checks; publish one normal signed
   Windows release and independently verify all public artifacts and packaged
   behavior. Report actual delivery; no intermediate release.

Selected acquisition, scoped status and native routing are integrated and
verified. Current-source native acceptance displays all five real BeaconEdge
matches with READ CSV in an isolated history while the configured Beacon binding
is unchanged. The native fixture switches populated/empty endpoints and rejects
stale replies. Focused collector, retained-history, replay, rate-limit/denial,
shutdown, strict removal and held-writer admission/cache-read checks pass. The
production frontend and Debug native host compile; served assets/source hashes
are reconciled. Shared schema4, fixed signing closure22a73d90 and core pins are
unchanged. No material consolidation finding or implementation deferral remains.

Exact-source contracts42117961155 and CodeQL42117960967 pass on
`d2a3a6f40549c9ee4d75fb279173b662efb8b49b`. Normal Windows1.105.0+49 publishes
through42118345846 with all eight gates successful, including fresh isolated
lifecycle and complete-product failed-migration recovery. Independent retrieval
verifies all eight public assets,444 payload members, pinned release/package/core
signatures, source/core/base/sequence/AMD64/schema4, bundled runtimes/notices and
the exact native-tested UI. Packaged R46 methods match exact-source compiled
behavior; the native protocol and strict scoped history-removal contract are
present. No release blocker or tracked deferral remains for R46.

The separately authorized installed update completes through protected broker
request9178e0deb080482e8f05cdd3a89a4c1e with installer exit0. All installed payload
members/signatures, active core hashes/version, registration, preserved node/VPN
preferences, both credentials, runtime settings and history file identity verify;
previous+48 is retained for rollback. The installer-dispatched collector exits
after startup; its cause is not established. A single normal installed-product
launch resumes collection, and real installed probes retrieve retained BeaconEdge
facts (no current15-minute requests) and40 recent ZFold7 rows with truthful polling
status and unchanged Beacon binding. The temporary probe owner is stopped. This
does not claim that automatic post-install restart behavior was repaired or that
backend probes were installed-UI clicks. The separately verified native renderer
and packaged identical assets establish the UI boundary. R46 has no remaining
implementation/release deferral. Stage10 stays ACTIVE and broader B12 remains
open. Compact private diagnosis and acceptance:
`D:/Projects/TailD-support/maintenance/20261105/endpoint-mismatch`.

## Verified maintenance — upstream promotion, November 5

Scheduled maintenance remains within the existing sole ACTIVE Stage 10; B12
stays open. No device installation/control, provider writes or private-history
actions are authorized by this cycle. Existing authoritative contracts apply.

Core PR47 exact candidate `89874324` passed trusted no-secret run `41806395155`
and merged as `fefa70d5128a470f374dabc3dded488afb3bcf50`. Normal Windows
`1.105.0+49`, run `41981203984`, independently verifies all public assets,
pinned manifest/key, five payload hashes, source/version/AMD64 and notices;
executables have no Authenticode signature. Reviewed upstream changes preserve
fork DNS/default-outage/split-route policy, Windows elevation, ownership,
tray/installer/updater/rollback and branding/version contracts.

Android PR37 exact candidate `c39f80af` passed trusted `41982295881` plus ordinary
Android/tidy/licence checks, and merged as `fb9be0fb234703cddb931bfb246b4decc9801e73`.
Isolated release `41984063701` publishes normal `1.103.312+47`. Independent
retrieval verifies all assets, unchanged signer/package, versionCode `298976990`,
branding, four native ABI/core identities, notices and debug-policy exclusion.

Dependency order is verified: matching TailD require/replace, sums and
overlay/build guards; immutable signer closure; exact public overlay inputs
and focused contracts; GitHub-owned inheritance `41985531204` with full
Android/DNS/shared Windows checks and isolated promotion; promoted-main
contracts `41987922215` and CodeQL `41987922216`; one normal Windows release
with fresh isolated installer gates and independent public verification.
Exact source `202f0d1cb4e31ad45b775064c9d8b9116d388a0a` contains TailDNS
`fb9be0fb` as an actual parent and has the same tree as the checked preparation.
No R45/runtime/history/UI or provider policy change is included. Private
schema 4 history, credentials, ownership and separate update channels remain.
No tracked maintenance deferrals. Receipts and final readback:
`D:/Projects/TailD-support/maintenance/20261105/upstream`.
Exact public source blobs match all 14 prior input hashes and reproduce the
same 18-member overlay. Focused overlay/channel/recovery-identity and isolated
signer contracts pass without skips. Only three reviewed core identity constants
change within the immutable signer import closure; signing logic/key identity,
runtime/history/analytics and UI remain unchanged.
Both protected signing jobs pin reviewed immutable closure
`22a73d9028c3b5d67365c0821ae112614f28a1f9`. Compared with the previous trusted
`d299a899` closure only the three core identity constants change; candidate
application code never executes in protected signing or inheritance write jobs.

Normal Windows `1.105.0+48`, release `41988258844`, passes all eight gates,
including fresh isolated install/upgrade/rollback/uninstall and complete-product
failed-migration recovery. Independent retrieval verifies all eight assets and
444 payload members, pinned release/package/core signatures and key identities,
exact source/core/base/sequence/AMD64/schema 4, all five core PE version stamps,
unchanged native-tested UI/notices/runtimes and exact compiled R45 behavior.
Installer 117495099 bytes, SHA-256
`5c3be75f0b75065ef1a4e81b2b442f416f7a5d4542150a30f49db721697df780`.
Installer and executables remain **not Authenticode-signed**. SleepManager
remains 17 ahead/0 behind upstream with unchanged verified normal `v0.7.3.1`
assets and a healthy signing run; TailD Android `.40` is unchanged.
Previous verified releases remain available. This receipt does not claim
installation, live CPU validation or real-device Stage 10/B12 acceptance.

## Previous execution — verified upstream promotion, November 4

The scheduled monitor authorizes maintenance within the existing sole ACTIVE
Stage 10. B12 remains open. This cycle performs no device installation/control,
provider writes or live-history actions. Authoritative upstream and packaging
contracts remain unchanged.

Core PR46 candidate `3f722b75` passed trusted no-secret run `41612348049` and
merged as `0f574433b075ee28396779a96ee19e3fe7f02c45`. Normal Windows
`1.105.0+48`, run `41786442657`, independently verifies all public assets,
the pinned Ed25519 manifest, five payloads, source/version and unsigned
Authenticode status. Android PR36 candidate `6cbfa60e` passed trusted run
`41787116706` and ordinary Android, module-tidy and licence checks. Merged
main `c686142e75eca84db22604380e6ea3883cf52357` produces normal
`1.103.312+46` through isolated release `41788755055`. Independent retrieval
verifies its unchanged pinned signer/package, increasing versionCode
`298962550`, branding, four native core identities and absence of the debug
policy assets/parser.

Dependency order is satisfied: reviewed core and Android releases; matching
TailD require/replace, sums, overlay/build guards and signer closure; exact
public overlay inputs and focused contracts; GitHub-owned checked inheritance;
checks on promoted main; one normal Windows release and independent complete
payload verification. All 14 public overlay inputs match their prior verified
hashes and regenerate the same 18-member TailD overlay. Focused overlay,
channel/recovery and signer checks pass with the exact immutable input source.

Signer tooling is immutably pinned to
`d299a8990ec3ff4afc40e63cbabb9a7e3d659026` in both protected signing jobs.
Only three reviewed core constants differ within its previous trusted import
closure; signing logic and production key identity are unchanged. GitHub
inheritance `41790385690` passes required Android/core/Windows checks and
isolated promotion. Actual capture/parents/tree readback verifies promoted
main `677485ebbdd674a8a9240dca70e083a22edc4bbb` contains exact TailDNS main
`c686142e`. Checks `41792631781` and CodeQL `41792631570` pass on that main.
Inherited release/detection workflows remain disabled.

Normal Windows `1.105.0+47`, run `41792987924`, passes all eight release
gates with fresh isolated lifecycle and complete-product failed-migration
recovery evidence. Independent public retrieval verifies all eight assets,
444 members, pinned release/package/core signatures and key identities,
exact source/core/base/sequence/AMD64/schema 4, bundled runtimes/notices,
unchanged UI assets and exact compiled R45 polling/idempotence behavior.
Installer: 117491180 bytes, SHA-256
`28dbee4b9ac9ef0d26a0afddfe4f8fadcbc9f2f5e060f00f373ecf9a9004f77e`.
Executables and installer remain **not Authenticode-signed**. No installation,
provider policy or private history change occurred. Release acceptance passes;
Stage 10 stays ACTIVE and B12 remains separately open.

SleepManager remains 17 ahead / 0 behind unchanged upstream `851a1bdd`;
normal paired release `v0.7.3.1` and manifest hashes match prior independent
verification. No duplicate release is needed. No maintenance deferrals.
Compact receipts: `D:/Projects/TailD-support/maintenance/20261104/upstream`.

## Previous execution — R45 collector CPU correction, November 3

Already authorized by the user's "go ahead". Work belongs to the existing sole
ACTIVE Stage10 and R45; broader B12 stays open. The measured +45 collector uses
roughly one logical CPU, with684/1122 sampled active stacks at DNS/traffic imports,
87 at checkpoint recomputation and48 at cleanup. Receipts are under
`D:/Projects/TailD-support/maintenance/20261103/cpu`.

Compact dependency order: reproduce completed-backfill replay/unchanged writes;
implement durable scoped incremental/recent continuation and hourly historical
correction plus idempotent imports; verify the fully integrated collector and
retention/read contracts with representative synthetic history; commit and run
the established exact-source normal Windows release; independently verify all
delivered assets/payloads; perform the protected installed update, read back
preservation and measure actual collector CPU/I/O; reconcile and clean scratch.
No intermediate slice is released. Current R45 implementation/integration checks
pass: scheduled recent reads, durable scoped restart/offline catch-up, bounded
dense continuation without capped-parent replay, hourly and explicit correction,
DNS multiplicity/deletion, changed traffic counters and unchanged-fact preservation.
The full backend run passes (one platform/tool-specific skip); the subsequent
installer filename allowlist is verified by its complete focused package suite.
Synthetic170704 DNS/30000 traffic facts compare six scheduled opportunities:
+45 takes60.71875 CPU seconds/65.372 wall seconds/210071 SQLite changes;
R45 takes0.03125 CPU seconds/0.064 wall seconds/80 changes and rewrites zero
unchanged facts. Both retain the same exact non-expired counts and pass SQLite
integrity. This comparison uses host SQLite3.50.4, not the packaged3.54.0 runtime,
and does not claim installed CPU behavior. Recipes/receipts are in
`D:/Projects/TailD-support/maintenance/20261103/cpu46`.
Final review reproduced an empty-catalog completion-clock defect. Release41706350699
was explicitly cancelled before signing/publication for that correctness failure,
not elapsed time. A completed zero-read sweep now advances the same hourly clock;
its regression fails before the correction and passes after it. Corrected source
8063d5c passes focused41707607292 and CodeQL41707606538. Fresh normal +46 release
41707984943 passes all eight gates, including complete-product failed-migration
recovery. Independent public retrieval verifies all eight assets/444 members,
pinned package/core/release Ed25519 identities and exact compiled R45 behavior.
Approved broker request2029786c installs+46 with exit0. Installed signatures,
active core, +45 rollback, unchanged history file identity, node/preferences,
settings and both credential hashes pass. No history reset/provider write occurs.
The observer's excessive IPC connection lifetime and transient-state completion
race were corrected without interrupting the collector or its acquisitions.
Final session73744 verifies the durable scoped completion markers, then a live
Recent DNS response (100 rows in3.708s) and120.057 seconds of normal collection.
Traffic completes20:25 UTC and DNS20:45 UTC; both remain complete across ordinary
polls with no recent backlog. With DNS catch-up active, an earlier90-second sample
measures0.2743% total CPU. The final normal sample measures0.59949% total CPU
versus the fresh +45 baseline1.69954%, a64.73% observed reduction. Process read/write
I/O counters average15.901/1.623 MB/s versus60.821/11.793 MB/s; these are process
I/O, not physical SSD bandwidth. Normal acquisition and maintenance remain enabled;
the measurement is not an assertion of constant idle CPU or a permanent CPU cap.
R45 acceptance is satisfied and verified: source regressions/integration,
normal signed release and independent public payload verification, actual approved
installation, preserved live state and measured normal collector operation.
No R45 blocker or tracked deferral remains. Stage10 stays ACTIVE with B12 open.
All exact task D:/Temp and E:/Temp roots are
transactionally removed. Two empty directories under the persistent installer
runtime root remain as the live tray/collector's verified current directory;
the locked cleanup ticket is revoked, with zero retained file bytes and exact
consumer/cleanup conditions recorded in `runtime-retention.json`.
Preserve R44, exact core1007f130, UI/theme, signing isolation and channel identity.

## Current execution — November2 scheduled upstream maintenance

The current heartbeat already authorizes checked upstream integration and normal
signed release publication. Work stays within existing Stage10, the sole ACTIVE
implementation stage; its separate B12 real rollout/rollback boundary stays open.
No device action, provider write or live-history operation belongs to this cycle.

Compact dependency order: review exact core PR45 and its trusted no-secret run;
merge and independently verify the next monotonic Windows release; let GitHub
refresh/check the exact-core Android candidate and publish/verify its normal
signed release; align TailD's exact shared-core require/replace and guards, then
use GitHub's checked inheritance/promotion path and normal signed Windows release.
Reconcile SleepManager against exact upstream history and its last normal paired
APK/update manifest release. Do not release unchanged payloads or evidence-only
changes; retain R44's converging maintenance/scoped DNS behavior and existing UI.

Initial acceptance: PR45 c03deb85 is mergeable and trusted default-main
41292524041 explicitly checks that exact head; workflow source is c72cd933 and
uses read-only/no-secret authority. Reviewed upstream changes bind conn25 tokens
to their responding connector and conservatively omit ACME replacement identity
for unstamped shared-account certificates. Normal/custom DoH without attributable
PeerAPI metadata passes through unchanged; DNS ownership/routes, tray, installer,
updater/rollback, signing, branding and versions are untouched. PR45 promotes the
identical checked tree as1007f130c033871f0539d107b48d63a5f34dfbc0. Normal core
Windows1.105.0+47 passes41400725140; independent download verifies all four
assets, pinned Ed25519 key/signature, exact source/base/sequence, all five AMD64
payload hashes/version stamps, notices and truthful absent Authenticode.
GitHub refresh41401364349 creates AndroidPR35 e9371fb8; its entire diff is the
matching core require/replace and sums. Trusted41401523780 explicitly checks
e9371fb8 and passes all inherited/Android/DNS/core/Windows gates; ordinary
Android41401526061, tidy41401525997 and license41401526299 also pass on that head.
PR35 promotes the identical tree as42d74f47944a953d9c92607b33aced1a6cf80ab5.
Tagv1.103.312+45 is on that exact main, using the unchanged actual Android base;
isolated release41403504443 passes. Independent public retrieval verifies all
seven assets, APK package/branding/version1.103.312+45/code298933800/pinned signer,
four native ABIs, embedded1007f130 core and companion Windows source/notices.
The five TailD core pin/guard files now match that same exact module and checksums;
the reviewed upstream diff touches none of the overlay's inherited inputs.
Focused pin/signer contracts pass; the real inherited-input overlay test is left
to the production Windows build, not claimed from its local fixture skip.
Immutable signer a445a53552b267ba76f1fb95aabf3c5eac1571a6 changes only the reviewed
core identity constants in the signing import closure. Signing code and public
key pins are unchanged; both protected workflow checkouts now select that revision.
GitHub inheritance41404620630 passes the merged backend, Android, DNS and Windows
checks and promotes0ecd2cf034b3fdfa575a8d2590527055bb50525e with exact TailDNS42d74f47
ancestry and the checked prepared tree. Exact focused41406218979 and CodeQL41406218307
pass. Normal windows-v1.105.0+45 passes41406477605, including fresh isolated installer
lifecycle, complete-product failed-migration recovery, production Windows build,
protected package/core/release signing and publication.
Independent public retrieval verifies all eight assets and444 payload members,
three pinned signatures/key identity, source/core/base/sequence/AMD64/schema4,
the exact18-member reviewed overlay, runtime identities/notices and unchanged
native-tested UI. Installer117490183 bytes, SHA-256
00aef3d179fd1941f7ba9d51e72101191a70ca2e8eabb45bc6adf50ccf90e4a2.
Installer/product PE Authenticode remains absent. R44's fixed-cutoff convergence
and scoped DNS reads remain packaged. Current family/release/workflow readback
passes. This maintenance cycle has no remaining blocker or tracked deferral;
Stage10 stays ACTIVE for its separately open B12 boundary. No material design
debt or acceptance-relevant consolidation is found.
SleepManager contains upstream851a1bdd with17 ahead/0 behind; its normalv0.7.3.1
assets match the independently verified receipt and latest signed workflow39377624848
passes. Its sole post-release main difference is documentation; no release needed.

Disposable scripts/logs used E:/Temp/taildns-maintenance-20261102. Native/module/
download scratch used D:/Temp/taildns-maintenance-20261102 for sustained small-file
and native I/O. Reviewed exact-target cleanup after each consumer's exit removes
the downloads, extractions, fixtures and reader environment; both roots are absent.
The original transaction fe7e7d34d05d9b05c303a332d67c7d52 is applied. Retain
compact current receipts/recipes under D:/Projects/TailD-support/maintenance/
20261102/upstream. No historical archive, device acceptance or B12 closure is claimed.

## Current execution — November1 Recent DNS and history incident (R44)

Existing Stage 10 remains the single ACTIVE implementation stage. The user's bug
report and standing instructions already authorize the complete fix, release and
delivery. B12 remains separately open. Helium's extension failure was a user-found
Control D block; its service now resolves and returns HTTP200, without our policy
changes, and is independent of this incident.

Compact execution within Stage 10: preserve a consistent private DB/WAL recovery
input; reproduce the slow read/maintenance behavior and assess damage; implement
the complete scoped fix with focused regressions; verify the native workflow;
commit, publish/independently verify the normal release; deliver through the
protected installer and reconcile actual history/query health; clean spent scratch.

R44's moving-cutoff maintenance defect and unrelated traffic-coverage dependency
are reproduced and corrected. Native retained-history, exact-source CI, normal
signed release, independent public retrieval and actual installed/live checks
pass. The user explicitly chose discard/fresh collection rather than forensic
recovery. Earlier diagnostic checkpoints below record the investigation; the
final reconciliation supersedes their pending-state descriptions. Stage10 remains
ACTIVE only for its pre-existing B12 scope, not an unfinished R44 fix.

Disposable scripts use E:/Temp/taild-dns44-20261101. Native/database/build scratch
uses D:/Temp/taild-dns44-20261101 for sustained small-file/database I/O, with private
ACLs for any recovery input. Preserve needed recovery material until its recovery
purpose is discharged; clean expendable members immediately after last use.
No tracked deferrals or additional ACTIVE stage are introduced.

R44 verification checkpoint: the moving-clock reproduction fails before the fix
and passes with a fixed cutoff per sweep. Recent DNS facts skip unrelated traffic
coverage while dashboard summaries retain their existing source-health contract.
Focused history, recent, analytics and Windows runtime contracts pass on the
installed pinned SQLite3.54.0. A dated loopback-provider test was separately
corrected to use its fixture clock rather than the host's rolling month.
The actual Debug native/Angular/pipe/SQLite workflow at https://taild.local/index.html
renders100 rows from170705 retained decisions in1.398s, with exact seven-day
First seen/Total and policy still pending; search-to-rows takes1.064s. Rendered
evidence and process exit were inspected. Frontend assets/theme are unchanged.
An initial diagnostic shell staged content incorrectly; the fixture build input
was corrected and the complete real workflow rerun successfully.

Private DB/WAL hashes matched the frozen logical view. Windows MSIX AppData
redirection was later found to combine a stale shadow main file with physical
journals. Earlier salvage counts describe that merged view, not quantified loss
from the physical active database. After removing the shadow, a separate read-only
SQLite3.54.0 quick_check of the real10.36GB database independently reports malformed
freelist/traffic-tree references. The original cause of that damage is unproven.
No salvage is activated. Reset and verification use exact resolved file identities;
neither structural salvage success nor fixture acceptance is called live recovery.

Recovery decision: the user subsequently explicitly directs "Delete damaged
history and start fresh". Further forensic salvage is cancelled. Remove only
the damaged observation DB/journals, continuation progress and recovery copies
through reviewed exact-target cleanup; preserve settings/saved queries/credentials
and VPN/provider configuration. Resume collection from fresh history using the
verified fixed product, without keeping a bulk archive.

R44 final reconciliation: exact main ff5ea277 passes focused41309591857 and
CodeQL41309591572. Normal Windows1.105.0+44 through41309873805 passes backend,
production build, isolated installer lifecycle, complete-product migration refusal
and protected signing/publication. Independent public retrieval verifies all eight
assets, all444 payloads, three pinned Ed25519 manifests/key, exact source/core/base/
sequence/architecture/schema4, runtime/notices, unchanged native-tested UI and the
packaged fixed-cutoff/DNS-only behavior. Installer SHA-256:
b7769e54de42cd127d5f7fab6f88959ec51968b3f6da1d2a007f59f08eb322e8.
Executables/installer remain truthfully not Authenticode-signed.

The user's approved protected broker request40b9e91d installs+44 successfully.
Installed signatures/all444 payloads, active core/daemon+44, registration and+43
rollback verify. Node/addresses/preferences, settings and both credential hashes
match the saved baseline. Exact reviewed discard transactions remove the shadow,
damaged physical observations, stale continuations and recovery output; no archive
is kept. Fresh actual history passes physically read-only quick_check and foreign
keys. Normal collection resumes; the live current-endpoint Recent DNS request
returns91 observations with First seen/Total in0.0274s and maintenance idle. The
installed owner window is opened and reaches native input-idle; no new production
pixel inspection is claimed. No provider policy is written.

The initial native build fixture staging and dated loopback test were corrected
and their affected full workflows verified. The initial installer submission's
missing persistent CWD failed before queueing and was corrected before the one
approved request. An administrator-only WMI event observer was unavailable; ordinary
owner-window events verify native availability without elevation or access changes.
Closure review finds no acceptance-relevant consolidation. No R44 blocker or
tracked deferral remains; B12 full rollout/rollback acceptance stays open and
unclaimed. Compact receipts and recipes: D:/Projects/TailD-support/maintenance/
20261101/recent44. Final reviewed scratch transaction7dc90afa is APPLIED with
no errors/exclusions and both exact E:/Temp/taild-dns44-20261101 and D:/Temp/
taild-dns44-20261101 roots absent. The earlier native-output ticket and both
user-authorized history-discard tickets are APPLIED. No bulk archive remains.
The continuing installed user tray/background have an empty working-directory
binding under D:/Projects/TailD-support/runtime/installer/is-Q6FHGS8J9R.tmp/{app};
preserve that directory until their normal exit, then remove it through exact
cleanup. It contains no retained files. The native window uses installed files
and explicit D:/Projects/TailD-support/runtime/desktop scratch, outside task Temp.

## Current execution — November1 scheduled upstream maintenance

The scheduled instruction authorizes checked source promotion and normal signed
releases only. The authoritative inherited local-DNS and TailD specifications,
packaging contract and heartbeat define acceptance. No device action, provider
write or real B12 acceptance is authorized by this cycle. R42 device delivery
remains separately parked at the protected fullscreen-consent boundary.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Reviewed core promotion and Windows delivery | COMPLETE | PR44 exact7f46cf12 passes trusted default-main41184714247. Reviewed fork contracts survive identical-tree mergec72cd933. Normal core Windows1.105.0+46 passes41281169268; independent public verification checks four assets, pinned Ed25519 key/signature, exact source/base/sequence/architecture, all five PE payloads, embedded version/key and source notices. No acceptance-relevant consolidation is required. | None. |
| Exact-core TailDNS Android promotion and delivery | COMPLETE | PR34 e9e58c21 passes trusted41281555448 and ordinary Android/tidy/license checks. Identical-tree merge39688ce0 delivers normal v1.103.312+44 through41282790920. Independent retrieval verifies all seven assets, APK package/version/code298919360/pinned signer/branding/four native ABIs, exact embedded core and Windows companion/source notices. Original post-merge Android/tidy/license checks pass. The UTF-8 diagnostic log-save failure occurred before mutation and was corrected explicitly; no acceptance-relevant consolidation is required. | None. |
| TailD inheritance, Windows delivery and reconciliation | COMPLETE | Exact module/sums and all three guards pass real-source overlay/package/channel/signer checks. Both immutable signers select reviewed79d5e1c; the signer closure changes only core identity constants. GitHub inheritance41283634100 passes inherited Android/DNS/Windows gates and promotes67ba6a74 with verified TailDNS39688ce0 ancestry. Exact focused41284670370 and analysis41284670499 pass. Normal Windows1.105.0+43 through41284878958 passes fresh installer lifecycle, complete-product migration refusal and protected signing/publication. Independent public retrieval verifies all444 payloads, three pinned signatures/key, exact source/core/base/sequence/architecture/schema4, runtimes/notices and the unchanged patched+42 native UI. A stale sequence assertion in the verifier was corrected; existing downloads then pass complete verification without another release. Final family reconciliation passes; SleepManager17 ahead/0 behind and TailD Android.40 remain unchanged. Reviewed cleanup is applied and both exact task roots are absent. | None within scheduled maintenance. Device delivery and B12 remain separately parked/open and unclaimed. |

No tracked deferrals. Disposable scripts use E:/Temp/taildns-maintenance-20261101;
native/module/download scratch uses D:/Temp/taildns-maintenance-20261101 for
sustained small-file/native I/O. Retain compact current receipts and reproducible
verification recipes under D:/Projects/TailD-support/maintenance/20261101/upstream.
No historical archive or production-history copy is created.

Final reconciliation satisfies every scheduled promotion/release criterion with
no tracked deferral, unresolved maintenance blocker or ACTIVE maintenance stage.
No acceptance-relevant consolidation is needed. All20 captured R42 dependency
alerts now read fixed without dismissal; GitHub reports zero open alerts. No
device installation/control, provider write or live-history repair occurred.

## Current execution — November1 dependency security maintenance (R42)

Already authorized: "Patch, release and deploy". No further publication or
deployment authorization is required; protected broker consent remains intact.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Complete dependency remediation and native compatibility | COMPLETE | Matching Angular20.3.34 peers, CLI/build20.3.41, patched MCP/Vite, exact Glob/minimatch/undici/qs/fast-uri overrides and setuptools84.1.0 resolve coherently. Real locked npm install/audit reports zero vulnerabilities; full dependency/peer listing, type checks, frontend contracts (including actual cacache and package-json Glob consumers), production Angular and native builds pass. Clean Python environment installs exact requirements and passes pip check. Actual native workflow at https://taild.local/index.html verifies100126 default-week DNS facts, policy state/selection/readback, scroll, refresh and existing theme at both sizes; screenshots inspected. Independent direct final diff/caller/override review finds no surviving affected pin or acceptance-relevant consolidation. | None. Old-lock peer-resolution and host-global pip conflicts were diagnosed and resolved without bypass flags or host-package changes. |
| Signed Windows security release | COMPLETE | Exact main d2b7780 passes focused41264884002 and analysis41264883423. Normal Windows1.105.0+42 through41265356423 passes fresh isolated installer lifecycle, complete-product migration refusal and protected signing/publication. Independent public retrieval verifies eight assets, all444 payloads, pinned release/package/core signatures, exact provenance, runtimes/notices and native-tested UI. GitHub's November1 readback now marks the captured alerts fixed without dismissal, matching the patched SBOM. | None. Local delivery is reconciled through verified+44 below. |
| Local deployment and reconciliation | COMPLETE | The earlier+42 request was declined before launch by fullscreen quiet mode. The later user-approved protected request40b9e91d installs independently verified+44, including all patched+42 dependencies and identical tested frontend assets. Installed signatures/all444 payloads, active core/daemon, node/preferences/settings/credentials, rollback, collection and native window pass actual checks. Original history is explicitly discarded under the user's later R44 instruction; fresh history passes integrity/foreign keys and live DNS reads. Obsolete+42 pending installer/scripts are removed through the original reviewed cleanup transactionc28f44f2. | None within R42. Separate B12 full rollout acceptance remains open. |

No tracked deferrals. Scripts use E:/Temp/taild-security42-20261101. Dependency,
native/database/build/download scratch used D:/Temp/taild-security42-20261101
for sustained/small-file I/O. Both exact task roots are now absent after the
superseding+44 delivery. Keep compact current release/deployment receipts under
D:/Projects/TailD-support/maintenance/20261101 and the current native UI baseline.
R44 records the separate user-authorized damaged-history discard and healthy
fresh collection. B12 remains independently open; no bulk archive is created.

## Current execution — November1 Windows dashboard and policy repair (R41)

Already authorized by the bug report and standing final-release instructions.
No production provider writes or device installation are required. B12 stays
separately BLOCKED/open; no historical archive will be recreated.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Seven-day dashboard read repair | COMPLETE | Real SQLite reproduction fails at100002 decisions before the fix. Streaming DNS aggregates plus one-pass counters preserve exact summaries/series, account/endpoint scopes, bound correlations, retention floors and revisions without changing fact-page safety. Focused analytics/unified contracts pass. Closure review finds no acceptance-relevant consolidation. | None for source aggregate repair; integrated native verification belongs to Stage2. |
| Complete Windows policy and refresh refinement | COMPLETE | Production Angular type checks, frontend contracts and build pass. Actual native WebView at https://taild.local/index.html reads100126 DNS decisions in the default week. At1658x1320 and1280x900, status dots, single opposite-state buttons, staged multi-level selection with no write until Apply, guarded fixture readback, unsupported-state disabling, normal-flow scroll anchoring and vector refresh controls pass. Existing dark palette is preserved under both system schemes; screenshots inspected. Closure review finds no acceptance-relevant consolidation. | None. No production policy or installed client was changed. |
| Final signed Windows delivery | COMPLETE | Exact source18e61f5 passes focused41249797322 and analysis41249797337. Normal Windows1.105.0+41 passes41249975620, including fresh isolated installer lifecycle and complete-product migration refusal. Independent download verifies eight assets, all444 payload members, three pinned signatures/key, exact source/core/base/sequence/architecture/schema, runtime notices, native-tested UI and packaged DNS streaming. Original cleanup ticket and spent-output tickets are applied without errors; both task roots are absent. Final reconciliation finds no unresolved R41 release criterion or acceptance-relevant consolidation. | None within the specified source/release scope. No installation or live-history recovery is claimed. |

No tracked deferrals. Disposable scripts use E:/Temp/taild-desktop-r41-20261101;
native/build/database scratch uses D:/Temp/taild-desktop-r41-20261101 for sustained
and small-file I/O. Keep only compact current release receipts and required
acceptance assets under D:/Projects/TailD-support; no bulk historical archive.

Separate live-state finding: read-only SQLite3.54.0 quick_check reports malformed
freelist/DNS tree pages in the existing4.5GB history. The reported week contains
1563580 traffic and170704 DNS records when the indexes read successfully. This
internal data-integrity issue blocks claiming the installed dashboard healthy;
its cause is not established by the October25 official MSI overwrite. Final
disposition: this is separate pre-existing live-data damage; releasing the R41
source repairs does not establish installed-dashboard recovery. Any recovery must
preserve the damaged database and establish recoverability/loss before a live
replacement. That recovery remains open outside the R41 source/release acceptance.
No repair, reset, data deletion,
database copy or production policy write has occurred. Do not hide this condition
with retries or substitute fixture acceptance for live integrity.

## Current execution — October 31 scheduled maintenance

The maintenance heartbeat authorizes exact checked promotion and normal signed
release publication. Device actions, provider writes and real B12 acceptance are
outside this scope; the existing B12 boundary stays BLOCKED/open.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Reviewed core promotion and Windows delivery | COMPLETE | PR43 c444d665 passes exact trusted default-main41028123795; reviewed DNS/context/routing/transport changes preserve fork contracts and Unix SSH excludes both delivered platforms. Identical-tree merge2558f1c7 delivers normal Windows+45 through41177243132. Four public assets, pinned Ed25519/key, exact source/base/sequence/architecture, all five payloads and notices verify independently. | None. |
| Exact-core TailDNS Android promotion and delivery | COMPLETE | GitHub detector41177606213 refreshed PR33 to reviewed953de203 with exact core2558f1c7. Trusted default-main41177713705 checks that exact candidate; automatic Android/tidy/license pass. Identical-tree mergeb163917f delivers normal v1.103.312+43 through41178816361. Seven public assets, APK package/version/code298904990/pinned signer/fourABI/embedded core/Windows companion and source notices verify independently; spent download scratch is removed. | None. |
| TailD inheritance, Windows delivery and reconciliation | COMPLETE | Exact module/sums and three guards pass the real-source overlay/package/channel/signer checks. Both immutable signers select4521590 with identical reviewed closure. GitHub inheritance41179564237 verifies Android/DNS/Windows and promotes89d78912 with verified TailDNS b163917f ancestry; focused41180563537 and analysis41180563344 pass. Normal Windows+40 through41180702186 passes fresh isolated install/upgrade/rollback/uninstall, complete-product migration refusal and protected signing/publication. Independent public retrieval verifies all444 payload members, three pinned signatures/key, exact source/core/base/sequence/architecture/schema4, runtimes/notices, unchanged UI and R39/R40 behavior. Final family reconciliation passes; SleepManager remains17 ahead/0 behind and TailD Android.40 unchanged. Reviewed cleanup is applied; both task scratch roots are absent. | None. |

No tracked deferrals. Stage1 reconciliation preserves DNS ownership/recovery,
tray/update/installer/branding/version contracts; no consolidation is required.
Stage2 reconciliation preserves package/signer, branding, automatic theme, local
DNS and lifecycle contracts. Final reconciliation covers all maintenance criteria;
no required blocker, tracked deferral or ACTIVE maintenance stage remains. No
acceptance-relevant consolidation is needed. B12 stays separately BLOCKED/open;
CI does not establish real-device rollout or rollback acceptance. No device action
or provider write occurred. Disposable scripts
use E:/Temp/taildns-maintenance-20261031; native/module/package work uses
D:/Temp/taildns-maintenance-20261031 for small-file/native I/O. Reviewed cleanup
runs after last use. Compact signed metadata, checked diffs and reproducible
verification receipts are retained at D:/Tools/taildns-upstream-verification-20261031
for release audit/recovery.

## Current execution — October 29 scheduled maintenance

The heartbeat authorizes source repair/promotion and verified normal releases,
with no device control/install or provider writes. B12 remains separately BLOCKED.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core conflict repair, exact review and Windows release | COMPLETE | PR42 c5c532c3 preserves local DoH/outage semantics and upstream Response metadata; trusted no-secret40830195855 passes. Reviewed canonical f7c1b8e5 and fork contracts; identical-tree merge4ebbbabd. Detector40830696456 succeeds. Normal Windows+44 release40830696024 passes; independent four-asset/pinned Ed25519/source/base/sequence/architecture/five-payload/notices verification passes. | None. |
| Exact-core TailDNS Android promotion/release | COMPLETE | PR32 e7ddfba preserves canonical eada0d88 and exact verified core4ebbbabd; callback/mask/readback and delayed-callback regressions, actual ktfmt, trusted40833050245 plus automatic40833049995/Android40833057180/tidy/license pass. Identical-tree merge0f8ffa65 delivers normal v1.103.312+42 through40835224203. All seven public assets, APK identity/version/code298876440/pinned signer/fourABI/embedded core/Windows companion verify independently. Disposable repair clone removed after last use. | None. |
| TailD inheritance/release and family reconciliation | COMPLETE | Matching core/module/sums and all three guards pass real-source overlay/package/channel/signer contracts. Both immutable signers select beac096c with matching closure. GitHub inheritance40836610956 promotes exact65f9e22b with verified TailDNS parent; exact-main40838839355 and code analysis40838839067 pass. Normal Windows+39 release40838953435 passes fresh isolated install/upgrade/rollback/uninstall, complete-product failed-migration recovery and protected signing/publication. Independent public retrieval verifies installer, all444 members, three pinned signatures/key, exact source/core/base/sequence/architecture/schema4, runtimes/notices, exact UI and preserved R39/R40. All families reconcile; SleepManager remains17 ahead/0 behind and TailD Android.40 unchanged. Reviewed scratch cleanup is applied; both task roots are absent. | None. |

The DNS merge conflict is resolved; primary/recovery metadata and retained fork
health regressions pass. Stage1 acceptance reconciles with the authoritative DNS,
tray, installer/update/rollback and branding contracts; no consolidation required.
Stage2 reconciles with local DNS, branding, signing, package and lifecycle contracts.
Final reconciliation covers every maintenance requirement; no required blocker,
tracked deferral or ACTIVE maintenance stage remains. No acceptance-relevant
consolidation is needed. Separate B12 stays BLOCKED/open; CI does not establish
device rollout/rollback acceptance. No device actions or provider changes occurred.
E:/Temp/taildns-maintenance-20261029 holds disposable scripts; D:/Temp/
taildns-maintenance-20261029 holds the isolated validation clone and native/package
I/O scratch, removed through reviewed tickets after last use. Compact receipts:
D:/Tools/taildns-upstream-verification-20261029.

## Current execution — October 28 TailDrop notification reveal (R40)

Already authorized by the user's request and standing final-release instructions.
Windows scope follows the current desktop conversation; Android is unchanged.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Complete notification-to-file workflow | COMPLETE | Exact pinned Windows source passes receiver/localAPI, collision/ack-error targeting, native Win32 click dispatch, tray forwarding/shutdown/Explorer restart and dismissal/queue regressions. Actual Explorer selects the synthetic Unicode/comma/collision-style filename; independent Shell selected-item readback matches. Overlay/source guards pass without mutating inherited source. | None. |
| Normal Windows release and reconciliation | COMPLETE | Exact d4e5c53 passes focused40680697125 and code analysis40680696443. Normal windows-v1.105.0+38 passes40680848387, including production Go tests/build, isolated install/upgrade/rollback/uninstall and actual complete-product failed-migration recovery. Independent public retrieval verifies all444 members, three pinned Ed25519 manifests/key, exact source/core/base/sequence/architecture/schema, runtime/notices and the new native activation/Explorer symbols plus reproducible overlay hashes. Exact scratch cleanup is applied and both task roots are absent. | None. |

No R40 blockers, tracked deferrals or ACTIVE stage remain. Final reconciliation
covers the complete R40 contract; no acceptance-relevant consolidation is needed.
No installation or physical-notification click is claimed. B12 remains separately
BLOCKED and unclaimed. Compact private verification/recovery evidence:
D:/Tools/taild-taildrop40-verification. Disposable
scripts use E:/Temp/taild-taildrop40; Go source/build/package scratch uses
D:/Temp/taild-taildrop40 for small-file/native I/O, with reviewed cleanup at last use.

## Current execution — October 28 scheduled upstream promotion

The maintenance heartbeat and existing TailD/local-DNS specifications authorize
dependency-ordered promotion and normal signed publication. No device control,
installation or provider writes are authorized. B12 remains separately BLOCKED.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Reviewed core promotion and Windows release | COMPLETE | Exact PR41 e560eb9f passes trusted no-secret 40470028983. Reviewed DERP errors, Serve socket protection, disco-key matching and platform-excluded Unix SSH changes preserve fork contracts. Identical-tree merge 0249e1aa delivers normal windows-v1.105.0+43 through 40644603740; independent pinned Ed25519/key/checksum/source/version/architecture/five-payload/notices checks pass. | None. |
| Exact-core TailDNS Android promotion and release | COMPLETE | Detector40645281117 fails on canonical dependency conflict. Isolated reproduction resolves only go.mod/go.sum, retaining canonical f1bb6045 ancestry and exact verified fork core. PR31 e2df2584 passes trusted40645971306 and automaticPR/Android/tidy/license checks. Identical-tree merge4a6f03e4 delivers normal v1.103.312+41 through40647875739; all seven public assets, package/name/code298861850/pinned signer/fourABI/core/Windows companion verify. Original detector attempt2 succeeds; clone and APK scratch are removed immediately after last use. | None. |
| TailD inheritance, Windows release and final reconciliation | COMPLETE | Exact dependencies and three core guards pass real-source overlay/package/channel/signer checks. Both immutable signer checkouts select168154e1 with matching closure. GitHub inheritance40649085785 promotes exact8e013530 with verified TailDNS parent; exact-main40650753721 passes. Normal windows-v1.105.0+37 passes40650876817 including fresh isolated installer/upgrade/rollback/uninstall and actual failed-migration recovery. Independent public retrieval verifies installer, every payload, three signatures/key, source/core/base/sequence/architecture/schema, runtimes/notices, exact native UI and frozen R39 behavior. All families, previous releases and unchanged Android.40/SleepManager assets reconcile. Reviewed D/E scratch cleanup is applied; compact signed metadata survives. | None. |

No maintenance blockers, tracked deferrals or ACTIVE stage remain. Scope-closure
assessment finds no acceptance-relevant consolidation requirement: existing core
guards, signing ownership and product lifecycle remain coherent. Existing
analytics/UI/R39, signing identity, channel and parked B12 contracts are unchanged.
SleepManager remains17 ahead/0 behind upstream with verified v0.7.3.1 assets;
TailD Android.40 remains unchanged. No device control/install or provider writes.
Private compact verification/recovery evidence:
D:/Tools/taildns-upstream-verification-20261028.

## October 27 scheduled upstream promotion — complete

The maintenance heartbeat and inherited local-DNS/TailD specifications authorize
source promotion, normal signed releases and independent public verification.
No device installation/control or provider writes are authorized. B12 remains
separately BLOCKED/open; completed R39 and recovery contracts remain preserved.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Reviewed core promotion and Windows release | COMPLETE | PR 40 exact head 11ea46e7 passes trusted no-secret 40288217094. Reviewed SSH authentication/Unix process isolation and dependency changes preserve the fork contracts; Unix paths exclude Windows/Android. Identical-tree merge 09f44d46 independently delivers normal windows-v1.105.0+42 through 40461920682; pinned Ed25519/key, checksums, source/base/sequence/architecture, five payloads and notices verify. | None. |
| Exact-core TailDNS Android promotion and release | COMPLETE | Reviewed dependency-only PR 30 fcbb1811 passes trusted Android/core/Windows 40462779906. Identical-tree merge a6014591 independently delivers normal v1.103.312+40 through 40464599257. All seven assets, APK package/name/code 298847410/pinned signer, four native ABIs/exact core, Windows companion payloads and notices verify. | None. |
| TailD inheritance, Windows release and final reconciliation | COMPLETE | Reviewed dependencies and three core guards advance together; real-source overlay/package/channel/signer checks pass. Both isolated signing jobs select immutable 8b02b92f with matching four-file closures. GitHub inheritance 40465790627 checks inherited Android/core/Windows and promotes exact ca48d187 with verified TailDNS parent; exact-main checks 40467614956 pass. Normal windows-v1.105.0+36 passes 40467704373 including fresh isolated installer/upgrade/rollback/uninstall and complete-product failed-migration recovery. Public retrieval independently verifies installer, every payload, three signatures/key, source/core/base/sequence/architecture/schema, bundled runtimes/notices, native UI and R39 frozen entrypoints. All families and unchanged releases reconcile; no updater candidate remains. Exact reviewed scratch cleanup is applied; compact signed metadata remains durable. | None. |

No maintenance blockers, tracked deferrals or ACTIVE stage remain. B12 remains
separately BLOCKED/open. SleepManager remains 17 ahead/0 behind upstream with
unchanged verified v0.7.3.1 assets; TailD Android .40 remains unchanged. No device
control, installation or provider write occurred. Dirty sibling work and earlier
verified releases are preserved. Private evidence and compact signed metadata:
D:/Tools/taildns-upstream-verification-20261027.

## October 25 official MSI overwrite recovery

The user-authorized [recovery contract](RECOVERY-20261025.md) is COMPLETE.
UniGetUI permanently excludes official Tailscale; the exact signed +35 backend
and recorded preserved GUI are restored, one TailD tray startup remains, and
independent live DNS/node/Tailnet Lock/background checks pass. Protected replay
and rollback records remain unchanged. Exact scratch cleanup passes. No blocker,
deferral or ACTIVE recovery stage remains; this unchanged payload needs no release.

## October 25 scheduled upstream promotion — complete

The maintenance heartbeat and inherited local-DNS/TailD specifications authorize
source promotion, normal signed publication and independent verification. No
device deployment or provider writes are authorized. B12 remains separately
BLOCKED/open; R39 below is complete and is preserved.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core promotion and Windows release | COMPLETE | PR 38 exact trusted head 65297f7 passes 40073719236. Reviewed GUI visibility metadata preserves peer/status data; notification-invalidated Windows interface caching and WebDAV cleanup race fix preserve fork contracts. Merge 56fd7df9 has identical checked tree. Normal windows-v1.105.0+40 passes 40169512000 and independent pinned Ed25519/key/checksum/source/version/amd64/five-payload verification. | None. |
| TailDNS Android promotion and release | COMPLETE | PR 28 changes only exact matching core require/replace/checksums. Trusted 40169946160 checks exact 3ad2188; identical-tree merge aecb0f8e. Normal v1.103.312+38 passes 40170819855; independent package/name/code 298818540/signer/checksums/four-ABI/core and Windows companion/source verification succeeds. | None. |
| TailD inheritance and Windows release | COMPLETE | Reviewed 56fd7df9 overlay/pin and immutable signer closure pass. Inheritance 40171456683 promotes exact 171210eb. First release passes fresh isolated installer/recovery acceptance; the corrected immutable signer checkout then passes resumed 40173576281 using supported exact-unchanged-tree evidence. Normal windows-v1.105.0+34 from 2b895a8 independently verifies all 444 members, three signatures, exact source/core/runtime/native assets and R39 preservation. | None. |
| Additional daily candidate and final reconciliation | COMPLETE | PR 39 exact 6e59d164 passes trusted 40173450677; reviewed Serve request-capability isolation and Unix SSH hardening preserve fork contracts. Identical-tree core merge 35f748d7 independently delivers windows-v1.105.0+41; exact Android merge 6c8f5860 independently delivers v1.103.312+39. Aligned immutable signer closure and GitHub inheritance 40177179178 promote exact 019f613a. Normal Windows +35 passes 40178064355 including fresh isolated installer/recovery and independently verifies every payload/signature/source/core/runtime/UI/R39 contract. All six normal releases, exact ancestry, disabled inherited workflows and unchanged SleepManager v0.7.3.1/TailD Android .40 assets reconcile; no updater candidate remains. Dirty siblings and B12 are preserved. Compact signed metadata remains outside the fully removed reviewed scratch root. | None. |

No maintenance blockers, tracked deferrals or ACTIVE stage remain. B12 remains
separately BLOCKED/open. Private evidence:
D:/Tools/taildns-upstream-verification-20261025.

First +34 run 40172692531 passes production/backend and fresh isolated
install/upgrade/rollback/uninstall/failed-migration acceptance, then fails closed
at signing: both independently immutable signer checkouts still select 08532426,
whose core manifest expects the prior module. The actual four-file signer closure
diff contains only the already-reviewed core identity update. Both checkouts now
pin the verified immutable ff909a13 closure, preserving the key, isolated job and
source/core rejection rules. A real-ref regression reproduces the two stale
manifest mismatches before the correction and must pass afterwards. The same
unpublished +34 resumed successfully using the supported exact-unchanged-product-tree
installer-evidence mechanism; no tag/release exists from the rejected attempt.

The additional daily candidate independently delivers core
windows-v1.105.0+41 from 35f748d736af (40174722578) and Android
v1.103.312+39 from 6c8f5860 (40176258897), code 298819400 with the
unchanged pinned APK signer and all four native ABIs verified. TailD matching
require/replace/module hashes, overlay/build guards and immutable signer closure
advance together in 572f1043/b7a4c2c0. Focused exact-core regressions pass;
actual-ref comparison reproduces only two stale core-manifest identities before
alignment and verifies all eight selected files afterwards. Inheritance
40177179178 checks and promotes exact 019f613a with parents b7a4c2c0 and the
verified TailDNS 6c8f5860. Its tree matches the reviewed aligned source.
Normal windows-v1.105.0+35 passes 40178064355 with fresh isolated installer
acceptance and actual failed-migration recovery; no +34 installer evidence is reused.
Independent public retrieval verifies all 444 members, three pinned signatures,
exact source/core/base/sequence/architecture/schema, runtimes/notices and native UI;
the frozen R39 correction is present in both entrypoints and the tray hook.
Authenticode remains unsigned. No device or provider action occurs.

Final reconciliation preserves all six releases from both dependency-ordered
cycles. SleepManager remains 17 ahead/0 behind upstream 851a1bdd and its latest
normal v0.7.3.1 assets match prior independent verification. TailD Android .40
remains unchanged. Reviewed cleanup removes all 13,307 exact generated members
(1,268,677,214 bytes); the scratch root is absent. The initial partial apply is
traced to Go's DOS-read-only directory attributes, normalized only on matching
reviewed directory identities, then completed through the same helper ticket.
Compact signed metadata and failure/recovery evidence remain under the private
evidence folder. This final documentation update requires no further release.

## Current execution — October 25 Windows startup and background maintenance

R39 in PRODUCT-SPECIFICATION.md is authoritative; implementation, normal final
release and corrective local delivery are already authorized by the current fix
request and standing instructions. B12 remains separately BLOCKED/open.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Integrated Windows startup and retention correction | COMPLETE | Native served Connection, Preferences and Analytics remain usable while maintenance is held, then original maintenance completes. Committed cutoff/revision and all fact/catalogue/diagnosis/export boundaries exclude expired data; bounded batches converge and reject replay. Real Windows startup mutex serializes desktop/background paths and releases on failure. Opt-out and retained opt-in launcher contracts pass. Full backend, affected final regressions and actual pinned-core native tray checks pass. | None. |
| Final signed release and corrective delivery | COMPLETE | Exact source d443e246 passes focused checks 40149387866 and normal release 40149393740, including fresh isolated installer/recovery gates and isolated signing/publication. Normal windows-v1.105.0+33 independently verifies pinned release/package/core signatures, source/core provenance, all 444 members, packaged startup correction, runtime/native assets and truthful unsigned Authenticode status. Approved in-place installation exits zero; actual tray resumes collector with no native window, then installed window becomes usable in 2.867 seconds while maintenance progresses. Traffic/DNS source reads and live DNS resume, original collection config hash matches, full installed package/node/Tailnet Lock/DNS/auto-update/service continuity and real public/MagicDNS verify. Exact expendable scratch cleanup passes; compact private evidence is retained and complete R39 reconciliation finds no missing acceptance. | None. |

No R39 blockers, tracked deferrals or ACTIVE stage remain. B12 remains separately
BLOCKED/open. Existing signing/channel, local-DNS and privacy contracts apply
unchanged. Production history was not a destructive test fixture.

Stage closure review finds no required consolidation: one existing collector
writer still owns all mutations; logical retention and physical batches have
explicit separate responsibilities, and both actual launch paths share one
readiness gate. No worker, timeout cancellation or parallel history writer was
introduced. Initial native fixture failed only because its daemon had no TailDrop
capability; readiness now checks its actual device inventory/connection switch.
The original failure and final acceptance remain in private task evidence.
Both task scratch roots are absent after reviewed-ticket cleanup. Two empty Inno
directories are deliberately preserved because the live production tray/background
processes retain that working directory; their cleanup ticket is revoked rather
than interrupt those consumers. They contain no expendable files. Durable evidence:
D:/Tools/taild-retention39-evidence-20261025. This final evidence-only update does
not change the verified +33 payload or require another product release.

## Current execution - October 24 Samsung tablet migration

The user explicitly authorizes replacing TailDNS and its ObtainX entry on the
Samsung SM-X910. Installed TailDNS 1.103.312+37 has code 298803600, newer than
TailD .39, so publish the next normally signed TailD Android .40 from the current
verified inheritance rather than downgrade or uninstall. Existing Android and
local-DNS specifications govern identity, history, theme and delivery acceptance.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Android release and tablet migration | COMPLETE | Normal .40 from exact 0f1a78a, candidate 40124150348 and publication 40126745423; all nine public assets/643 members independently verified. Native origin upgrade/recovery and supported accessibility finalization pass; live automatic themes pass. Tablet installed APK matches public bytes, existing signer/node/addresses/DNS/settings remain, public/MagicDNS connectivity passes. ObtainX source/Android filters are saved and real installed/latest .40 shows Up to date without an override. Reviewed cleanup removes both stopped AVDs, APK copies and exact generated metadata; task root absent. | None. |

No tracked deferrals. Desktop B12 remains separately BLOCKED. No provider writes,
uninstall, reset, production firewall changes or unrelated device changes belong
to this migration. Compact private evidence: D:/Tools/taild-tablet-evidence-20261024.

Final reconciliation: all tablet migration and Android release criteria above
are satisfied. External harness corrections preserve the same actual migration,
recovery and accessibility assertions; PACKAGING.md records failed observations
and their supported continuation separately from the unchanged production APK.
No further refactoring or infrastructure is needed. Cleanup transactions
3ee56c39563bc1a8f4017218bd721696 and 663b9f3fd518e259e8ba05dba834e1fa
are applied: 9,787,452,234 logical regular-file bytes removed. This is not an
allocated-space measurement. Both exact scratch and generated metadata paths
are absent; retained evidence and installed tablet/ObtainX data remain.

## Current execution - October 24 upstream maintenance

The scheduled heartbeat authorizes this dependency-ordered cycle under R02-R04,
R17-R18 and the inherited local-DNS specification. No devices/provider writes.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core promotion and Windows release | COMPLETE | Trusted exact candidate 3d086578, unchanged-tree merge 0405247 and signed windows-v1.105.0+39 independently verified: pinned key, checksums, source/version/architecture and all five payloads. Core change adds one scale-name dictionary entry. | None. |
| TailDNS Android promotion and release | COMPLETE | Trusted exact candidate 5b04f876, unchanged-tree merge d2759c12; normal v1.103.312+37 independently verified: existing package/signer, code 298803600, branding, four libraries/exact core and all seven assets/companion payloads. Upstream LocalAPI resolves the backend per request and delivers provider failures through the callback, with new regression tests. | None. |
| TailD inheritance and Windows release | COMPLETE | Reviewed core diff leaves overlay inputs and DNS/tray/installer/update contracts unchanged. Pin/build/manifest and immutable signer identities aligned; focused real-core/signing regressions pass. App.kt conflict repaired without losing scoped TailDrop history. Inheritance 40069426036 passed full inherited Android/core/Windows checks and promoted exact 9096895 containing TailDNS d2759c12. Release 40070702921 passed backend, clean Windows production build, fresh isolated install/upgrade/rollback/uninstall and failed-migration recovery gates, isolated signing and publication. Normal windows-v1.105.0+32 independently verified: all 444 members, pinned Ed25519 release/package/core signatures, exact source/core/version/schema/runtime/notices and unchanged native-tested UI. | None. |
| Final reconciliation and cleanup | COMPLETE | Exact source ancestry, releases and isolated workflows verified. SleepManager remains 17 ahead/0 behind with v0.7.3.1 assets unchanged; TailD Android .39 assets unchanged. Current scratch transaction applied to all 8,246 reviewed members, exact root absent. Dirty sibling work preserved. | None for this cycle. Previously recorded unrelated dependency-bot advisory remains separate. |

B12 remains separately BLOCKED; no real rollback acceptance is claimed. No
tracked deferrals. Evidence: D:/Tools/taildns-upstream-verification-20261024.
The known pin-review guard is preserved and aligned before inheritance. First
inheritance 40069171351 instead exposed an App.kt content conflict: upstream
removes Request.setApp beside TailD's scoped TailDrop initialization lambda.
The repair carries the exact reviewed upstream Client and regressions into the
fork and removes that obsolete import/call. A merge-tree reproduction showed the
adjacent scope lambda still conflicts, so its identical lazy expression becomes
ShareFileHelper's existing default scopeProvider. The only production caller now
matches upstream; activity scope, traffic attachment and history callbacks retain
their behavior. No setter, retry or compatibility branch is added. GitHub still
owns the ancestry merge, full inherited Android/core/Windows checks and ordinary
promotion.

Signer closure 0853242 differs from the prior reviewed signer only in the three
core identity constants; key pins and canonical source/inventory checks remain.
No further consolidation or refactoring is required for this bounded repair.
Executables and installer remain without Authenticode signatures. No device
deployment, provider mutation or physical B12 acceptance occurred in this cycle.

Cleanup bdf63fd38f3f766630929fa2d5d3f1a5 removed 638,377,828 logical file bytes.
The helper initially retained empty DOS-read-only Go directories. Fresh inspection
confirmed no regular files, matching reviewed identities and the installed
helper's file-only attribute normalization. Only the directory DOS attribute was
cleared, then the original ticket completed; no ACL change or consumer stop.

## Current execution - October 23 upstream maintenance

The scheduled heartbeat authorizes this dependency-ordered cycle under R02-R04,
R17-R18 and the inherited local-DNS specification. No device/provider changes.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core promotion and Windows release | COMPLETE | Trusted exact candidate d6e7c4c, unchanged-tree merge 2836228 and signed windows-v1.105.0+38 independently verified: pinned key, checksums, source/version/architecture and all five payloads. Diff only normalizes Go formatting. | None. |
| TailDNS Android promotion and release | COMPLETE | Trusted exact candidate 9ed9a467, unchanged-tree merge 398717c; normal v1.103.312+36 independently verified: existing package/signer, code 298789240, branding, four libraries/exact core and all seven assets/companion payloads. | None. |
| TailD inheritance and Windows release | COMPLETE | Initial inheritance 39910344952 correctly refused the new module before overlay review. Reviewed pin/build/overlay/signer identities aligned without changing keys or validation. Focused actual-core and signing regressions pass. Inheritance 39910627501 checked and promoted exact 4d6b0bf containing TailDNS 398717c. Release 39912774748 passed backend, Windows production, fresh install/upgrade/rollback/uninstall and failed-migration recovery gates, isolated signing/publication. Normal windows-v1.105.0+31 independently verified against pinned Ed25519 release/package/core keys and all 444 members, exact core/source/runtime/notices and unchanged native-tested UI. | None. |
| Final reconciliation and cleanup | COMPLETE | Exact remote ancestry/releases/required workflows verified. SleepManager remains 17 ahead/0 behind; normal v0.7.3.1 four asset digests and TailD Android .39 nine asset digests are unchanged. Cleanup applied to all 11,719 reviewed members; exact scratch root absent. | None for this maintenance cycle. Existing unrelated dependency-bot compatibility advisory remains separately recorded below. |

B12 remains separately BLOCKED; no real rollback acceptance is claimed. No
tracked deferrals. Durable evidence: D:/Tools/taildns-upstream-verification-20261023.

Signer closure 9adb977 differs from prior trusted signer tooling only in the
reviewed core identity constants; signing-key pins, canonical inventory and
source checks remain unchanged. No design-debt repair or refactoring is needed.
Executables remain without Authenticode signatures. No local device, provider
policy, production history, existing dirty Android/SleepManager work or separate
Android release channel was changed. The failed guard was repaired and the
ordinary GitHub promotion path completed without bypassing checks.

Cleanup 0c55a11311b99fd83ca3a6820c1b8554 removed 652,992,235 logical file bytes.
After file deletion, Go's empty DOS-read-only directories remained; their exact
reviewed identities and absence of regular files were verified, only that
attribute cleared, and the original helper ticket completed deletion. No ACLs
were changed and no active consumer was interrupted.

## Current execution — October 22 Windows app DNS and UI

Already authorized by the user's explicit switch to Windows implementation.
[R38](WINDOWS-APP-DNS.md) owns requirements, design metrics and the single-ACTIVE
stage reconciliation. Windows app-domain workflow, remaining module refinements
and final delivery are COMPLETE in independently verified windows-v1.105.0+30
from 4cf466c. B12 remains separately BLOCKED.
One final Windows release follows the entire verified R38 scope, not each stage.

## Current execution - October 22 upstream maintenance

Already authorized by the maintenance heartbeat. R02-R04/R17-R18 and the inherited
local-DNS specification govern this cycle. Desktop B12 remains BLOCKED and open;
no device installation, provider write or production-history testing is authorized.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core promotion and Windows release | COMPLETE | Exact-head trusted PR 35, unchanged-tree merge 3fe3e22 and normal windows-v1.105.0+37 independently verified against the pinned Ed25519 key, checksums, source/version/architecture and all five payloads. | None. |
| TailDNS Android promotion and release | COMPLETE | Trusted candidate 9cc6b203, unchanged-tree PR 25 merge 7fe05ea6, normal v1.103.312+35 independently verified: package/code/pinned signer, branding, four native libraries/exact core and all seven assets/companion payloads. | None. |
| TailD inheritance and Windows release | COMPLETE | Reviewed overlay/pin/signing identities aligned with unchanged key and fail-closed checks. Inheritance 39732945620 checked/promoted exact a519e833 with TailDNS 7fe05ea6 ancestry. Release 39735041474 passed backend, production Windows, fresh installer/upgrade/rollback/uninstall and failed-first-migration recovery, isolated signing/publication. Normal windows-v1.105.0+29 independently verified: all 444 payload members, three pinned manifests, exact source/core, runtime/notices and R36 UI assets. | None. |
| Final reconciliation and cleanup | COMPLETE | Exact remote ancestry/releases/required workflows verified. SleepManager remains 17 ahead/0 behind; v0.7.3.1 four asset digests and TailD Android .39 nine asset digests are unchanged. Reviewed cleanup applied to all 18,248 members; exact scratch root absent. | None for this promotion/release cycle. Separate dependency-bot compatibility issue below remains visible. |

The initial core guard failure (39732391419) is resolved by 21cde9b/873c064:
exact require/replace, sums, toolchain revision, overlay guard, build stamp and
canonical signer core inventory advance together. Actual downloaded-core overlay
preservation, package-manifest/release-channel and signer mismatch/tamper tests
pass. GitHub performs the ancestry merge and isolated fast-forward promotion.
The immutable signer closure 21cde9b1c8fae30c1aa119daad778be7364f5eb9 changes only
core identity constants in core_manifest.py relative to prior trusted tooling;
key pins and canonical checks remain. All inherited workflows remain disabled.
No further refactoring is required and no required tracked deferral remains.

TailD public source a519e8331eee4bf317aecc1e645bc77e64e22635/core
3fe3e22e43e60d2ddb8378be418b78e810c310e5 verifies as 1.105.0+29, Windows amd64,
history schema 4. Installer is 117,328,339 bytes, SHA-256
efe5d60c23132620998a95ec3b047a92068b695613e72976369748e11b69b0c7.
Ed25519 release/package/core verification is distinct from Authenticode: product
executables and installer remain not Authenticode-signed. CI's opaque account
fixtures do not establish real-device B12 acceptance. No device or policy changed.

Cleanup 7e0feef84c69f24d48575ae423aba92e applied: 18,248 reviewed members and
930,195,514 logical file bytes removed, no errors/exclusions, scratch root absent.
After regular files were removed, Go cache's empty read-only directories remained.
Their reviewed identities/absence of files were rechecked, only DOS read-only
attributes cleared, and the same native helper ticket finished deletion.
Compact evidence: D:/Tools/taildns-upstream-verification-20261022.

Separate diagnostic: GitHub's dynamic Dependabot run 39733037966 on 873c064
reported security_update_not_possible for Vite: @angular/build@20.3.39 requires
7.3.6 while the reported lowest patched version is 7.3.7. It is not a failing
required promotion/release gate (all pass on a519e833), and no unverified dependency
override was introduced. A compatible upstream framework/dependency update is
still needed for that bot advisory; do not describe all GitHub automation as green.
The unrelated dependency PR remains unmerged. This diagnostic is outside the
bounded core-promotion repair and does not change the verified release evidence.

## Current execution — October 21 Firewall traffic and diagnosis

Already authorized by the user's Firewall row/diagnosis request and Dashboard
error report. Android specification v1.6 U8–U11 is authoritative; .38 is baseline.
Desktop B12 remains BLOCKED and Windows F1/F3 remain outside this update.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Integrated Firewall traffic and provider-boundary correction | COMPLETE | U8–U10 integrated: 24-hour Firewall totals/clock-hour graphs, exact identity/sorting/context-byte reconciliation, separate diagnosis/Back/metadata/export path, normal package inventory without Shizuku, preserved blocking boundaries. CSV regression and live GET envelope pass. Native default/font-1.5/short-landscape phone/tablet/wide checks pass, including at least 50% results space and 48 dp diagnosis targets. | None for source/native implementation. Normally signed real traffic, live theme and upgrade acceptance belong to final delivery below. |
| Final Android update delivery | COMPLETE | U8–U11 reconciled: exact-source candidate 39685819513, fresh .38 upgrade/history/settings/file continuity, real block/restore/traffic, IN/OUT chart/table/theme/native layouts, app-only export, zero/current and historical identities, downgrade/reinstall recovery. Normal v1.103.312.39 via publication 39688312816; all nine public assets independently verified and identical to accepted bytes. Reviewed cleanup applied. | None. |

Evidence: D:/Tools/taild-firewall39-evidence-20261021. Native default-r2, large and
landscape-large pass the complete scope/selection/diagnosis flows; source contracts
and fractional CSV unit regression pass. Actual native JSON accounting proves
sorting ties, distinct installation generations, incoming/outgoing sums, hourly
reconciliation and exclusion of other-UID resolver bytes. The original UI test
waited for an unmounted lazy row; search/scroll correction resolves that failure.
A later capture attempt reused existing filenames; a fresh capture directory
resolves that diagnostic failure without a product workaround.

The live GET-only reproduction returned seven records 500 ms before a fractional
start. Explicit second bounds succeed, with exact local half-open filtering and
unchanged endpoint/client guards. Physical .38 recording and Tailscale DNS were
enabled; endpoint history was readable. No provider policy or phone setting was
changed. The physical phone disconnected during validation; final delivery uses
only the isolated owned emulator and does not claim a physical .39 deployment.

Refactoring assessment: reuse the existing private TrafficStore/query/export and
one original optional Shizuku controller. TrafficFactContent is shared with the
existing Dashboard. The normal package inventory serves backend-free viewing;
it cannot authorize a policy operation. No additional observer, scheduler, VPN,
provider wrapper or required consolidation was introduced. No tracked deferral.

Final acceptance found a real refresh lifecycle defect in the first unpublished
candidate (39666586306, source cbf550d). Its signatures and initial 187-second
upgrade/runtime suite passed, but an additional diagnosis-export check exposed a
cancelled read overwriting the successful snapshot's error state, and conditional
unkeyed status items remounting the search field. That candidate is withheld.
Propagating cancellation/checking current coroutine ownership and stable lazy item
keys correct the underlying causes. Fresh refresh-r1 native phone/tablet/wide
checks preserve focus through scope details and rapid refresh, require an exact
ready snapshot and reject the stale error. Rebuild the same unpublished .39
sequence from the corrected source; signing/public runtime/export/publication
and cleanup remain acceptance blockers of the single ACTIVE final delivery stage.

The second unpublished candidate (39671289877, source 9bb5585) verified its
signature and upgrade continuity but stopped at setup visibility: keyed lazy
scroll anchoring retained the search row while newly expanded setup was inserted
above the viewport. Put optional setup after the stable search item, preserving
focus and requiring its status and Connect control to be displayed without a
scroll. Rebuild the same unpublished sequence; neither rejected candidate is a
published release.
Fresh setup-visible-default, setup-visible-large and setup-visible-landscape
checks pass on phone/tablet/wide, including setup visibility without scrolling,
focus across toggles/refresh, half-viewport results, 48 dp diagnosis targets and
separate-page navigation. Gate 1690 verifies two workers, nonparallel execution,
3 GB Gradle with in-process Kotlin, successful assembly and owned daemon exit.

October 22 user correction (U11): the diagnosis view is too close to a raw
observation log. The third unpublished candidate (39675713775, 0919959) is held.
Its package/source/signatures, fresh .38 upgrade/history and system-theme matrix
pass. Real blocking/restoration and fixture traffic pass, but final audit/export
has not passed. External harness continuations exposed stale read handles,
retained setup/diagnosis state and ambiguous same-label historical selection;
these are test-driver corrections, never a runtime acceptance pass.
Implement the compact Vico chart and destination/DNS tables within this single
ACTIVE delivery stage, then rebuild the same unpublished sequence. No release
is authorized before U11 and every remaining acceptance gate pass.

U11 source/native acceptance passes: analysis-final-default and analysis-final-large
cover phone/tablet/wide; analysis-axis-landscape passes the short large-text matrix.
Visual review corrected a clipped compact hour axis; 88 dp short-window chart,
inline totals and HH ticks remain readable. Default table heading remains within
340 dp; metadata and lazy packet records are on demand. Actual native accounting
keeps IN/OUT sums distinct and excludes resolver context; destination/DNS sorting
and selection pass. The current source reuses the pinned Vico 1.15 dependency
and Material theme. No new observer or dependency upgrade, no tracked deferral.
Local gate verifies two workers, nonparallel execution, 3 GB Gradle/in-process
Kotlin, successful assembly and owned daemon exit.

Final U8–U11 reconciliation passes. Source 705f03f164ca4a6301429996c975e3e174271527,
core d9c112d927479d092f6d1132e16613f046f6ba51 and normal v1.103.312.39 are
independently verified: code 298770200, unchanged package/certificate, 643 APK
members/four ABIs and all nine public assets identical to accepted candidate.
The fresh signed production delivery passes upgrade/history/identity/settings/file,
auto-dark/large text, real backend block/restore and VPN traffic, chart/tables,
SAF export, downgrade refusal and exact reinstall. Separate signed checks pass
app-scoped exact 24-hour export and zero-data current vs retained historical
metadata. The historical dialog test's internal resource-tag assertion was not
visible externally; its actual App details/Previous installation/package text is
verified after correcting that external-only selector. Signed application bytes
remain unchanged. No unresolved blocker or tracked deferral in this Android scope.

Cleanup transaction a490f2ed9b224dad2967e5d7ed91f166 is applied: all 8,123 reviewed
members removed, 24,325,837,703 logical file bytes, no errors or exclusions, exact
scratch root absent. Owned emulators exited; temporary Gradle project unregistered.
Compact verification/recovery evidence and final captures remain under the evidence
path above. No physical .39 installation is claimed; desktop B12 and Windows F1/F3
remain explicitly outside this completed Android update. The post-release commit
contains only this reconciliation, packaging evidence and external test correction;
it does not require a second release of unchanged APK behavior.

## Current execution - October 21 review-driven UI refinement

Already authorized by the user's instruction to act on the review results.
Android specification v1.4 U1-U7 is authoritative. The seven prior suggestions
are now required in this bounded refinement; .37 remains the verified baseline.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Integrated native UI refinement | COMPLETE | U1-U7 native phone/tablet/wide, font 1.5 and short-landscape density/targets/disclosures pass. Provider policy/restart, shared-UID/details/recovery, actual VPN traffic, SAF export, retained history and live automatic theme pass. Independent Huashu capture review passes. | None. |
| Final Android update delivery | COMPLETE | Exact 9d2f427 source passed candidate 39654526171. Normal v1.103.312.38 reuses its signed bytes through publication 39659125801 attempt 2. Fresh isolated .37 upgrade/reinstall, retained identity/settings/file/history, themes, large text, firewall/traffic/export and downgrade rejection pass; all nine public assets independently match. Reviewed scratch cleanup is applied. | None. |

U1-U7 reconciliation: missing binding selects the endpoint; normal and large-text
navigation remains readable; Applications actions share a compact toolbar; Control D
has compact scope/search/tabs, expandable row metadata and a scope sheet; Firewall
shows shared-UID count with package details on demand; wide Dashboard content is
capped at 840 dp; export feedback is a dismissible overlay cleared on tab change.
No required refactor is outstanding: existing models, state ownership and immutable
query/export boundaries are retained. No new infrastructure or provider write path.

Final native layout-acceptance2-default/large/landscape passes real scope selection,
retained DNS, exact metadata, map/details and 48 dp toolbar touch targets. Normal
phone results occupy 1388/2264 (61%) of the app viewport; font 1.5 phone retains
1302/2264 (57.5%); short large-text landscape retains 538/996 (54%). Scope/tabs
share a row on short landscapes; normal portrait shows six complete DNS entries.
The independent inherited-model Low-effort Huashu reviewer confirms readable
required content and no required visual correction in the final captures.

Interaction acceptance: control-d-final, dashboard-final-r2, appaccess-final-r2,
appaccess-final-recovery-r2 and traffic-final-r2 pass. The traffic run continued
through a diagnosed disposable-emulator SIM/carrier-configuration repair, then
proved actual mobile/Wi-Fi transition, excluded direct route, document export,
retained restart and deletion. No product network workaround was added. Firewall
recovery checks actual readback before scrolling to the lazy inverse control.
Package contracts pass; gates 1667/1673 verify two workers, no parallel execution,
3 GB Gradle heap, in-process Kotlin and owned daemon exit (assembly tasks).
Durable evidence is D:/Tools/taild-ui38-evidence-20261021.

Final delivery: [v1.103.312.38](https://github.com/Darkaxt/TailD/releases/tag/v1.103.312.38)
is normal/non-draft/non-prerelease from source
`9d2f427af45d0fe92ad6dad295293ba866c6d419`, core
`d9c112d927479d092f6d1132e16613f046f6ba51`, code 298767980 and existing
pinned signer. Public APK SHA-256 is
`b3c2a309e72ad037c89b29a2d82bb049d58bfb49a49615f06e3ef9f7b9ef5fd9`.
Independent verification covers all nine asset bytes/sizes, 643 payload members,
four ABIs, exact source tag, map/notices and unchanged Windows latest channel.
The initial publication stopped at its missing-tag check; creating the exact
verified source tag and rerunning only publication completed the same cycle.

The complete fresh production-delivery38-final run passes on the normally signed
R8 APK: .37 node/always-on association, selected document directory/grant, saved
file and exact retained event survive upgrade and reinstall. System themes,
360 dp/font 1.5, rail layouts, real shared-UID enforcement and restoration, VPN
bytes/domain facts, actual SAF export and rejected downgrade pass. Unpackaged
harness corrections configure the required directory, select the actual history
scroll container and invoke/verify the real analytics toggle action before
continuing. Earlier failed attempts are retained as failed; they are not final
acceptance. Gates 1674-1677 assemble only that external harness with the verified
two-worker/nonparallel/3 GB profile, selected in-process Kotlin and owned daemon
exit. Production bytes did not change after candidate verification.

Cleanup transaction `7c24c0afefaaf2ff736ffa0341aef09d` is applied: all 16,939
reviewed generated members (17,577,211,995 logical bytes) were removed with no
errors/exclusions. The exact scratch root is absent, owned emulators exited and
the retired build-copy usage registration was removed. Compact receipts, logs,
final captures and the driver correction patch are preserved in the evidence
folder above. No physical deployment or production provider write is claimed.

No UI38 acceptance blocker or tracked deferral remains; both stages are COMPLETE.
Windows B12/F1/F3 remain open outside this Android UI release.

## Current execution - October 21 Android Geography map

Already authorized by the user's missing-map feedback. Android specification v1.3
is authoritative. The version-format delivery below is COMPLETE. B12 remains
BLOCKED/open; R33 Android implementation is now authorized after Geography; Windows F1/F3
remain later scope. Geography, Android F0, Android F2 and integrated Android final
delivery are COMPLETE. No Android implementation stage remains ACTIVE.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Geography correction and traffic assessment | COMPLETE | Offline pinned map/notices, exact country touch/list drill-down, unknown/empty/scope isolation and live auto-dark pass native phone/tablet and large-text checks. Explicitly asserted landscape viewports pass compact-landscape-r2. Map provenance and release-asset guards pass focused checks. Existing native Dashboard/export/restart/storage workflow passes dashboard-regression-r1. R33 source assessment is recorded; no capture/privilege changes activated. | None. |
| Android app/UID control integration (R33 F0) | COMPLETE | Main Firewall tab/official icon; optional typed Shizuku backend/private journal. Real shared-UID block/unblock, backend loss/reconnect, process restart, profile isolation, same/other-chain coexistence, stale-identity refusal and fresh reboot reconciliation pass f0-final-r1/f0-final-reboot-r2. Lost-response recovery, cross-profile recorded-rule recovery and live automatic theme pass at 1.5 font scale in phone and asserted landscape (f0-failure-large-r3/f0-failure-landscape-r2). Bundled licenses/icon, service classes and protected provider independently verified in current debug APK; focused unchanged policy contracts pass. | None for F0. Production/R8/signed-package acceptance belongs to integrated final delivery. |
| Android traffic measurement (R33 F2) | COMPLETE | Real VPN UID/byte/DNS/EDE-block/native search/detail/SAF export, optional public OS accounting/revocation, live auto-dark and 1.5-font phone/tablet/landscape pass f2-real-path-r12. Actual Wi-Fi/mobile transitions, protocol-based readiness, excluded direct routes, immutable retained export after update/restart and native Preferences deletion pass. Real SQLite dedup/boundaries/retention/UTF-8 capacity/epoch and focused Go IPv6/fragment/TTL/queue/loss/no-replay contracts pass. Existing native Dashboard/export/restart/storage/read-only regression passes f2-dashboard-regression-r1. | None for F2. Production package/signing/delivery belongs to final delivery. |
| Android integrated final delivery | COMPLETE | Exact 3f486dc source passed candidate 39625376476; publication 39629850389 reused the same signed APK. Normal v1.103.312.37 and all nine public assets independently verified, including package/code/pinned signer, source/core, 643 payload members/four ABIs, map and notices. Isolated .36 upgrade/identity/theme evidence and signed runtime/enforcement/traffic/export/downgrade/reinstall acceptance passed. Reviewed cleanup is applied; exact scratch root absent. | None. Physical deployment is not claimed; Windows B12/F1/F3 remain outside this Android delivery. |

Final delivery: [v1.103.312.37](https://github.com/Darkaxt/TailD/releases/tag/v1.103.312.37)
is published normally from exact source 3f486dc847f1f3fee8f1b70fa3f5201c2df50991.
Independent public verification confirms version code 298766040, the existing
package/signer and APK SHA-256
`8ce07eaa6a513055f7e3c33d701a557a4bd511c907b6ba2dafe258d5d69a6e4e`.
The initial delivery run proves the actual .36 upgrade, identity/always-on
continuity and automatic themes before a later test-only text assertion failed.
Explicit audit-only continuation production-delivery37-r3 passes signed R8
Shizuku block/unblock, actual VPN UID/byte/DNS traffic and SAF export, downgrade
rejection and exact reinstall/recovery. It does not re-claim the original upgrade.
Unpackaged harness corrections fix that text assertion and search focus; no
production bytes changed. Gate 1651 passes affected JVM regressions with two
workers, no parallel execution, 3 GB Gradle heap and one fail-fast 512 MB test
fork. Gates 1652/1653 assemble the corrected harness; owned daemon exit is
verified for each, with in-process Kotlin selected.

No Android acceptance blocker or tracked deferral remains. Durable public and
signed-delivery receipts, logs and final captures are retained under
D:/Tools/taild-android-map37-evidence-20261021. Cleanup transaction
faf9492bb82485068196cf2aaa6c6ecc is applied without errors; 17,429 reviewed
generated members were removed and the exact scratch root is absent. Both owned
emulators exited; their retired build-copy usage registration is absent.
F2 evidence is
D:/Tools/taild-android-map37-evidence-20261021/f2-acceptance.json. Native r12
uses an actual PeerAPI HTTP response to establish post-transition data-path
readiness; failed one-shot UDP/TSMP diagnostics are retained as failed/cancelled,
never acceptance evidence. No product retry, deadline, route or provider change
was introduced to make those tests pass. Closure review found no required
consolidation: the descriptor delegate, bounded metadata worker, existing history
actor and immutable view/export boundary have explicit ownership.

Gradle gate 1648 (product + native tests) and 1650 (test-only synchronization)
verified two workers, no parallel execution, a 3 GB Gradle heap and owned daemon
exit with in-process Kotlin selected. These were assembly tasks, not JVM-test
execution. Focused parser/accounting tests and real Android SQLite/native tests
supply F2 acceptance; the exact-source production checks also passed in delivery.


F0 has no remaining blockers or tracked deferrals. Its closure evidence is
D:/Tools/taild-android-map37-evidence-20261021/f0-acceptance.json. The lifecycle
fix clears both the remote record and SDK callback cache on view teardown;
landscape system insets are consumed by the containing row. Final source checks
use the correct selected profile and completed-inspection state. Refactoring
review found no required new abstraction: the fixed typed backend, application
controller and private journal directly own this feature's lifecycle and rules.
No physical-device privilege grant or production firewall change is claimed.

Post-delivery request (October 21): after the completed Android app and its final
release are verified, launch one bounded independent agent for a read-only layout
review and prioritized improvement suggestions. Cover current rendered phone/tablet,
large-text and light/dark layouts using the actual final package and captures.
Use the inherited main model at Low effort under the standing worker policy.
This is a post-delivery review, not another implementation stage or authority to
apply a redesign. Final delivery and the requested independent read-only review
are COMPLETE. The inherited-model Low-effort reviewer inspected eight captures;
populated-map and large-text debug fixtures were explicitly distinguished from
production-signed captures. Main-agent readback confirms the endpoint-action,
traffic-density and large-text observations. Suggestions, not new acceptance
criteria or an authorized redesign:

- Prioritize Select endpoint over Retry when no endpoint is selected.
- Intentionally arrange large-text controls/navigation; confirm the fixture
  observation in the signed package before classifying a release defect.
- Compact traffic Coverage/export actions and excessive vertical gaps.
- Align Control D settings with scope selection and disclose lengthy coverage
  text on demand while retaining required policy/recovery context.
- Emphasize shared-UID affected-app counts; move package identifiers into details.
- Consider a bounded landscape working column or aligned traffic columns.
- Place export confirmation near its action rather than across unrelated tabs.

This screenshot review does not establish live interaction, TalkBack or measured
touch-target acceptance and creates no claim that suggested changes were applied.

Gradle gate 1640 verified two workers, no parallel execution and a 3 GB Gradle heap;
in-process Kotlin was selected, and owned daemon exit was verified. No JVM-test
execution is claimed for this build; unchanged policy-test evidence is gate 1631.
Geography closure review found no required refactor: native paths reuse the existing
snapshot/filter/query/export boundary and design system; the static asset and build
guard add no new runtime service. Native evidence and inspected captures are retained
at D:/Tools/taild-android-map37-evidence-20261021. Gradle gates 1625/1627/1628/1629
verified two workers, no parallel execution and a 3 GB Gradle heap with in-process
Kotlin; each confirmed owned daemon exit. Gate 1625 owns focused unit-test evidence;
the later tasks build the native test APK and do not claim JVM-test execution.
The subsequent
Windows/Android smart exit-node trigger is evaluation only, recorded in the Android
specification; it creates no concurrent implementation stage or live routing action.

## Current execution - October 21 Android numeric version suffix

Already authorized by the user's explicit `.N` correction. Android specification
v1.2 is authoritative; this current record supersedes historical current labels.
Desktop B12 remains BLOCKED/open and R33 remains outside this bounded correction.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Android version compatibility | COMPLETE | Dotted APK/tag formatter, unchanged native base/runtime stamps, strict artifact identity, legacy/dotted tag and release sequence guards pass focused regressions. Inherited TailDNS formatter and Windows retain `+`; package/signer are unchanged. | None. |
| Android final delivery | COMPLETE | Exact d71dddeda source passed candidate 39572906227 and publication 39578304804. Public v1.103.312.36 package/code/signer, nine assets, 638 members/four ABIs and provenance independently verified. Isolated +35 upgrade/recovery and four phone/rail light/dark layouts passed; stock ObtainX 2.21.0 offered, downloaded and installed .36, then reported Up to date with the exact public APK hash. Both owned emulators exited; reviewed cleanup removed all 6,980 scratch members. | None for this correction; physical deployment is not claimed. |

No blockers or tracked deferrals remain for this correction. Evidence lives at
D:/Tools/taild-android-dot36-evidence-20261021. The signed APK source is d71dddeda;
a post-publication test-only IME visibility wait fixes an observed harness Back
race, with unchanged production bytes passing resumed native acceptance.
No physical installation is implied. Refactoring review:
no new architecture or runtime abstraction is needed; version identity is shared
by the existing preparer and verifier, with a bounded inherited formatter option.

## Current execution - October 21 upstream maintenance

Already authorized by the existing maintenance heartbeat. This current record
supersedes historical current-work labels; desktop B12 remains BLOCKED and open.
No device deployment or provider-policy change belongs to this cycle.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Core promotion and Windows release | COMPLETE | Trusted exact-head core PR 34 reviewed and merged as d9c112d; normal windows-v1.105.0+36 independently verified against the existing Ed25519 key and all five payloads. | None. |
| TailDNS Android promotion and release | COMPLETE | Exact-head trusted Android/core checks, unchanged-tree PR 24 merge ce33814, normal v1.103.312+34 APK/package/signer/provenance/ABI and companion verification. | None. |
| TailD inheritance and Windows delivery | COMPLETE | Reviewed pins and immutable signer closure aligned; actual-core overlay and package/recovery checks passed. Inheritance 39554230941 checked/promoted b6229c9 with exact TailDNS ce33814 ancestry. All fresh release gates passed in 39555896862; normal windows-v1.105.0+28 independently verified against all signed manifests, 444 members, exact R36 assets, runtime notices and core identity. | None. |
| Final maintenance reconciliation | COMPLETE | All promoted source/release workflows are successful with no running or queued cycle; no upstream updater candidate remains. SleepManager upstream 851a1bd is fully incorporated (17 ahead, 0 behind); v0.7.3.1 assets retain their verified digests. Reviewed cleanup ticket is applied, all 5,503 generated members removed, and the exact scratch root is absent. | None. |

The bounded repair keeps the guard fail-closed and advances its exact source,
require/replace, module checksum, build stamp and signed-manifest identity together.
GitHub still owns the actual TailDNS ancestry merge, read-only verification and
isolated fast-forward promotion. No inherited workflow or product channel is
enabled/redirected. The previously reviewed signer closure is unchanged apart
from the core identity constants; its verified immutable reference is 1fbe991.
No tracked deferrals. Evidence: D:/Tools/taildns-upstream-verification-20261021.
Public +28 installer SHA-256:
aa22256db3fdce12664c4c0fa765f78cfc0cd053336b06467483e5ee280249a8,
117,322,413 bytes. Source b6229c9af268841db5c1d75232998a18020c3770,
core d9c112d927479d092f6d1132e16613f046f6ba51, signer tooling 1fbe991.
Ed25519 signing is verified; Authenticode remains absent. Fresh CI refusal/recovery
is explicitly not a real-tailnet migration test. No device installation or B12
real rollout/rollback/final acceptance is claimed. TailD Android +35 is unchanged.
Cleanup initially retained empty read-only Go-module directories. Their reviewed
identities and absence of regular files were rechecked, only their DOS read-only
attribute was cleared, and the same native cleanup ticket completed successfully.
The signed receipts and compact verification evidence remain at the durable path
above; the public releases retain the independently verified installable artifacts.

## Current execution - October 20 Android device-list correction

Already authorized: remove redundant owner headings, show Android for the local
device without self-node OS metadata, and use the Windows official integration
marks in native navigation, and match the DNS filter to Tailscale search styling.
Specification: Android v1.1. This current record
supersedes historical current-work labels without reopening completed A1-A4 or B12.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Device-list and navigation correction | COMPLETE | Both device-search paths omit owner headings and share presence/OS rendering; local Android platform, official mark geometry/attribution, rounded DNS search/clear, labels and live auto-dark pass focused and native phone/rail checks. Existing peer details, filtering and pinning remain covered by exact-source regressions. | None. |
| Android correction delivery | COMPLETE | Exact-source backend/core/JVM/format/lint/production/TV gates, protected signing and native acceptance passed. Normal v1.103.312+35 publication 39481591655 reuses candidate 39479150613. Independent public verification confirms all nine assets, source/core, existing signer, code 298753760, four ABIs and all 638 members. | None. |

ObtainX on ZFold7 now tracks TailD Android +34 with APK/title filters and actual
installed-version detection. Both separate READ/Write credentials are registered
with explicit human authority; no policy change is authorized or performed. The
phone may disconnect; remaining runtime verification uses an isolated emulator.
No tracked deferrals. Desktop B12 and R33 remain separate unresolved boundaries.

Current verification: candidate 39479150613 passed at exact source 54a265e;
all required source checks and CodeQL passed. Earlier candidate 39477027818
stopped before signing at the removed alternate-search owner helper; the shared
device renderer resolves it. Native initial run proves +34 -> +35 node/machine
and always-on continuity, then exposed a test-only assumption that a two-row list
must be scrollable. A corrected external harness asserts absence of the owner
heading directly and focuses the field before its focus-only clear action.
The resumed normally signed +35 run passes all four phone/rail light/dark
captures, search retention/clear, owner/OS/navigation checks, rejected downgrade
and exact reinstall. That resumed run does not re-establish the +34 origin;
the first run owns its verified upgrade evidence. Harness-only corrections are
outside the unchanged production APK and will be committed with delivery evidence.
Evidence: D:/Tools/taild-android-ui35-evidence-20261020. Public APK SHA-256:
08fc777559ab3f16f61d2365a55a7ce7c4fa28dae8b0d987ffc2b7af348b5440.
All four correction requirements are reconciled, with no blocker, deferral or
ACTIVE stage in this correction scope. Windows latest remains +27. ObtainX's
Android feed can deliver +35; ZFold7 was upgraded only to +34 in this session,
with its real node identity/settings and both separate provider credentials
verified. No +35 physical installation or real policy-write test is claimed.

## Current execution - October 20 Android R37

The human instruction starts Android implementation and updates its specification
against shipped Windows R36. This current record supersedes historical ACTIVE
labels below; those dated entries remain evidence, not concurrent execution.
Authority: PRODUCT-SPECIFICATION.md R37 and ANDROID-EXPANSION-PROPOSAL.md v1.0.

| Stage | Status | Acceptance satisfied | Acceptance remaining |
| --- | --- | --- | --- |
| Desktop Stage 10 | BLOCKED | Bounded Windows R36 publication and prior deployment evidence retained. | Broader B12 real rollout/rollback, updater/lifecycle and final reconciliation, including recorded source prevention gaps. |
| Android A1 - Tailscale representation and history | COMPLETE | Native device/detail/control/preferences workflow, durable opt-in observations, real TailDrop receipt/save, process restart/gap, phone/tablet/font/orientation and live system-theme acceptance; inherited VPN/DNS/broadcast/Recents contracts. | None for A1. |
| Android A2 - Control D | COMPLETE | Native setup/history/direct actions/editor/basic management, Keystore/SQLite, seven-day metrics, live theme, dismissed-review, readback ownership, account reset and restart/reconciliation fixture acceptance; actual READ inventory/policy/history; adaptive Tailscale matrix. | None for A2. |
| Android A3 - Dashboard and lifecycle | COMPLETE | Scoped seven-day panels, exact drill-down/document export, source health, bounded catch-up, overlap/retention/off/cancellation, hidden-page work, terminal read failure/retry and real-process restart pass. | None for A3. |
| Android A4 - Delivery | COMPLETE | Exact-source clean gates, protected existing signer, isolated in-place upgrade/recovery, retained READ access, TalkBack focus/navigation, normal v1.103.312+34 publication and independent public package verification. | None for A4; physical-device continuity, desktop B12 and R33 F1-F3 retain their separate boundaries. |

Desktop parking: external B12 acceptance requires separately scheduled real
Windows rollout/rollback and reconciliation on the owning installed profile;
the current Android instruction does not authorize a new Windows device cycle.
Resolution requires that authorized physical cycle and the recorded source fixes;
Windows Stage 10 cannot close until both pass. Internal source gaps remain owned
by B12 and are not relabelled satisfied or deferred into Android. Android A1 has
no dependency on desktop updater completion; Windows behavior is the reference.
This explicit Android prioritization creates no second ACTIVE stage.

Requirement mapping: A1 owns native Tailscale navigation/device/preferences, local activity
and TailDrop history; A2 owns provider credentials/binding/Recent DNS/policy;
A3 owns all compatible dashboard/export and cross-source lifecycle acceptance;
A4 owns integrated regression/accessibility, identity/migration and final distribution.
A2 adds its real Control D destination and the adaptive two-destination rail needed
to preserve short-screen access. A3 completes three-destination navigation with
Dashboard and cross-destination lifecycle verification.
The final TalkBack audit belongs to A4 after all native destinations exist; UIAutomator
semantics checks are not claimed as an actual TalkBack session. These named final
integration checks do not excuse any unmet slice criterion. Do not release a partial APK.

A1 reconciliation: native matrix run 14 passed all five cases: 360x800 phone,
412x915/150%-text phone, 840x900 tablet, dark landscape phone and dark landscape
large-text tablet. Actual testcontrol/DERP peers, search with keyboard, details,
Preferences/DNS back navigation, UI and package-scoped broadcast VPN controls,
unchanged DNS preferences, opt-in history and real incoming TailDrop/document save
passed. New processes retained scoped history and recorded prior-observation gaps.
Live system theme changes repainted TailDrop while retaining its tab and VPN;
dark/light screenshots were inspected. Real Android SQLite fixture checks passed
off/scope/dedup/restart/delete. JVM regressions, inherited branding/Thor Recents,
current APK builds, gate resource profile and daemon-exit checks passed. A1 has no
remaining blocker or deferral. This is isolated emulator/development-build evidence,
not physical-device, provider or release acceptance. R33 F1-F3 remain separately
required with their original dependencies; they do not weaken A1-A4.

A2 reconciliation: final native fixture run 9 passes actual UI setup, exact
client selection, retained total 124 against recent limit 100, overlap replay,
inline action, floating editor, custom-rule create/update/delete and basic filter,
service/option controls. Exactly nine deliberate fixture writes occur; stale or
consumed intents, account mismatch and process restart add none. A committed write
with a lost response remains unresolved across process death and reconciles by
READ only. Actual Keystore key loss, recording-off, scope changes and deletion pass.
The editor's live system-theme transition retains text/action, and dismissing an
in-flight review invalidates its eventual preview. A storage-context correction
keeps fixture SQLite in the explicitly selected device-protected test context.

Live READ run 3 verifies the human-selected endpoint/profile, all four policy categories
and matching observations through native Android against the real provider. Only GET
is issued and no Write credential is present. The user explicitly restricted live
verification to reads; management mutation/recovery remains synthetic fixture
evidence. The READ token travels through a one-shot owned-emulator socket, never
an argument/log/plaintext file, and its isolated ciphertext/key/history are removed
after the test. Provider policy/resources and physical devices are unchanged.

Adaptive navigation regression run 16 passes the complete five-case Tailscale
matrix, including real transfers, phone/tablet/large text, short-screen Preferences
and live system theme with selected TailDrop tab and VPN preserved. This supersedes
run 15's failed short-screen bottom-bar layout. A delayed pre-write reload cannot
overwrite verified post-write policy; its held-response regression passes. READ
account changes clear Write access even before endpoint selection, verified using
real Keystore storage. Current source APKs and instrumentation compile, focused
contracts and inherited branding/Thor checks pass; Gradle gates verify the required
resource profile and daemon exits. No A2 blocker or tracked deferral remains.

A2 closure assessment: the concrete app-owned model, private stores, fixed-origin
API and separate credential roles serve this stage directly. Completion handoff,
dismissal and readback ownership findings were resolved and verified in A2; no
additional consolidation stage or speculative infrastructure is needed. Compatible
dashboard queries/export, full retention/backfill and recording-off during ongoing
cross-destination work remain explicitly assigned to A3, beyond A2's off/read and
scoped-storage checks. A1/A2 APKs remain unreleased until A3/A4 finish.

A3 reconciliation: native Dashboard run 6 passes full retained DNS and local
activity totals beyond their recent-list limits, matching detail selection and
actual Android document-picker export/readback with the selected revision. A live
system dark-mode transition preserves Geography and its data. Scope changes,
navigation during held HTTPS and SQLite work, terminal SQLite failure with
explicit recovery, recording-off cancellation and transient reads pass. A fresh
process restores the retained Dashboard scopes. Real SQLite checks cover
overlapping replay, capped-response preservation, cancellation rollback,
seven-day expiry, recording-off ordering, deletion watermarks and restart.
Focused snapshot/catch-up contracts and current development builds pass; gate
profiles and daemon exits were inspected. Live READ run 4 confirms the new
windowed catch-up against the selected existing provider target using GET only,
without a Write credential or provider mutation. These remain owned-emulator
and read-only provider results, not physical-device or release acceptance.

The Dashboard captures its own window, independent of a stale provider refresh
timestamp. Aggregations run with the background snapshot query; panels, detail
filters and export share immutable facts. A3 closure assessment found no required
consolidation: existing application jobs and the history actor own work, with no
new service, polling timer or generic coordination layer. No A3 blocker or tracked
deferral remains. A4 owns the final integrated accessibility/identity/upgrade and
distribution gates. No intermediate APK has been published.

Local activity scope includes the control-origin digest, tailnet, stable self ID
and user. Node IDs from different custom control servers cannot share history.
Missing profile context is unknown; stale preferences/health clear with the bus
profile boundary. TailDrop saves retain the scope captured when their writer
opened, rather than borrowing whichever profile is current at completion. Files,
URIs, text/clipboard payloads and credentials are not persisted in the ledger.
Android schema v1 is independent of Windows history migrations. The recorder
consumes the existing notification bus without adding a watcher, timer or service.
All test installation/control so far is confined to the task-owned emulator;
the connected physical Thor, real tailnet and provider policy remain untouched.

A4 current verification: the public device-list deep link selects Connection
from Dashboard, including a previously selected Activity tab; the independent
public-UI regression passes. Dashboard integrated rerun 4 passes the full native
workflow. Large-font portrait Control D/Dashboard run 7 passes, followed by
landscape Control D run 8 and Dashboard run 9 on the 800x360 dp phone and 900x840 dp
tablet at 150% text. The editor retains its draft through a live system theme
change, permits real keyboard input and offers only the inverse icon. The actual
short-screen Dashboard sheet exposed hidden fixed-header controls; it now opens
fully and scrolls the complete details/filter/export view. The corrected workflow
passes actual document export/readback, cancellation, hidden-page HTTP/SQLite work,
terminal failure/retry, off/cancellation, restart and retained scope checks.

Compose test scrolling replaces custom gesture/end detection, with explicit
render-clock synchronization after native taps. A framework teardown stall in a
prior combined run was diagnosed from its owned JVM stack; failures are now
reported before teardown, and the corrected complete standalone workflows pass.
Backend/inherited contracts and release lint passed before this UI-only correction;
new exact-source CI must verify the final tree. Gradle builds verify two workers,
no parallel projects, the 3 GB Gradle heap and single-use daemon exit.

A4 delivery reconciliation: final candidate 39451115770 at
0f7d1ad6b993d3efbf68757ba962b71f110dddb1 passes isolated build/signing, exact-source
checks 39451113993 and CodeQL. It supersedes candidate 39445685301. The protected
main-only environment reuses the existing signer; no key was generated or rotated.
Normal Android release v1.103.312+34 was published by run 39466380329 from that
exact checked commit and independently downloaded. Package io.github.darkaxt.taildns,
versionName 1.103.312+34, code 298751830, existing pinned certificate, core
28b0deb7805710f50689f4aa133ed911f74e504d, all four ABIs, notices and all 636 APK
members match. APK SHA-256:
`c6f58c01b9ecd7019c7793019fac16ff9645228907edc9ba9d7d755c13da539b`.
All nine normal-release assets and companion checksums verify. Windows +27 remains
the repository's latest-release channel.

Production-signed delivery evidence is cumulative on unchanged APK bytes. Run 9
performed the real published TailDNS +33 -> TailD +34 in-place replacement and
verified stable node/machine identity, DNS/manual resolver settings, always-on
association and an actual TailDrop document save with the retained folder grant.
Run 10 verified the saved-history UI metadata and file body. Run 18 completed
native READ setup against the existing ZFold7/Hardened target and populated the
Dashboard. Run 21 passed nondestructive downgrade refusal, exact reinstallation,
node/machine and DNS/folder/analytics/READ-vault retention, external VPN control
broadcasts and credential removal. Those runs stopped at later harness issues;
their aggregate failures are not reported as passes. Finalization run 29 passes
actual local-history confirmation, measured 48 dp actions, bound TalkBack touch
exploration and accessibility-focus navigation across all three destinations,
service restoration and an exact-token absence audit of emulator logs.

The external harness uses one UiAutomation connection mode, labelled controls,
Compose virtual-node traversal and readiness tied to actual navigation/layout.
It reacquires only handles rejected stale before gesture dispatch. Current Gradle
builds confirm the shared gate, two workers, no parallel projects, 3 GB Gradle
heap and exited single-use daemons; no active native build concurrency is claimed.
Compact source-bound receipts, log hashes and selected screenshots are retained
privately under D:/Tools/taild-android-r37-evidence-20261020. No physical device
was installed or controlled and no live provider policy/resource was changed.
R37 A1-A4 have no remaining acceptance blocker or tracked deferral. Desktop B12
and R33 F1-F3 remain explicitly separate and unresolved.

## October 18 scheduled inheritance within ACTIVE Stage 10

Already authorized by monitor-taildns-upstream-updates; no device control or
installation. Stage 10 remains the only ACTIVE stage and broader B12 stays open.
Core PR 33's exact trusted head 87ea0c55f0eaae13f0538a391589ec6cbd8cce3c passed
run 39011937592 and was reviewed before merge 28b0deb7805710f50689f4aa133ed911f74e504d.
Windows 1.105.0+35 passed isolated release run 39100964600 and independent public
signature/key/source/version/architecture/five-payload/notice verification.
Android PR 23's exact trusted head 7987bd677663d9170b369dee341554982b0ca40e passed
run 39101428463 before merge 84e54804c0fc4b39f5d9a1ce7acaf3593fae316e. Normal
1.103.312+33 passed release run 39102441970 and independent APK package/version,
monotonic code, pinned signer, four-ABI core provenance and companion checks.

Bounded scheduled-maintenance acceptance is COMPLETE. Initial capture run
39103037598 correctly rejected the advanced core before overlay review. The
same guard failed locally, then passed after aligning only the reviewed core
identity. All ten overlay inputs are unchanged; the actual Go module checksum,
overlay, protected-signing and package/replay/recovery contracts passed. The
immutable trusted signer closure at fc3061b1d235e913afe802ece9135f882d7fa3c9
changes only the three expected core identity constants from its prior pin.

GitHub run 39103390868 captured exact TailDNS 84e54804 and passed full inherited
Android, DNS and Windows core checks before scoped fast-forward promotion of
217f83dc37b4173faed0a9b4061fcc329e778eca. Its tree equals reviewed e8bc54e9;
TailD analytics/UI/channel and the matching shared-core require/replace survive.
Normal windows-v1.105.0+27 at that exact source passed all eight release jobs in
39104476069, including fresh isolated install/upgrade/rollback/uninstall and
failed-migration recovery. Independent public download verification passed the
pinned Ed25519 release/package/core signatures, source/core/module/version,
installer checksum/size, all 444 payload members, every core PE source/version
stamp, runtime identities/notices, exact accepted R36 JS/CSS and channel overlay.
Installer: 117321861 bytes; SHA256
b05690f5539ebe261c22f7188e1593f65b41c3e98e77b5c5ecc761602f5e6153.
Product executables and installer are truthfully not Authenticode-signed.

SleepManager is 15 commits ahead and zero behind upstream; verified v0.7.2.1
remains current. No device installation/control or provider-policy change took
place. Stage 10 remains the sole ACTIVE stage: broader B12 real rollout,
rollback/final reconciliation and the tracked stable-working-directory source
prevention remain open, with no CI-to-device acceptance claim. Compact public
receipts and exact-source run records are retained in
`D:/Tools/taildns-upstream-verification-20261018/`.
Exact registered scratch cleanup is applied: all 957 reviewed members removed
(591613244 bytes), no residual root; durable receipts and active module cache
retained. Pre-existing dirty Android and SleepManager files remain untouched.

## October 17 R36 refinement within ACTIVE Stage 10

Already authorized by the next-Windows-release request and analytics screenshot.
Stage 10 remains the sole ACTIVE stage; B12 remains unresolved. Execute the
connected device/preferences/Control D layout changes and terminal analytics read
correction, then validate native-served assets, scoped history totals and error
recovery, reconcile R36 and commit. No extra stage or delegation. The subsequent
explicit "go ahead" authorizes the normal release and local in-place deployment
under PRODUCT-SPECIFICATION.md; this remains within ACTIVE Stage 10.
R36 implementation acceptance COMPLETE. The self-first live table, presence/OS
icons, exact-hover relative last-online values and connection switch replace the
device/exit widgets. Preferences contains ordinary analytics and conditional
exit-node rows; Admin console follows TailDrop with fresh native policy checks.
The reviewed exact-core overlay hides tray Rebuild without modifying its source.
Recent DNS uses five columns including First seen and Total over retained seven-day
account/endpoint/question/type facts, independent of recent-list/search bounds.
The compact binding toolbar sits beside collection state; source status is in About.

The actual owner IPC reproduced the analytics failure after all five panels had
finished: the combined 20,600,943-byte replies exceeded the unchanged 16 MiB pipe
cap when sent again as a terminal batch. The new terminal receipt carries only
revision/version/count metadata, with complete/ordered/same-revision assembly in
both clients. No cap increase, timeout or automatic retry. Completed panels survive
a later failure; missing panels show Unavailable and explicit revisits can recover.
Specific sanitized SQLite read errors remain distinct from collection state.

Fresh evidence: focused backend/query/pipe/metric tests, frontend checks/tests,
Angular production build, Debug/Release native builds, exact-core systray tests,
and native served-layout/action/error acceptance at restored sizes and 100/150%
zoom. Native tests complete a batch above 20 MB. Read-only installed-view verification
also completed 20,667,661 bytes in 144.4 seconds with a reusable connection; the
same seven-day cutoff gave Total 449 and matching earliest observation in Analytics.
The active history passed SQLite 3.54.0 quick_check. Codex's different file view
reported corruption; no repair/reset or active-history mutation was performed.

Compact evidence and exact accepted UI hashes are retained at
`D:/Tools/taild-stage10-validation-20261013/windows-refinement-r36-20261017/`.
Final R36 reconciliation: every requested behavior above is satisfied and verified;
no current-scope blocker or tracked deferral. The closure assessment found no
additional necessary refactoring. Existing broader B12 is unchanged. This delivery
initially prepared source for the next release without publication or installation.
The subsequently authorized +26 delivery is verified from checked commit
914859843873d7639f980dc603e6cf9af9b559e7 in release run 39068147602, with all eight
gates successful, including fresh isolated install/upgrade/rollback/uninstall and
failed-first-migration recovery. Independent public verification covered the normal
release, pinned envelope/package/core signatures, all 444 payload files and exact
native-tested R36 assets. Installer SHA-256 is
`90ace6b9237bbb055148b2f33e0cd3ed3c87d32e52a950bc8d2182789cf88c33` (117,321,187 bytes).
Authenticode remains truthfully not-signed.

The accepted local broker request 0c18abd3ce324c688736ada5090008bb and installer
both exited 0. Fresh canonical before/after checks preserve node/signing identity,
addresses, profile, credentials, preferences, resolver, analytics configuration
and owner/location. The protected sequence floor is 26. Public DNS and MagicDNS
pass; both services run and live DNS collection is connected. History keeps the
same file identity and WAL mode and passes SQLite 3.54.0 quick_check on both sides.
Traffic grows by 11,267 observations; DNS net decreases by six while the seven-day
retention floor advances, without a reset or repair. The installed collector's
five-panel seven-day Overview assembled 21,233,415 bytes in 104.25 seconds and
reused its connection, with the unchanged 16 MiB per-message limit. The ordinary
owning-user tray restores one native window and its minimized instance.

The deployment preflight initially waited on background/service processes that
share TailD.exe with the window launcher. Supported graceful stop/resume released
that exact wait before the original command proceeded; no process was killed and
no duplicate installer ran. Retain the original script and recovery receipt as
evidence. Final delivery receipts are in
`D:/Tools/taild-stage10-validation-20261013/release-26/`.
The cleanup helper removed all 390,606,699 scratch file bytes and all 534 reviewed
members; its ticket is applied and the exact scratch root is absent. The remaining
directory lock was traced to the tray, launcher and collector inheriting the
candidate's temporary working directory. They exited normally and were restored
through the actual unelevated Explorer boundary with the stable installed working
directory, without stopping the VPN service or changing policy. Live DNS reconnected
and the ordinary window restored before the same ticket completed with elevation.
This is a verified live recovery, not a source-level prevention claim. Preventing
temporary working-directory inheritance on subsequent updates and proving that
upgrade path remain part of the existing unresolved B12 lifecycle acceptance.
Broader Stage 10/B12 remains ACTIVE; the bounded R36 publication/deployment is verified.

## October 17 scheduled inheritance maintenance within ACTIVE Stage 10

R02/R03/R04 maintenance acceptance COMPLETE under monitor-taildns-upstream-updates;
Stage 10 remains the single ACTIVE stage and broader B12 is unresolved. No device
installation/control or provider/history mutation was authorized or performed.
TailDNS core +34 / Android +32 current tags, normal releases and all public asset
digests match the independent October 16 receipts; the pinned core signature was
reverified. SleepManager upstream 0a4baf7878fcacc9f49142b3df30f28a281a24c2 is already
contained in fork main 4eba7ae93530c570bf43ade0c3d17be4a411eca7 (zero missing,
15 fork-only commits); its latest normal release/signing run is unchanged/healthy.
Unrelated Dependabot PRs and existing dirty Android/SleepManager files were preserved.

Inheritance failure 38878375267 was caused by an unreviewed core pin advance.
Reviewed core da0ed79f060255698c4a99eeb7b1deee037c7479 leaves all overlay inputs,
local DNS, tray, installer, updater and version contracts unchanged. Exact module,
sum, overlay/manifest/build stamps were aligned; the existing mismatch regression
failed before repair and exact-source overlay/signing tests then passed. Run
39007137787 passed merged contracts and full Android/DNS/shared Windows-core
verification at candidate 40ca96f10ad774a9acf4cea7e080635da8efd17f, then exposed a
promotion guard that misclassified GitHub dynamic CodeQL/dependency jobs. The guard
now checks every inherited source YAML workflow while leaving built-in jobs active.
Immutable signer tooling advanced to reviewed b657f3d04c43d546ebeca40f30bd059b85064561;
only the three core identity constants differ in its trusted signing modules,
with canonical signer/package validation and production key identity unchanged.

Run 39008331084 passed the ancestry-only retry and ordinary GitHub fast-forward
promotion to 10f7409ef302f6bb00e40d8edb634338691fb805, preserving parents
 ec749bb4f2c156726b4c0d469e073ce723628250 and TailDNS main
57ae79e2c4782b3b1519839957104f469676fb1b. Native evidence reuse was verified against
the retained exact checked bundle: the complete non-doc/non-workflow product tree
and native verification job were unchanged. The existing inherited_checks=false
option avoided repeating native builds; newly captured real source changes still
force them through source_changed. Main's focused check 39008397651 passed.

Normal release **1.105.0+25** at exact promoted source 10f7409ef302f6bb00e40d8edb634338691fb805
passed all eight gates in run **39008459614**, including fresh isolated Windows
install/upgrade/rollback/uninstall and complete-product failed-migration recovery.
Independent public download verified pinned Ed25519 envelope/package/core signatures
and key identities, all 444 payload members, exact core/module/source provenance,
unchanged actual core VERSION.txt base 1.105.0, sequence 25, AMD64, history schema 4,
pinned runtime/notices and exact native-tested R35 UI assets. SQLite remains 3.54.0;
executables/installer remain not Authenticode-signed. Installer size 117310284;
SHA256 04e7fb48b663aa86e9446551d238296f1d6f5af8618ce57af1f1167e11753d93.
This is CI/public-artifact acceptance, not real-device Stage 10/B12 acceptance.

Compact evidence: D:/Tools/taild-upstream-verification-20261017. Reviewed cleanup
transaction a7b63ddf4e6b239eb8694fe1b8ab909d / ticket
9fd0538673c356710bf9fe93b5778772001b47ad69af32859e2406075d5786bc applied completely:
479167316 expendable bytes removed, exact task scratch root absent, no residuals.
Prior +22/+24 cleanup residuals were not touched. Current maintenance blockers and
tracked deferrals: none; existing B12 real rollout/recovery/final reconciliation
and later Android/R33 stages remain unchanged and open.

## October 17 R35 inline decision controls within ACTIVE desktop Stage 10

R35 replaces the Recent DNS Actions column with tick/forbid/Edit icons beside
the decision badge. R35 implementation acceptance COMPLETE: four actual rendered
table columns; icon-only tick/forbid/Edit controls retain accessible names,
tooltips and keyboard focus. Measured icon groups remain adjacent to the badge
at six real restored native window sizes at both 100% and 150%, including narrow
sizes; the existing table scroller handles constrained widths. Native workflow
passes keyboard Allow, direct Block, floating Edit/save/Escape/focus, searches,
conflict/uncertain-outcome rejection without retry and list reachability. Type
checks, frontend contracts and production Angular/native Debug builds passed;
native-verified frontend source matches the checkout. Evidence/synthetic captures:
D:/Tools/taild-stage10-validation-20261013/inline-actions-r35-20261017.
No current-scope implementation blocker or deferral remains; broader Stage 10/B12
is still ACTIVE. The user subsequently authorized release and local deployment
as +23. Release/public verification COMPLETE for +23 at source
e3c078640d217fbe448ea4562d6c588251f0cb44, run 38977684748: eight gates passed;
pinned signatures, all 444 payload members and exact native-tested UI verified.
Deployment remains unresolved: an executable lock caused installer exit 5 and
recovery restored verified +22, advancing highest_subversion to 23. A conditional
attempt verified all TailD processes exited and exact executable DELETE access
succeeded, then correctly refused sequence 23 replay. Original lock ownership
was not established; no production workaround or anti-replay reset was applied.
The +22 reader and ordinary collector/window were restored. Evidence:
D:/Tools/taild-stage10-validation-20261013/release-23.
The user explicitly authorized "Release and deploy +24". Product release and
deployment acceptance COMPLETE for **1.105.0+24**, exact source
04176348bc7b4988601fb15c5969eea87db183d9, run **38979910317**. Every required
release gate passed; unchanged isolated installer acceptance was reused from
38977684748 only after the workflow's exact-tree check. Independent public
verification passed pinned Ed25519 envelope/package/core signatures, checksums,
all 444 payload members, production debug-hook absence and exact native-tested
UI assets. Installer SHA256:
fd457a09d53d1dd575c56973f0135296a6195733b4859e9eea3d311cc598660d.

Accepted administrator request b6b086894dc0437892fc75c836e37115 and the ordinary
installer both exited 0 after explicit process exit and exact file-access checks.
Readback verified node/addresses, signing/trusted keys, profile, credentials,
preferences, resolver and collection settings preserved; public/MagicDNS and
both services healthy. Collector collecting and live DNS connected were checked
after installation and again after ordinary window/launcher exit, then the single
native window was reopened. Installed frontend bytes match native-tested assets.
Installed UI verification is Win32 activation plus asset identity, not production
DOM instrumentation or a real Control D policy write.

A live read-only history audit reported malformed data before installation.
No database repair/reset was applied. After graceful owner exit, a retained exact
recovery snapshot and original quiescent integrity/count checks passed. Consistent
quiescent before/after audits verified healthy WAL and the same history inode;
new DNS/traffic observations arrived, traffic increased 853 rows, and DNS decreased
403 with the seven-day expiry floor and earliest observation advancing. Exact
live-read cause remains unestablished, as does the original +23 image-lock owner;
these observations remain visible within broader B12, which is still ACTIVE.

Evidence: D:/Tools/taild-stage10-validation-20261013/release-24. +23 disposable
scratch cleanup completed. +24 cleanup removed all 390568366 file bytes, but four
empty directory entries remain: the installed helper returned locked for the
{app} leaf even in accepted administrator request 141bc609871342c1b2097bb605fb0277.
Cleanup is externally blocked on that exact leaf becoming removable; its valid
partial ticket c82f162f44edf291d49027262d1fbe17cd386f45f87966698f7e0bca4686103a
is retained. No alternate deletion/ACL change was attempted. The previously
declined +22 cleanup was not retried. This ancillary cleanup is not COMPLETE;
the verified release/deployment result above does not claim all of Stage 10 closed.
Closure review found no new write path, obsolete action-column path or material
current-scope consolidation need.

## October 16 R34 correction within ACTIVE desktop Stage 10

R34 in PRODUCT-SPECIFICATION.md owns restored-window Recent DNS reachability,
decision-label search, contextual direct Block/Allow actions and the floating
Edit dialog. Local implementation and verification passed: actual native window
resizing at 100%/150%, searchable decision labels, contextual actions, dialog
geometry/focus/Escape, explicit save, fresh prepare/apply/readback, conflict and
uncertain-write rejection without retry, retained historical decisions and
unchanged profile-review controls. The original table measured zero height at
1264x761 and 1008x729 client sizes; the corrected list retains 160–196px minimum
and grows into available space with internal scrolling. Profile regressions
include shared-scope changes, denied endpoint reads, unsupported action toggles,
coalesced searches and 560px layout. Type checks, production Angular/native Debug
builds and affected backend/frontend checks passed. Native receipt/synthetic
screenshots: D:/Tools/taild-stage10-validation-20261013/recent-r34-20261016.
R34 release acceptance COMPLETE: normal release **1.105.0+22**, exact source
021a8f7f113fa0cb6cf58e629c8254e171ae4fd3, passed all eight release jobs in
38961286789. Independent public download verification passed pinned Ed25519
release/package/core signatures, all 444 payload members, checksums, exact
upstream/core identity, AMD64 binaries, SQLite 3.54.0, production debug-hook
absence and byte-exact native-verified JavaScript/CSS (HTML equal except CRLF).
Installer: 117303862 bytes, SHA256
bf8ce84fbd6064e1348080765f0a03a32329fb93906a1c5a7fb99be38087e4d8.
The GitHub tag points to that exact source. The subsequent user instruction
"deploy" authorizes local in-place installation. Broker request
8261e6c23c6e4a43a1e39e98917c9a4e completed with elevated command/installer exits
0. Local deployment acceptance COMPLETE: installed signed inventory/source and
native-verified JS/CSS match +22; both services are Running, public/MagicDNS resolve
and live DNS is connected. Node, addresses, node/signing/trusted keys, profile,
preferences, credentials, resolver, recording settings and inherited installed
components are preserved. History retains the same inode, SQLite 3.54.0, healthy
quick_check and WAL. Traffic count stayed equal; DNS count fell by 43 while the
seven-day retention cutoff and earliest retained observation advanced and new DNS
arrived, consistent with ordinary rolling retention, not an inode replacement.
The ordinary owning-user launcher opened/restored the same native window without
a duplicate. This is Win32 activation and exact installed-asset proof, not a claim
of production DOM debug readiness. Private receipts: D:/Tools/
taild-stage10-validation-20261013/release-22/deployment.json and before/after audits.
R34 has no remaining product blocker or tracked deferral. Broader desktop
Stage 10/B12 remains ACTIVE; later Android/R33 work is unchanged.
Task scratch cleanup passed reviewed transaction
4dafd8a58813f3ed495e9ceda0e0513b: 727812591 bytes removed, ticket applied,
no residual task root. Intentional verification receipts and synthetic captures
remain at the evidence path above; release artifacts remain on GitHub.
Deployment scratch has a separate external cleanup blocker: reviewed transaction
58f99afe402c22b248ad8a03717438c7 removed all 117303862 file bytes, but four empty
directory entries remain under D:/Temp/taild-deploy22-20261016. The helper reported
two leaves locked; nonmutating DELETE-access checks returned Win32 error 5 (Access
denied). Elevated cleanup request 3970cc4c3f144fe8864e5941e2ab73b7 was declined,
with no command launched. Do not retry or bypass that decision. Cleanup is NOT
COMPLETE; retained partial ticket
410a9e46fa8a8577b08c9585ebe4fc983913beb38cf0190cbb8424eac67325c3 can only be
resumed after new user authorization. This residual does not invalidate the
verified deployment; broader Stage 10/B12 remains ACTIVE.
No later implementation stage is opened. GitHub publication is explicitly
authorized after verification; local installation was subsequently authorized
by the explicit "deploy" instruction.

Closure assessment: the existing one-use management transaction remains the
single policy-write path; row actions reuse it without opening a preview.
The editor's former navigation/inline form path is removed. No material
current-scope consolidation or additional tracked deferral is required.

## October 16 required later scope — R33

Current desktop Stage 10 remains the single ACTIVE implementation stage. The
user requests completing the other Android features before adding app/IP traffic
auditing, equal-weight domain estimates and app blocking on either platform.
Android A1–A4 and this deferred extension are planning only, not implementation
activation. Preserve every current Stage 10/B12 acceptance requirement.

Authoritative future scope and acceptance:
[TRAFFIC-AUDIT-AND-BLOCKING-SPECIFICATION.md](TRAFFIC-AUDIT-AND-BLOCKING-SPECIFICATION.md).

| Required tracked deferral / owning later stage | Status | Prerequisites and verification |
| --- | --- | --- |
| F1 — Windows app/IP audit and weighted domain view | NOT STARTED | Existing desktop Stage 10 and Android A1–A4 acceptance satisfied; later implementation authorized. Real source/path -> measured app/IP evidence -> DNS candidates -> equal-weight estimate -> matching drill-down/export with exact once-only counters and unknown coverage. |
| F2 — Android app/IP audit and weighted domain view | NOT STARTED | F1 COMPLETE. Real existing Tailscale packet path -> supported app/UID observation -> IP/counters -> local/provider DNS candidates -> weighted native views/export; version/route/lifecycle and unchanged VPN/DNS verification. |
| F3 — Explicit app traffic blocking on both platforms | NOT STARTED | F1 and F2 COMPLETE. Exact app/scope preview/confirmation -> authorized rule -> real block -> verified state -> unblock/recovery on both platforms, preserving unrelated rules and existing VPN. |

These later criteria do not prevent current Stage 10 or A1–A4 acceptance and
cannot excuse an unmet criterion in them. R33 is incomplete until F1–F3 all pass.
No schedule change, privileged backend, code import, device policy or deployment
is performed or authorized by recording this ledger entry.

## Current desktop Stage 10 evidence

October 16 R32 corrective delivery acceptance COMPLETE within ACTIVE Stage 10.
Normal release **1.105.0+21** at exact source
d2173ff4d91c1c8b0908dbc173fd32b287e25698 passed all eight release jobs in
38932747636. Independent public verification passed pinned Ed25519 envelope,
package/core manifests, all 444 payload members, exact upstream 1.105.0/core pin,
AMD64 executables, SQLite 3.54.0 and exact native-verified JS/CSS. Installer SHA256
586e4d95ba692ae84366572bf0874dbbc91dc4d00c19a1ef2f99b8daa3a3eab3
(117300906 bytes). Broker request 8bccc2b4b6094532a07370deb17ece8e completed
with installer exit 0 and verified +20 to +21 continuity: both services Running,
unchanged node/addresses/signing keys, credentials, preferences and resolver,
public DNS/MagicDNS and live DNS connected. The same history inode remained in
WAL with quick_check=ok, with continued traffic/DNS ingestion. The ordinary
launcher restored the same minimized native window with exit 0 and no duplicate.
An actual installed screenshot confirms Connection boot and an offline device
without a TailDrop badge. The UIA child-tree observer was unavailable and is not
claimed as semantic readiness evidence; native Debug rendering and exact public/
installed assets provide the label/layout proof. Broader B12 remains open.

Final scratch cleanup has an external Windows-permission blocker, not a product
failure. Reviewed transaction 3a4e0401c80ba9c5ac877734dae3877c removed all
776754804 file bytes, but four administrator-owned installer directories and
three containing directory entries remain under the exact task root
D:/Temp/taild-deployment20-20261016. Existing ticket
8a86eb5ee1f7c6d4b2689e7a8cae22c40c02fe7e2618aba16d6e0cbb10c97d3d
is partially applied. Broker request 8c4872fd527d43dabf62f7c579239cf7 awaits
the operator's Accept before retrying that same ticket elevated, without ACL
changes or application/data access. Cleanup is not claimed complete; observe
the original queued request and verify applied state after the decision.

The user clarified that
TailDrop must show only Enabled/Disabled, unknown hidden, without trailing
punctuation; the +20 Offline/Presence unknown badges do not satisfy that intent.
Backend/UI contracts and native rendering now pass: exact Enabled/Disabled
labels, no trailing period, no unknown/offline badge or detail value. The native
Debug-served production bundle main-HRZIBEZP.js passed at 100%/150%, alongside
the held-query navigation, caching and responsive layouts. Focused backend,
frontend contracts, type checks and production Angular/native Debug builds pass.
Signing, public verification and local corrective delivery passed as above.
Previous +20's signed release and continuity passed (run
38928024212; source a6eec4ab629427ab26079a08d011a43121923b97; installer
eea479bbe5b5444d94665d600036444cb988c9e42f1a10b78c31dd758af6aaed).
Both services, resolver, public/MagicDNS, credentials, preferences, identity and
history integrity passed. The old live DNS stream had required one explicit
analytics stop/start to reconnect before installation; final enabled settings
were preserved. The installed UI automation was cancelled when the user clarified
its label expectation; it is not a passing native UI acceptance result.

October 16 R32 original delivery record following the user's "deploy".
The first release run 38927619365 correctly refused signing because one earlier
inventory test expected the superseded generic TailDrop label for unknown
presence. The test now explicitly requires Presence unknown and an unconfirmed
reason; focused inventory/connectivity checks pass. Production code and the
native-verified UI assets were unchanged by that test correction. This historical
delivery gap is resolved by the +20/+21 evidence above; its old TailDrop labels
are superseded by the user's subsequent Enabled/Disabled-only clarification.

October 16 R32 pre-clarification verification record within ACTIVE Stage 10;
TailDrop label acceptance is superseded by the correction above. Startup is
Connection; Overview loads in the background and retains revision/scope-bound
progress and completed results across category navigation. The native held-read
workflow proves responsive Preferences, return without another summary read,
subtab navigation, terminal error recovery, retained-snapshot scope labeling,
exact drill-down/export and graceful close during a held query. The loading
overlay no longer intercepts navigation. Source availability participates in
cache identity; queued scope/source changes finish the original operation before
opening the latest requested snapshot. No timeout, retry or cancellation added.

Offline/unknown presence overrides TailDrop availability claims. Incident/policy
panels use remaining viewport space; Block and Bypass have explicit accessible
red/green labels. Native-served populated geometry passes 100%/150% and 560px,
1440px and 1920px checks: a compact map stays anchored top-right while the left
panel stretches into the remaining width. Independent columns avoid new vertical
holes. Screenshots were inspected; policy controls below the panel remain visible.
Empty policy and searched Recent DNS states also pass at 100%/150%. Validation
fixtures reject production shells before starting collectors; only Debug shells
expose the readiness/CDP hooks used by the native acceptance workflow.

Root-cause evidence: the apparently malformed database was an old Codex MSIX
LocalCache redirection, NOT the installed collector's database. Read-only
elevation verified the actual history identity and quick_check=ok; no recovery or
database replacement was performed. The query scanned full per-IP DNS histories
per traffic fact and decoded wide JSON records unnecessarily for broad totals.
Temporal/endpoint seeks and a guarded covering-index path preserve exact metrics,
protocol-sensitive queries and revision consistency. Profiling also identified
redundant accumulator work, now removed. A read-only consistent snapshot of the
real seven-day history completed all five dashboard queries in 22.025s (21.391s
process CPU), with DNS series in 2.054s and DNS summary in 3.260s. This is measured
snapshot evidence, not an instant-render promise or an apples-to-apples speedup
claim against earlier live/cProfile runs under different load. Native fixture
Preferences during a held read took 95ms/105ms, not a universal laptop SLA.

Focused backend/frontend contracts, production Angular/type checks, frozen owner/
background/setup and self-contained native Release builds pass. Native verified
JS main-7MVNDCCT.js matches the retained production payload. Local verification
artifacts and compact receipts are retained under r32-verification in the existing
stage10 evidence folder; these unsigned changed components are not a public
installer or a signed release. R32 blockers/required deferrals: none. No new
abstraction or independent collection lane was introduced; existing ownership and
rollback contracts remain. Stage 10 stays ACTIVE for broader B12. Installed +19
is unchanged; publication and deployment have not been performed for R32.
Reviewed cleanup transactions 394ec6c59b0d84c6b21a7ee4e072a208 and
725fe122ce6411f09e1259b03f3ab03c are applied with no residuals: 3,022,499,138
bytes of task-owned scratch, including the private read-only database snapshot,
were removed. Compact receipts, synthetic screenshots and the unsigned changed
payload are intentionally retained; the installed database was not touched.

October 16 R31 release acceptance satisfied and verified: normal public release
**1.105.0+19** (windows-v1.105.0+19) at exact source
fb0b9bbe53e0fa080e41495838b82bd9fd4a900d passed all eight jobs of isolated
signing workflow 38902707570, including actual fixture install/upgrade/rollback/
uninstall and fresh-host failed-migration recovery. Independent public download
verification passed pinned Ed25519 envelope/package/core signatures, public
checksums, all 444 payload members, exact source/core/base/sequence, AMD64 primary
executables and SQLite 3.54.0 identity. Installer SHA256:
fddb38a3ccdcb8dd61fdeecf8fe788c9dd22b0db663f78c490e15b8b00f04340
(117294544 bytes). Published JS/CSS exactly match the native-verified assets;
the HTML entry differs only by GitHub Windows checkout CRLF versus local LF.
Obsolete recording controls/message and production debug hooks are absent.
The downloaded public frozen collector independently passed unified recording
on/off, actual READ-only daemon subscription (19 peers), SQLite quick_check=ok
and graceful exit 0 in an isolated history folder. README screenshots show the
new unified preference and live inventory using synthetic data only.
R31 implementation/release/deployment acceptance is COMPLETE. The user's October
16 “deploy” instruction lifted the deployment hold. Broker request
3ec489a4fa25441c9dbbb59c1b2ed646 (ticket 25) completed elevated with installer and
command exit 0. The installed signed package verifies as +19 at the exact source
above. Before/after audits preserve node/profile/IPs, Tailnet Lock signing and
trusted keys, credentials, custom DNS endpoint, raw runtime settings and history
identity. Public DNS and MagicDNS resolve; custom DNS is applied, collection is
collecting and live DNS connected; both services are running. SQLite 3.54.0
quick_check=ok, WAL and the same history file identity are verified. Rolling
retention moved the DNS start forward normally; observed counts grew by 125 DNS
and 13294 traffic records during deployment. Automatic updates are restored to
the original Check=true / Apply=true.

Installed native UIA verifies 19 live peers with TailDrop/presence/OS/details,
the enabled unified preference, no Devices subtab and no per-source switches.
Actual tray callbacks and the ordinary installed launcher restore the same
minimized native window without duplication or a launch error; settings were
not toggled for verification. This is native accessibility/Win32 evidence, not
a physical pointer click or real TailDrop transfer. Private preservation and
installed renderer/activation receipts remain under the existing release-19
verification folder. No new product build/release was needed for deployment.

R31 feature blockers and required deferrals: none. Stage 10 remains ACTIVE for
broader B12. Deployment scratch contains only four empty administrator-owned
directories; reviewed cleanup transaction f6bdcda6df08dbf5563b5a81304030b5 /
ticket 119a07291ad4680c4aa27897d7b250ecdd50286d10e5e0923b6a1e605d62e890
is partially applied (locked/not_empty), with no expendable payload files left.
Preserve that ticket until the exact access/consumer condition resolves; no ACL
reset, forced deletion or service interruption was attempted.

October 16 R31 execution history within the sole ACTIVE Stage 10, already_authorized by the
unified analytics/live inventory request and explicit next-release instruction.
Compact execution: (1) implement the complete single-preference / adaptive-source
/ live enriched Connection workflow, (2) verify its backend/native-rendered
source-state and layout matrix plus migration/rollback compatibility, (3) commit
and publish the next monotonic signed release, independently verify all assets,
then stop before real deployment. No new ACTIVE stage or delegation is opened.
R31 source acceptance verified: single preference with visible denied-write
reversion; compatible legacy opt-in migration/opt-out and late provider binding;
source-aware navigation, query selection and widgets, automatic recovery and
retained history with recording disabled; live enriched peers independent of
recording; metadata whitelist/unknowns; real READ-only daemon inventory (19 peers)
and subscription; native-served 100%/150% and 560px source/layout matrix. The
Connection narrow-table regression was reproduced (792px document at a 560px
viewport) and corrected at the grid item's intrinsic minimum; the verified
document widths are now 545px/550px, with table-local scrolling. Fixture navigation
to live rows measured 195ms/58ms and Preferences 44ms/104ms; these are synthetic
daemon fixture timings, not claims about every real machine. Full backend and
frontend contracts pass; production Angular and native Debug builds pass.
Native assets match current source; main-2HPNK6QJ.js SHA256 is
c5aded2a715a986112751007a55103aae4dc3e79c8de558bef458e17487b4fbf.
Refactoring reconciliation: reuse existing collector/control lanes and compatible
source flags; remove duplicate Devices navigation and per-source UI toggles.
No required consolidation gap or additional infrastructure is introduced.
The source, publication and independent public acceptance requirements described
above were subsequently verified, followed by the explicitly authorized local
deployment recorded in the current reconciliation. Tracked deferrals: none.

October 16 +18 delivery and R29 launcher acceptance: normal public release
windows-v1.105.0+18 at exact source 19b5a4ce348616b98be201011783de843cda7018
passed isolated signing workflow 38878244050 and independent pinned-signature,
checksum, provenance and all-444-member payload verification. Upstream base stays
1.105.0; inherited core stays 4b17755738ec51bb9e94a83e65ef972b8b52260a.
Installer SHA256: 1520acecc0cf3c52465af29c966b668c1e671fb0f0300c9c91ae9bf3448dd2ec.
Administrator request da98fbb012ce4dd28b14395a29768cb5 (ticket 23) completed
with exit 0. Installed source/version and complete package verification pass.
Node/profile, tailnet signing identity, credentials, custom resolver and runtime
settings are unchanged; public DNS, MagicDNS and live Control D collection pass.
Physical history retains inode 23080948093323689, WAL and quick_check=ok;
DNS +31 and traffic +623 are diagnostic deltas, not a monotonic-history guarantee.
The real installed native UI diagnostics verified ordinary TailD.exe reopening
and the actual tray callback each restore the same minimized HWND, launcher
exit 0, no popup and no duplicate native window. No Computer Use was needed;
tracking/settings were not changed. AutoUpdate.Apply was restored to true only
after these checks. The R29 ordinary-launcher advancement blocker below is now
resolved by installed evidence in release-18/installed-activation.json. Broader
B12 remains open and Stage 10 remains the sole ACTIVE stage.

October 16 resumed +17 deployment: request cead897eb27c42db9f596c1237a3a9dc
(ticket 22) completed with installer exit 0. Installed identity/source and full
package verification pass; node, tailnet signing identity, credentials, resolver,
settings and physical history identity are preserved. Public/MagicDNS resolution
and live Control D collection pass; history quick_check=ok, WAL, DNS +85 and
traffic unchanged across the upgrade. AutoUpdate.Apply restored to true after
verification. The native Devices/Activity/TailDrop pages render the corrected
labels and change-only timeline with tracking left off as before.

R29 advancement blocker (internal; Stage 10 remains ACTIVE): normal shortcut
reopening of that minimized native window still raises the packaged startup
popup. Exact source reproduction confirms server_pid opens the analytics pipe
already occupied by the existing window and fails with Windows error 231 before
native singleton handling. Resolve by restoring only the same-owner, exact-shell,
same-instance native window before collector discovery; no new collector, close
notification, retries or timeout. Verify identity rejection, bypass of the occupied
pipe and real frozen minimized-window activation before claiming this path fixed.
The installed +17 VPN/collector is healthy; this is not an activation rollback.

Source correction: the native HWND now publishes/removes its instance identity;
the ordinary launcher checks that property plus exact shell path and owner SID,
keeps the verified process handle through restoration, rechecks the HWND's PID
and returns before collector discovery. Focused regressions cover the previously
failing occupied-pipe path, owner/path/instance rejection and changed PID. Native
Release compilation succeeds against locked dependencies in task-owned scratch.
No startup timer, retries, new service or collection/configuration mutation was
added. Real frozen activation still blocks installed acceptance; the next signed
matching package will receive that check before completion. Broader B12 remains.

October 16 +17 delivery: workflow 38835859897 passed all eight jobs at exact
da9164323bb50ea1d3ca455aa4d55210ab65ba0d. Normal public release windows-v1.105.0+17
is independently downloaded and verified: pinned signatures/checksums, 444 payload
members, core 4b17755738ec51bb9e94a83e65ef972b8b52260a, unchanged upstream 1.105.0,
amd64 and SQLite 3.54.0. Installer digest
31a681200e55751120073bda5f59b5c4c9dadfe7ae519a7c70a626f6d7827f3a.
Dashboard main-I24A73FR.js exactly matches the native-validated SHA256
580f4493e69860955be7d1a2523df633e8050bc9fea25dd5ef739110c1cae017.
Installation request 65019eb7d64449aaab15f55776573f5b (ticket 21) is queued in the
existing broker; observe the original managed request, do not relaunch. Local
installation remains +16 until actual approval/execution and installed checks pass.
Automatic promotion is temporarily paused to avoid the known overlap; restore the
original enabled setting only after the controlled upgrade is verified. This is
an external approval dependency for delivery, not completed installed acceptance.
R30 verification scratch cleanup is complete (525,725,356 bytes); +16 extraction
cleanup removed 273,042,485 bytes, with administrator-owned empty installer
directories pending the same reviewed ticket under the queued administrative action.

October 16 delivery and presence-semantics correction: +16 is published from
cd369cccac7d241d64ea0f5bc93b0fb598373540 (workflow 38832561398, all jobs successful)
and installed in place (installer exit 0). Independent public verification covers
444 members, pinned envelope/package/core signatures, source/core/upstream and
amd64. Installer digest e1fbed8ff7f5207c74ff03f510317c2963f6db82f911785382e52f7100ed4eaa.
Installed node/signer/preferences/credentials/custom resolver, public DNS and
MagicDNS pass; both services run. Existing history identity is unchanged and
quick_check=ok. DNS counts decreased while traffic grew; rolling seven-day expiry
and complete source-range reconciliation invalidate a monotonic-count assertion;
individual expired/reconciled rows were not captured in the baseline. No reset.
Automatic updates restored to their original enabled setting. The actual installed
tray callback restores the same minimized native window without a duplicate or
popup; Devices renders 19 peers. The UIA observer's exact-name assumptions did not
match Chromium's accessible status/cell text and were cancelled, not accepted as
product failures or completed Activity/TailDrop acceptance.

Stage 10 remains the sole ACTIVE stage. R30 presence correction verified in source:
LastSeen passes through the existing store/read/native view; online and unavailable
states are explicit. Starting snapshots are filtered before LIMIT by default,
with an explicit inclusion control. Offline repetition, real reported changes,
Go zero/malformed timestamps, legacy records and crowded baseline windows pass
focused regressions. Native-served 100%/150% acceptance covers initial empty
timeline, opt-in snapshots, simulated transition, Last online labels, transfers,
keyboard, 560px layout and real READ-only daemon observation of 19 peers. No
page errors; private receipt presence-semantics-20261016/activity.json. TypeScript,
production Angular and native builds pass. Runtime checks passed except a single
host connection-abort in unchanged negative-HTTP coverage; isolated reproduction
then passed, with no timeout/retry workaround or production change. README gallery
is refreshed with synthetic data only. Refactoring assessment: existing protocol,
snapshot store, query and widgets suffice; no new infrastructure or deferral.
Corrected release/public download/installed acceptance remain pending and block
delivery; broader B12 remains unchanged.

Original correction blocker (resolved in source): snapshot
timestamps and starting offline states are presented as activity, and LastSeen is
not carried through. Internal; resolve the complete collector/store/read/UI
semantics correction and verify native populated/empty states before closing this
increment. No extra stage, generalized abstraction or required deferral. Existing
B12 remains unchanged. Public +16 remains the recoverable installed release while
the correction is implemented; do not claim the semantics fix already deployed.

October 16 R29/R30 implementation and verification reconciliation. Stage 10 is
still the sole ACTIVE stage; broader B12 delivery/updater acceptance is unchanged.
Authorization: the October 16 "lets deploy" instruction resumes delivery after
the verified implementation stop. Publish the normal signed Windows release and
upgrade this laptop in place, preserving identity, settings, history and rollback.
Independent public verification and actual installed acceptance remain pending;
no Android/provider mutation or additional ACTIVE stage is authorized.

| Requirement | Satisfied acceptance and evidence |
|---|---|
| R29 activation | Explicit UTF-8 overlay and real native minimized-window regression; fixed source passes and corrupted title fails, preserved same-owner/path and serialized launch contracts. Committed/pushed in a556f9d; installed +15 is unchanged. |
| R29 geometry/source attribution | B37 resolved: independent flowing body columns remove the measured 241px map grid hole; bandwidth natural height is 414px rather than stretched 532px at 100%, with 16px bottom padding. Eight populated/empty native layouts cover 100%/150% and actual 560 CSS pixels. Empty chart text is anchored to its plot. README and TAILSCALE-ACTIVITY.md separate Tailscale metadata, GlassWire bytes and Control D decisions/geography. |
| R30 observe/store/render | B38 resolved in source: opt-in independent READ-only IPN subscription -> whitelisted durable history -> native Devices/Activity/TailDrop views. Real daemon/native and frozen no-console validation each see 19 visible peers; private SQLite quick-check passes and shutdown exits 0. No real file transfer is claimed. |
| R30 semantics/privacy | Protocol fixtures verify baseline/change/gap/profile isolation; explicit transfer outcomes, disappearance unknown, null versus empty, duplicate/restart, path/key/URL exclusion, malformed fields, UTC offsets/nanoseconds, retention and deletion replay suppression. Activity notifications do not scan other sources' traffic/application rows. |
| R30 lifecycle/query | Pending native pipe IO cancellation settles before exit. Unrelated source settings do not restart activity. Queries pin SQLite revision before their server-side cutoff, preventing concurrent latest-state updates from erasing a live view. The lost-subscription interval is diagnostic scheduling, not operation cancellation. |
| R30 UI/QA | Two sequential independent QA reviews found malformed ExitNodeStatus, hidden mutation errors, mislabeled source health and premature draft search. All are corrected and covered by affected verification. Native 100%/150% checks cover actual 560 CSS pixels, keyboard refresh, failed-action explanation/checkbox reconciliation, applied search, source identity and deletion. |

Evidence retained privately in
`D:/Tools/taild-stage10-validation-20261013/activity-r30-20261016/`:
`activity.json`, `layout.json`, `frozen-activity.json`. The complete backend
contract run passed before the final bounded timestamp/query corrections;
affected activity and full runtime tests were rerun afterwards and pass. Frontend
contracts, strict TypeScript/production Angular and native builds pass. Native
screenshots/provenance are refreshed using synthetic data only.

Current verified runtime SHA256 is
4023da671c2446cf54799df0a506d68ac5ff71e23ffc14d3853ef30ad0ebefc4;
activity reader SHA256 is
fb9eeb17a91d4cae63e6bacf1e06711b81510a6565afdc17112e964817212e9d.
The frozen verification executable is a local, unsigned, non-distributed build;
its +16 resource is not a tag or release. The public release remains +15.
No new required deferral remains in R29/R30. Refactoring assessment: existing
writer/private snapshots, fixed IPC lane and widgets are reused; no new daemon,
database, scheduler, general provider layer or timeout fallback was introduced.
The implementation endpoint is verified commit/sync and artifact cleanup,
then the explicit stop before release/deployment. B12 is not declared complete.

Original R29 diagnosis/execution record, superseded by the reconciliation above:

October 16 R29 ACTIVE within the sole ACTIVE Stage 10. B36 resolved in source:
+15's generated overlay hash 8f38d6c7489d5b64f9954fd78518c08180e4bc33f13812d90346f28fc91c0088
matches the exact CP1252 decode / UTF-8 CRLF emission. UTF-8 input is now explicit
for every local Go overlay. The regression fails under simulated Windows ANSI
decoding before the change and passes after it; exact inherited-core integration
also passes. Native Windows EnumWindows identity/minimize/restore regression
passes against the fixed generated overlay and fails against the corrupted title.
Serialized/rapid-launch and foreground-denial contracts pass. No test targets the
installed GUI after the owner's leave-for-today instruction; +15 remains installed
and is NOT claimed fixed locally. The only refactoring extracts the existing
restore operation for direct native regression; no new service/IPC/fallback.
The user now authorizes Tailscale activity trackers after this popup correction,
and requires stopping before final deployment. Record R30 before implementation.

Original B36 diagnosis: +15's
generated tray overlay matches CP1252/CRLF transformation of UTF-8 source; the
wrong window title launches a second process into the busy collector pipe.
Explicit UTF-8 and native same-window activation are verified as above; the
right-click handler is unchanged. B37 (internal): inspect and correct
bandwidth card geometry and map-related grid holes, then verify the complete
native-served layout at required sizes/states. Both block R29 acceptance; no
deferrals or new stage. Sequence: close activation defect first, then layout and
source documentation, integrated verification/reconciliation, commit/sync. No
new release/deployment authority is inferred; broader B12 remains open.

October 16 R28 +15 delivery verified under the owner's "install it" authorization.
Stage 10 remains the sole ACTIVE stage for broader B12. Workflow 38820000299
passed every gate at exact source 0e55ab92258e10fcd079bde2606a8c7eb1c44c07.
Independent public verification confirmed the exact latest normal tag, pinned
Ed25519 envelope/package/core signatures, checksums, all 444 payload members,
amd64, upstream 1.105.0, SQLite 3.54.0 and matching screenshot/interface hashes.
Installer SHA256: 5f33db57858eaffbbb54b8a5b5a447522f9fe7a8bb4a5996bf9454c79d875d0f.
Broker d2346bd1e57e4607bb8d908f32df55a6 exited 0. Before/after checks in the
installed elevated owner's context preserve node, signer, credentials, resolver,
settings and history identity; quick_check=ok, DNS facts 33,249 -> 33,331, traffic
facts retained at 570,235. Both services, public DNS and MagicDNS pass. No reset
or provider writes. The existing standard/elevated file-view discrepancy remains
an explicit limitation; these counts describe the audited owner context only.
Installed authenticated lanes verify explicit fresh policy reload (4245.94ms)
and identical same-scope cached policy (3.78ms); timings are IPC host elapsed,
not pixel latency. The installed Release UIA snapshot verifies the cached notice,
100 rendered DNS decision rows and the labelled 37px refresh target. The initial
full-tree diagnostic was invalidated by periodic row replacement; targeted UIA
selectors provide the bounded renderer evidence instead. No installed keyboard
search or full navigation-flow claim is made; unchanged native source validation
at 100%/150% remains recorded below. Receipts: private release-15 directory.

Delivery exposed an existing updater/manual-install collision: a daemon-launched
second +15 installer stopped the collector during GUI validation. Its stale GUI
was closed normally; that installer then exited, and normal launch plus current
policy/recent/UI checks passed. B12 retains the internal updater serialization/
revalidation acceptance gap: updater dispatch snapshots the installed sequence
before download and does not revalidate it before graceful stop when a manual
installation intervenes. Resolve against exact release/process evidence and
verify overlapping manual/automatic promotion without redundant stop/install.
Do not claim this collision fixed, all updater scenarios complete, or the entire
Stage 10 closed. B35 remains satisfied; no new implementation stage or deferral.
Final readback after that installer exited re-verifies every installed payload
hash, node/signer, preferences, credentials, runtime settings, applied resolver,
public DNS/MagicDNS and the current standard-owner history quick_check=ok.
The GUI's persistent analytics pipe is deliberately single-client; an additional
diagnostic connection returned busy and was replaced by the runtime-status
snapshot rather than altering IPC ownership. No additional installed IPC claim.
Reviewed cleanup removed 272,990,253 bytes of extraction/verification scratch
and 26,712 bytes of diagnostic bytecode. Four empty directory entries remain
under the +15 installer-temp root (including its ancestors): two locked and two
not-empty ancestors. The ticket was revoked; no ACL repair or alternate deletion
method. Public installer, rollback/forensic material and receipts remain retained.

October 16 R28 verified: Stage 10 remains the sole **ACTIVE** stage for B12;
B35 is resolved. Collector-local browsing reuse is scoped to the exact provider,
endpoint and READ credential fingerprint. Explicit reload, changed credentials/
scope and failed fresh reads cannot reuse old state. Deep-copy isolation and
unconditional fresh Preview/Apply/readback guards pass focused regressions.
Real READ-only validation: initial 13 provider requests / 4456.85ms; revisit zero
provider requests / 8.42ms with identical policy fingerprint. These are source-side
host measurements, not installed GUI/pixel timings; no provider policy was changed.
Actual native-served assets verify category revisit, explicit reload, keyboard
refresh, 36px labelled icon targets, 100%/150% app zoom and true 560 CSS-pixel
layout. All eight publication-safe synthetic screenshots were visually inspected;
README links, image/asset hashes and public +14/source-only distinction verified.
Native guarded incident writes (isolated fixtures only), conflict rejection,
failed-endpoint clearing, coalesced search and held-policy/analytics independence
pass. The old incident diagnostic waited for removed button text; its predicate
now observes aria-busy. The 150% capture diagnostic now converts host pixels to
the specified CSS viewport rather than testing below the 560px minimum.
Frontend tests/typecheck/production bundle and isolated locked native Debug build
pass. Existing manager remains the sole cache owner: no new cache framework,
service, TTL, retry, persistent data or necessary consolidation. Other icon
candidates are recommendations, not required deferrals. Receipts are under
D:/Tools/taild-stage10-validation-20261013/policy-readme-r28. Installed +14 remains
unchanged; this correction authorizes commit/sync, not a new release/deployment.

October 16 R26/R27 corrective delivery verified: Stage 10 remains **ACTIVE** only
for the existing broader B12 rollout/updater obligations; B32 and B34 are resolved.
Public +14 (workflow 38812388916, source
55cad833438915391c575a3653abc3a775bd9c1b) passed every signing/installer gate.
Independent public verification checked the exact tag, latest/non-draft release,
Ed25519 envelope/package/core identity, checksums, all 444 payload members,
amd64 provenance, unchanged upstream 1.105.0, SQLite 3.54.0 archive/DLL identity,
R26 assets and absent Release debug hooks. Installer SHA256:
363d2f8871b16e1a3d912ccb46c91f2ab8877f992b7a3557863ed65d14b5b3ad.
Broker ba6509c15a69433aa874b3e2cca6f6e0 exited 0; installed manifest matches +14
and the exact source. Node/signing keys, credentials, configuration, resolver,
public DNS and MagicDNS remain verified. No Android/provider-policy changes.

The authorized test-history reset retained settings and cleared derived import
cursors. Standard-user file inspections subsequently differed from the installed
elevated owner's view; they are NOT accepted as proof of that owner's live data.
Read-only audit in the actual owner's context (broker
5324a1ad67a345899f7fff6b0bb3b2fd exit0) verifies SQLite 3.54.0, quick_check=ok,
6,808 DNS observations, 108,991 traffic facts and the unique real DoH query.
The authenticated recent lane independently returns that query. File-view
differences and original corruption attribution remain unproven; no causal claim.
Installed Release UIA verifies the real query, loaded policy, category navigation
and Custom Override Applied. Normal keyboard search was needed because UIA
SetValue did not reliably deliver the renderer input event. Probe host timing
includes harness interaction and is NOT a GUI latency benchmark. A late screenshot
was occluded by another app and excluded; the resolver capture is valid. Controlled
native R26 loading animation/independent queues/100% and 150% evidence remains
applicable to unchanged signed assets. Receipts: private release-14 directory.
The original 3.4 GB forensic snapshot remains hash-verified on D:. Historical
corruption is not claimed conclusively fixed by the dependency update. B12 unchanged;
no new stage, blocker workaround, required deferral or extra service.
Reviewed cleanup removed retired test datasets and expendable replay/capture output;
the forensic snapshot, public installer and verification receipts remain intentional
outputs. Empty Inno scratch directories remain under release12/release13/release14
Temp roots. +14's exact ticket still reports a locked empty `{app}` directory even
after elevated apply; it was revoked without ACL changes or another deletion method.
This operational residual does not affect installed product acceptance.

October 16 R27 recurrent-history investigation: Stage 10 remains the single
**ACTIVE** stage. +13 is published and installed (workflow 38805532580, exact
source a419b036e4c5d0cb5eee403e5a6d04f695c8338e; public verification and broker
f4d54cc353bb45e28d0cee2fdb1b8c63 exit0). B34 (internal acceptance blocker): the
fresh test database subsequently fails integrity again (DNS root 13 points to an
invalid page). Official hash-verified SQLite 3.54 independently rejects it, so
this is not just an old-reader false alarm. +13 installed acceptance is NOT passed.
Analytics collection is paused again; VPN, identity and resolver are unchanged.
Both the developer Python and frozen package contain SQLite 3.50.4. SQLite's
primary WAL advisory identifies that version as affected by its fixed WAL-reset
corruption race. This is a candidate explanation, not a proven causal attribution
for these particular files. Remove that confirmed unsafe runtime dependency,
then compare complete cold ingestion/reopen integrity under the patched runtime
before any further history reset/release claim. The owner has authorized reloading
testing observations; retain configuration/credentials and the original recovery
snapshot. B32 remains open for installed UI/data verification; B12 unchanged.
R27 source integration now pins official SQLite 3.54.0 (archive SHA3-256
f5fb500c73a3afd89976386bb8e4fdc8b5b65c052e187fb1ada1f5de034cd45b;
DLL SHA256 5ca6a16bdd2c5a5037b1e3a942d9ac1c66efe2def902b202d44774680a8a4656),
stages it before package inventory/signing and includes its runtime notice.
Frozen history/source opens reject a different runtime before database access.
Backend contracts pass under the patched ABI; actual Windows staging verifies the
official DLL. Real isolated cold acquisition imported 69,105 traffic and 980 DNS
facts with live-probe observation and two concurrent read-only consumers, then
passed graceful shutdown/reopen integrity. This proves one complete resource-
bounded acquisition pass, NOT complete seven-day backfill or the historical cause.
The initial probe correctly reported GlassWire unavailable because the paused
installed owner retained its exclusive reader pipe; it was gracefully stopped
before the sole-owner probe, rather than weakening IPC ownership.
The private replay now passes close/reopen integrity at 2,154,967,040 database
bytes (above the observed failure volume), with representative stored inputs,
synthetic scopes, concurrent physically read-only snapshots and no further provider
requests. Legacy 3.50.4 -> 3.54.0 opening also preserves exact 64-bit counters and
integrity. These are runtime/data verification, not proof of the historical race
or production GUI presentation timing. Remaining B34 gates: frozen package/
installer verification, then authorized fresh test-history and installed source/UI
acceptance. Evidence: release-13/sqlite-fixed-{live,volume}.json and
sqlite-legacy-abi.json. No new global runtime, additional service, retry, timeout
or deferral. R26 loading and equal-icon changes remain unchanged.

October 15 R26 incident loading/icon correction: Stage 10 is the single **ACTIVE**
stage again. The owner explicitly accepts reloading the corrupt testing database;
B33 is resolved by the verified replacement below.
B32 (internal advancement blocker) has its source/native workflow verified;
signed delivery and installed acceptance remain pending. Root cause was the shared
analytics/policy queue plus snapshot-gated Recent DNS template (live local read
33.47ms/81 rows versus READ policy 4150.22ms). Fixed authenticated operation lanes
within the existing collector now keep recent observations, device controls, policy
and analytics independent, preserving fixed allowlists and exact request draining.
Real native-served UI verifies rows/search before held policy/analytics release,
visible centered animation, policy-failure independence, guarded incident writes,
coalesced search, category navigation, 560px layout and native 150% zoom. All category
icons measure 22px in 40px targets with equal 9px margins. Backend contracts,
frontend tests/typecheck, Angular production and native Debug/Release pass; Release
CDP/validation hooks are absent. Closure assessment found no required consolidation:
transport reuse remains in existing owners, with no new service/retry/timeout/RPC.
Live account-bound read is physically read-only (31.6ms); no provider mutation.
Evidence: D:/Tools/taild-stage10-validation-20261013/incident-r26.
B33 resolved (authorized test-history replacement): pre-install
history integrity failed: DNS table root 13, page 811782, cell 356, rowid 232587 out
of order; a subsequent DNS source scan reports SQLITE_CORRUPT. This is not an index
that can simply be rebuilt. Installed +12 payload, node/signer, custom resolver,
public DNS and MagicDNS checks pass up to this failed history gate. Do not replace,
delete or silently recreate history. A consistent original SQLite backup is retained
at D:/Tools/taild-stage10-validation-20261013/release-13/history-before-recovery.sqlite3
(3,410,407,424 bytes; SHA256 4c72296ef0a29d8afc0aec91a114044ce0f914e66d9d45187b0b5705cfd638b6).
The owner explicitly authorized reloading testing observations. The old collector
exited gracefully; original files remain under the private history directory's
corrupt-before-r26-20261015 folder, and the consistent D: snapshot stays intact.
The new database started with zero facts, passes quick_check/WAL checks, retains
7-day retention and unchanged runtime/provider configuration. Collection resumed;
live Control D is connected. A unique real DoH query was independently found in
the actual account-bound recent read (no synthetic history/provider-policy write).
Node/signer, credentials, custom resolver, public DNS and MagicDNS pre-install
verification all pass. The cause of the old on-disk corruption is not established;
this authorized test-data replacement is not claimed as a corruption-cause fix.
No new release or installation has occurred yet. Product changes 01275799d002a11f4e4a2719e6d3a7df20c8626a
are synchronized to main with GitHub focused checks passing (38803207922).
The authorized old-observation exception is recorded in R26; remaining installed
preservation/delivery acceptance belongs to B32. No later stage or tracked
deferral. B31 +12 publication/installation succeeded (workflow 38797175559, source
42264219e0180450948d6fe2c696639aa8097df8; independently verified public payload,
broker c463d9ba095d438d9a539380a9302527 exit0). B12 unchanged.

October 15 R25 delivery: Stage 10 remains the single **ACTIVE** stage. The owner
explicitly authorizes signed release and local in-place deployment of verified
`b45aeb6` product changes. B31 (internal advancement blocker): publication, independent
download verification and installed acceptance remain pending. Resolve through the
repository's isolated signing/installer workflow, preserving node/signer, resolver,
credentials, history and rollback payload. No new feature or Android deployment.
B12 remains open; this bounded delivery does not close overall Stage 10.

October 15 R25 local-control correction: Stage 10 remains the single **ACTIVE**
stage. R25 is **COMPLETE**, B30 resolved. Two sequential gpt-6.1-sol Low QA reviews
identified the shared native/pipe queue, analytics loading/inert state, sequential
CLI GETs and resolver/profile validation defects. Main integrated fixed local-only
owner-authenticated transport within the existing collector, separate admission,
parallel fixed GETs, honest DNS labels and one About heading. No new process,
service, generic RPC, automatic retry or timeout control flow.
Actual native-served assets pass local reads and preference edits before a held
analytics query is released; original query/receipts drain. Native and renderer
admission remain 4 analytics / 2 local; wrong-owner/general commands are refused;
collector close joins an in-flight local read. Malformed/mixed-profile responses,
operational-state revisions and invalid analytics dates pass regression checks.
Desktop and 560px layouts plus native 150% app-local zoom pass; screenshots were
inspected. Local tab switches make zero extra daemon reads (30.20/42.63ms host
action-to-ready at 100/150%; synthetic daemon boundary, not physical pixel latency).
Real installed-daemon read completes in 391.10ms; no metric aggregation is involved.
Backend discovery's only failures were the omitted package-fixture environment;
all affected modules passed after setting the registered task-owned output root.
Frontend tests/typecheck, Angular production and native Debug/Release builds pass;
Release assembly has no validation/debug hooks. Closure review found no required
consolidation: fixed operations and lifecycle stay with their existing owners.
The owner's subsequent correction explicitly required the Windows override.
Current READ account inventory verifies endpoint `1ck0taaf0tt` and its profile;
direct DoH succeeds. Profile-pinned local-DNS edit now reads back Configured/Applied
true at `https://dns.controld.com/1ck0taaf0tt`; public DNS and MagicDNS both pass.
Tailnet DNS stays enabled, profile unchanged; no provider-policy/tailnet writes.
Evidence: D:/Tools/taild-stage10-validation-20261013/local-controls-r25.
No new binary release/deployment or tracked deferral. Installed version remains
1.105.0+11; only the explicitly requested resolver setting changed live. B12 remains
open and prevents claiming overall Stage 10/project completion.

October 15 R22–R24 delivery: Stage 10 remains the single **ACTIVE** stage.
The owner explicitly authorized release and local deployment after reconciliation.
R22–R24 source/native acceptance and this bounded delivery are **COMPLETE**.
Normal release **1.105.0+11**, source `d12a13f3fc006ba70ecaa3088dcaaca2377811e8`,
passed workflow `38787061471`, including isolated installer lifecycle and failed-
migration recovery. Independent public download verified pinned Ed25519 envelope,
package and core signatures, checksums, exact tag/source/core/upstream identity,
443 payload members, amd64 executables and the new navigation/About assets.
Installer SHA-256: `58ba8aad0169c2642be7f22e44e8629ca58dacdc5edfff42995e01c6c7ccc8ab`.
The original broker request `40f7f74705b24540b47d16d5fa4e525c` completed elevated
with installer exit 0. Installed payload, node/addresses/signer, DNS/context,
updater choice, preserved official GUI/wintun, public DNS and MagicDNS pass the
physical-profile before/after comparison. Source settings and both credentials
remain; the actual collector is collecting with live DNS connected. The read-only
history quick_check and WAL assertions passed before the observer encountered a
stale pre-restart PID; a separate fresh health check confirms the current process.
Installed hook-free Release UIA controls verify category exclusivity, all five
preferences, resolver read, live recent DNS, policy tabs, ready analytics metrics
and bottom-left About/version. The observer needed ExpandCollapse semantics for
ARIA-expanded buttons and interactive-control readiness instead of a UIA-omitted
panel wrapper; the invalid wrapper wait was explicitly cancelled, not counted as
a pass. No product workaround or live network/policy write was introduced.
Evidence/recovery payload: D:/Tools/taild-stage10-validation-20261013/release-11.
The previous verified release/recovery payload remains available.
Task staging/bytecode were removed with reviewed exact-file cleanup. The helper
attempted `C:/Users/darka/AppData/Local/Temp/is-B5ST4RS3SB.tmp` and its `{app}`
child, reporting both locked; they contain no files. ACL inspection confirms
owner-user RX versus Administrators/SYSTEM full control. Preserve these empty
installer-owned directories rather than changing ACLs or requesting another
administrator action for 0 B; the partial ticket was explicitly revoked.
No additional feature, device deployment or production policy mutation. B12's
broader lifecycle/updater reconciliation is not closed by this bounded delivery.

October 15 R24 category navigation/control migration: Stage 10 is the single
**ACTIVE** stage. Scope already_authorized includes category-exclusive tabs,
Tailscale main/preferences/resolver controls and persistent bottom-left About.
R24 is **COMPLETE** and B29 resolved. Persistent category roots expose only their
own pages; Control D defaults to Recent DNS and preserves selected-domain edits
when switching to Profile policy. Tailscale Connection, Preferences and DNS
resolver use fixed owning-user CLI/LocalAPI operations, with autosave, policy
locks, stale-state refusal, explicit disconnect/reset confirmation and readback.
Exit-node advertisement preserves existing subnet routes. About replaces READ
at bottom-left and shows version/provenance/attribution with fixed product links.
Native-served production assets pass integrated isolated-daemon workflows,
keyboard/focus checks, 560px layouts and 100%/150% app-local zoom; screenshots
were inspected. Real installed-daemon read-only compatibility passes; no live
settings were changed. Backend/frontend, packaged-entrypoint and desktop contracts,
Angular production and native Debug builds pass. No new core pin, service, shell
RPC, elevation, credentials or mutation retry. The inherited prefs API has no
atomic profile CAS; the documented preflight/readback limitation remains explicit.
Evidence: D:/Tools/taild-stage10-validation-20261013/categories-r24.
No later stage, tracked deferral, release or deployment. B12 unchanged.

October 15 R23 incident-first page: Stage 10 remains the single **ACTIVE** stage.
Scope is already_authorized: compact context -> recent DNS -> guarded policy
actions/editor. R23 is **COMPLETE** and B28 resolved: native-served DOM/screenshot
evidence puts recent resolutions before the policy tabs/editor. Shared-profile
details expand from the compact context; all affected endpoints remain visible
in mandatory action previews. A stored blocked resolution showed its filter/list
and separate category, and its Allow action used the guarded preview/confirmation
and read-back path. Direct rule edits, all four tabs, stale binding/shared-profile
conflicts, unsupported-rule refusal and search coalescing passed against isolated
provider fixtures. Fresh Angular/native builds and frontend contracts pass.
Integrated R22 native navigation/marks, 560px layouts and app-local 150% zoom pass.
Evidence: D:/Tools/taild-stage10-validation-20261013/incident-first-r23, with
credential-free receipts and synthetic captures. No production provider mutation.
Closure review found no required consolidation; existing behavior was reordered,
not replaced with a separate editor or collection implementation.
No new collection, permissions or deployment scope. No tracked deferrals.

October 15 R22 branding: Stage 10 remains the single **ACTIVE** stage.
Scope is already_authorized: Control D navigation/header/source branding and
Tailscale artwork replacing TD marks, preserving TailD identity and behavior.
R22 is **COMPLETE** and B27 resolved: the real native-served production Angular
assets show Control D's bundled four-petal artwork in navigation, section/panel
headings, source banners and DNS geography; Tailscale's nine-dot mark replaces TD
in the rail and product headings. TailD/fork identity and existing behavior remain.
All six navigation destinations and four profile tabs pass via actual controls.
Desktop, 560 CSS-pixel width and native 150% app-local zoom pass with no page
overflow or clipped artwork; active provider icon contrast is 6.03:1. Screenshots
were inspected. No remote assets, credentials, provider writes or native CSP
changes. Fresh frontend contracts, production Angular and native Debug builds pass.
The test harness required parent-directory creation, omission of an unsupported
100% debug flag and subpixel-aware geometry assertions; no production workaround.
Evidence: D:/Tools/taild-stage10-validation-20261013/branding-r22/branding.json
and focused synthetic captures. Shared mark rendering serves the current repeated
use cases; closure review found no required consolidation or new abstraction.
Only R22 acceptance/commit/sync is in this bounded change; no release/deployment.
No tracked deferrals. Existing Stage 10 B12 remains unchanged.

October 15 incident management: Stage 10 remains the single **ACTIVE** stage.
R19–R21 and publication/deployment are already_authorized. Execution: integrate
endpoint-scoped management/live-history and map correction; verify real provider
and native UI workflows; run sequential bounded QA; publish, independently verify
and install the complete update.

B26 resolved: R19–R21 source, real-boundary/native acceptance, public release and
installed-owner validation are verified. This bounded update is **COMPLETE**;
overall Stage 10 remains ACTIVE for its pre-existing B12 scope.
Real READ association and all required Write actions/readback passed on an
unassigned task-created profile, whose deletion and unchanged production policy
were verified. Actual SSE -> SQLite -> typed query passed; an independent owning
collector persisted a real event without any window and drained pause/shutdown.
Historical acquisition was isolated in that lifecycle probe, not claimed as real
CSV evidence; real SQLite overlap/duplicate/suppression regressions pass.

Three sequential same-model Low QA reviews found binding/readback uncertainty,
comment verification, malformed SSE/cancellation and stale UI/action-coercion /
contrast issues. Their fixes have focused regression and actual native served-UI
evidence: confirmed actions, shared-scope rejection, failed binding clears actions,
latest-search coalescing with Follow off, refusal to silently convert Spoof rules,
blocking filter/category details, 7.18:1 active-tab contrast and 850/560px layouts.
The map card computes align-self:start and content height 464px, not row stretch.
Credential-free receipts: D:/Tools/taild-stage10-validation-20261013/management-10.
Fresh backend suite passes after supplying its required owned fixture-output
environment (the first invocation lacked that environment, not a code defect).
Angular production and native Debug builds and frontend contracts pass.
No production policy, installed binding or Android device was changed. Existing B12 is unchanged.
Hosted Linux checks exposed test-isolation gaps: management tests mocked vault
reads but not Windows-only construction, and portable CSV scheduling tests could
start the newly added real SSE transport. The fixtures now isolate those external
boundaries; production owner guards and the separate real SSE acceptance are
unchanged. Packaging now includes and tests notice coverage for every pinned
network-runtime distribution, including vendored notices.
Tracked deferrals: none. No later stage is ACTIVE.

R19–R21 publication checkpoint: normal release **1.105.0+10**, exact source
`6a1f5edb214a6339785f1a45b11c0c64bfaef1ef`, workflow `38766189258`, all jobs
successful including isolated install/upgrade/rollback/uninstall. Independent
public download verified the unchanged upstream base, +10 sequence, exact tag /
source/core provenance, Ed25519 signatures and pinned key, installer SHA-256
`dd9a62417ae23eeb116bb6a83e1f0eba2e6f832aec8add4fa7e76d3063ca61cc`,
443 payload members, amd64 primary binaries, runtime notices and matching served
frontend assets (HTML differs only by line endings). The downloaded frozen
runtime also received real SSE, loaded live management policy, and exited cleanly
without a window or provider writes. The original broker action
`9c853b0884d54a98be1b74e266a397e7` completed elevated with installer exit 0.
Installed +10 matches the signed payload. Both services run; authenticated node,
addresses, tailnet-lock signer, DNS preferences, official GUI/wintun components,
public DNS and MagicDNS continuity passed the captured before/after comparison.
The actual installed Release window loaded live policy and all four management
sections with enabled incident controls through UIA, without debug hooks or
production policy writes. The collector reports live DNS connected; separate
READ/Write credentials remain present and authenticate to the same account.
The initial UIA probe's Windows PowerShell Unicode-title decoding and transient
UIA-node failures were probe defects, corrected without an application patch.
Deployment evidence: management-10/live-update/after-10.json, installed-ui.json,
provider.json and frozen.json beneath the durable validation directory above.
Cleanup uses reviewed exact-file tickets, preserving published/recovery evidence.
The installer left only two empty directories at
`C:/Users/darka/AppData/Local/Temp/is-CVAGSD4X3E.tmp` and its `{app}` child.
The helper attempted removal and reported both locked; `icacls` independently
shows the owner-user has RX only while Administrators/SYSTEM have full control.
No files remain there. The uncompleted ticket was revoked, not falsely reported
as applied; no ACL change or extra administrator action was introduced for 0 B.

## Current correction — 2026-10-15

October 15 credential setup (R14b, already_authorized): Stage 10 remains the single
ACTIVE stage. The owner confirmed creation of a separate account-wide Write token
named `TailD Management`, with no IP restriction, and registration alongside READ.
Scope: explicit Write vault target/CLI input -> provider token creation -> secure
local registration -> read-back and read-only provider authentication, preserving
READ and existing collector behavior -> focused verification and commit/sync.
B25 resolved: provider UI confirms `TailD Management`, Write, no IP restriction.
Distinct `Darkaxt/TailD/ControlD/WriteToken/v1` vault registration completed through
the single-use loopback form, authenticated to the existing READ account, passed
native read-back and preserved the exact READ credential. Both entries are
configured; existing collectors retain READ by default. The form was closed and
its original supervised process exited 0, releasing its listener. No clipboard,
plaintext file, token argument/output, startup entry or profile-policy write was
used. GET `/token` is denied (403) to API credentials, including Write; this is
not bypassed and is not a failure of `/users` authentication. The provider UI,
not a speculative API mutation probe, establishes the created permission.
Focused credential, real HTTP origin/Host/capability/no-echo and Control D READ
regressions pass. Refactoring assessment: one existing vault implementation serves
both explicit entries; the one-use entry helper exists only for the authorized
secret transfer, without a persistent server or general automation framework.
No remaining acceptance gap or tracked deferral for this bounded setup. Existing
B12 and overall Stage 10 remain open; no management UI, live-stream integration,
new release or application deployment is claimed by credential registration.

Stage 10 is the single **ACTIVE** stage. R15d is already_authorized by the user's
instruction to implement the diagnosed fixes, accelerate Applications and perform
QA analyses, plus the README showcase request. Existing B12 remains; no later
stage or delivery is opened.
Compact execution: correct revision-local coverage and independent metric paths
-> integrate DNS-geography/outcome widgets and drill-down -> bounded sequential
QA, complete native/real-history verification -> reconciliation and commit.

B18 resolved (R15c/R15d): revision-local coverage and covering-index narrow hash
reduction preserve canonical totals and ordering. Physical-profile read-only
snapshot revision 15277: 1,938,833 traffic records, 121 application groups and
117,328,977,275 bytes independently reconciled. Seven-day Applications: 9.77s;
complete Overview query batch: 28.66s, DNS results earlier at 6.35/9.81s. These
are query timings on this machine, not universal native presentation guarantees.
B19 resolved (R11/R15d): documented action mapping, independent DNS answer-country/
ASN metrics and explicit inferred-byte mode pass canonical SQL comparisons and
actual native country/outcome drill-down exports. Unknowns remain unknown.
B20 resolved (R14/R15d): Refresh acknowledges acquisition without holding the
serialized bridge until source exit. Native overflow receives explicit
backpressure; four held requests settle, and Pause/actual window Close succeed
before a held acquisition is released. No query cancellation/deadline added.
B21 resolved (R14a/R15d): duplicate CSV headers are rejected; malformed embedded
clients are incompatible; Windows CLI files receive a private DACL at creation
without changing their parent. Native queued save/navigation and incompatible
host/node clearing pass. Existing export, source and privacy contracts pass.
B22 resolved (R17/R15d): v1 -> v2 uses only the matching original owner's explicit
setup receipt for graceful stop. Signed fixtures verify upgrade/recovery state;
different/missing owner location refuses before stop. No live installer claim.
Tracked deferrals for this correction: none. No installed update/public release
is implied by this implementation request.

B23 resolved (R15d): capability-first README, four actual
native synthetic-demo screenshots, release/main distinction, installation/trust
boundaries and attribution. All 27 local documentation links resolve; image
metadata is empty and displayed facts are synthetic. Source commit 2ec04c2 is
synchronized to public main; GitHub read-back matches the README and all four
image hashes. Exact-head focused CI run 38737550926 passes. This is source
synchronization, not an installed update or a new release.

Verification: final backend discovery passes (one platform skip), the added
different-owner upgrade regression passes, frontend notice/type/build checks and
Debug/Release native builds pass. Final actual-native analytics, progressive
loading/error/close, lifecycle QA and time-range workflows pass. Real retained
application -> activity -> native export reconciles 1,300 facts/75,142,766 bytes;
live policy reads are not claimed. Native 150% app-local zoom fits at 949x574 CSS
pixels; Debug CapturePreview is absent from Release. Initial assertions that
raced asynchronous collection/DOM mounting were corrected to observe real state
transitions; their failed attempts are not counted as acceptance evidence.
Private evidence: D:/Tools/taild-stage10-validation-20261013/dashboard-correction-20261015.

Refactoring assessment: one read transaction owns all prepared coverage/aggregate
state; no persistent metric cache, duplicated reducer, timeout recovery or source
policy write was added. No material consolidation finding remains in this scope.
Current correction has no unresolved implementation acceptance gaps or deferrals.
Stage 10 remains ACTIVE for its existing B12 live delivery/updater/recovery work;
this source-only correction does not close that stage or authorize deployment.

### October 15 authorized delivery

The user's subsequent "Go ahead" explicitly authorizes publication and Beacon
deployment of R15d, superseding the preceding source-only delivery boundary.
Stage 10 remains the single ACTIVE stage. Current delivery acceptance: run the
complete clean signed workflow with the next monotonic sequence; independently
verify downloaded installer/envelopes, pinned identities, all extracted members,
source/core provenance and unchanged upstream base; install in place through the
administrator broker; verify installed payload, node/DNS/signing continuity,
collector commits and actual dashboard readiness. Previous verified +8 remains
the recovery release. No extra implementation stage or unrelated device access.
These are active internal acceptance requirements, not a new approval checkpoint.

Release blocker B24 resolved: inherited go.mod advanced to core 4b17755738ec,
while overlay acceptance, binary stamp and the protected signer's core manifest
still pinned de6111f507ae. The new agreement regression reproduces the mismatch.
Reviewed the exact 13-commit upstream range: all ten overlay inputs and their
Windows tray/installer/updater directories are unchanged. Exact-source overlay
transforms preserve those inputs; reviewed pins and module checksum now match
go.mod/go.sum. Signer tests refuse a mismatched provenance core pin. The existing
production public key and credential handling are unchanged. Clean hosted workflow
38741390166 passed its build, isolated installer, signing and publication gates.
The initial run 38740688235 failed at the pin agreement guard before signing;
it is not successful acceptance evidence.

Normal public release `windows-v1.105.0+9` is bound to source
`f1bd3dd3c067172c21ca32ba3846e76b9026c7b1` and reviewed core
`4b17755738ec51bb9e94a83e65ef972b8b52260a`. Independent anonymous downloads
verified checksums, pinned Ed25519 identities, source/module provenance, all 417
extracted payload members, the unchanged upstream 1.105.0 base and fork sequence
9. Installer SHA-256:
`9370dd05078e2d0c9031be0d2a6e53bd0083f862fbe45e710e1d12cd8f24549c`.
Executables/installer remain not Authenticode-signed. Public verification evidence:
`D:/Tools/taild-stage10-validation-20261013/release-9/public-verification.json`.

Approved broker request `431f197bcc2d47b8a144b7020c7b20a1` installed +9 in place
and exited 0 without reboot. Installed payload hashes, node and addresses,
Tailnet Lock signing identity, service configuration, DNS/resolver preferences,
public and own MagicDNS resolution passed continuity comparison. Physical-profile
inspection verified unchanged settings, retained sampled pre-update source
identities, WAL and the application index. Both collectors committed new completed
source runs (traffic revision 16083, DNS 16078; pre-install revision 15871).

The installed Release GUI, without Debug hooks, presented populated provider
geography/outcomes and a nonempty Applications table. UIA observer readiness was
11.17s on Overview attachment and 28.89s after Applications navigation; these are
observed control-readiness intervals, not startup or physical-presentation timings.
Close/reopen left the owner collector running. Initial index observation preceded
initializer completion; subsequent physical inspection confirmed initialization.
Failed observer attempts used incorrect heading predicates and are not counted
as passing evidence. Successful receipts: `after-9.json`, `physical-after.json`
and `installed-ui.json` under
`D:/Tools/taild-stage10-validation-20261013/live-update-9`.

R15d's authorized public/local delivery acceptance is satisfied. Existing B12
final updater/recovery/lifecycle reconciliation remains open; Stage 10 stays ACTIVE.
The user's subsequent map-spacing question is diagnosed as the map grid area
spanning the country/outcome rows while its graphic has fixed 340px height; this
diagnosis does not authorize or claim another layout patch.

Sources of truth: [initial specification](SPECIFICATION.md) for R01–R07 and
[remaining-product specification](PRODUCT-SPECIFICATION.md) for R08–R18.
Stages 1–3 were authorized by the request to create the public TailD derivative,
inherit TailDNS and start Control D work. The October 8 request authorizes the
remaining specification. The subsequent instruction to start Stage 4 authorizes
its implementation, verification and commit. Stage 4 is now COMPLETE; Stages 5–10
remain NOT STARTED at Stage 4 closure. The subsequent explicit Stage 5 request
authorizes its implementation, verification and commit; Stage 5 is now COMPLETE
and Stages 6–10 remained NOT STARTED at that checkpoint. The October 13 request
to continue TailD authorizes remaining implementation through Stage 9. Stage 6
and Stage 7 are now COMPLETE. The reopened Stage 1 R02 promotion regression is
resolved and verified; Stages 8–9 are COMPLETE. The subsequent October 13
"go ahead", answering the explicit Stage 10 release/migration/updater question,
authorizes that delivery scope. Stage 10 is the single ACTIVE stage.

## Stage 1 — Public TailDNS derivative with automatic inheritance

Status: **COMPLETE**. Requirements: R01–R05.

Acceptance: public lineage/ancestry; isolated inherited workflows; tested real-Git
merge behavior; live TailDNS boundary and CI verification; preserved exact core
pin and inherited behavior; truthful README. Implement the smallest merge/check/
promotion workflow, not a second release system.

Satisfied: clean main clone at verified TailDNS 57c220e807b0d295c5946d8293bd3f636a4f85f5;
public repository created with Actions initially disabled; focused real-Git tests
pass for no-op, DNS/core inheritance, local preservation, dirty checkouts,
conflicts and newly inherited workflows. README repository identity is TailD;
inherited app-branding assertions remain TailDNS, with only README heading
assertion adapted to TailD. No app or DNS behavior changed.
Exact checked source: b6c2563ad7aa89011a90d10301b3b6167212597d.
Evidence: GitHub run 37588073660 SUCCESS, including real-Git merge/bundle/
concurrent-main regression tests, inherited version/branding/lifecycle/installer
contracts, Linux Android/native/shared DNS tests, unsigned APK compilation and
all five Windows CLI/daemon/resolver/tray/installer command compilations.
The live TailDNS boundary was already synchronized at 57c220e807b0d295c5946d8293bd3f636a4f85f5,
so promotion was correctly skipped. Actual GitHub write-job promotion awaits the
first real upstream update; equivalent bundle/fast-forward/race behavior was
verified with real Git repositories, not a fabricated upstream commit.
Remote main contains complete TailDNS ancestry and no other heads/release tags.
Only taild-checks and taild-inherit are active; inherited workflows are explicitly
disabled and default authority is read-only. No signing secrets or release exists.
October 13 regression: the first real candidate containing an inherited workflow
passed run 38382663145 but GITHUB_TOKEN could not promote that workflow file.
The exact checked candidate was manually fast-forwarded with the existing
workflow-capable login. Stage 1 was reopened after Stage 7 closure to repair
this existing R02 requirement, not to expand scope.
Resolved advancement blocker B02 (internal): the built-in token cannot update workflow
files. Existing authorized repository-admin access is available; resolve with
scoped automation authentication, not a broad personal login copied into CI.
Do not exclude inherited workflow source or create releases as a workaround.
No device/deployment verification is claimed. Tracked deferrals: none.

Repair implementation: a new write-enabled SSH deploy key is scoped only to
`Darkaxt/TailD` (key ID 166323174, public fingerprint
`SHA256:/g8EyVu+b7zAcrKynihwBTmivO+ytsFErKi5ecZNZ/g`). Its private part is in the
repository secret `TAILD_INHERITANCE_SSH_KEY`, only consumed by the isolated
promotion job; GITHUB_TOKEN is reduced to contents/actions read there. No personal
OAuth, Control D token, signing identity or another repository's key is copied.
The exact-bundle/parent/base/fast-forward checks and disabled-inherited-workflow
gate remain. A manual, default-off identity check writes a static workflow-comment
change to one unique temporary non-production ref, verifies it, deletes it and
checks main stayed unchanged. This is credential-boundary verification, not a
fabricated TailDNS update or release. Local real-Git and workflow-authority
contracts pass. Run 38418991496 at repair commit 485e15693c41bf3458043a5ac9aa4bfc134b39f0
passed the actual SSH workflow-file write/readback/deletion check. Temporary ref
taild-auth-check-38418991496-1 was independently confirmed absent, main remained
unchanged and inherited workflows remained disabled. TailDNS was already current
at c2116d244b05bf0e85c03e70a42d03678950c442; no new upstream merge is claimed.
The local private-key copy was deleted by reviewed cleanup after verification.
Remaining: none. Blockers: none. Tracked deferrals: none.

## Stage 2 — First read-only Control D data

Status: **COMPLETE**. Requirement: R06.

Acceptance: documented device/profile read and the verified CSV route; safe
credential/error handling and HTTP contract tests; at least one real account read
and DNS decision without policy changes. The organization-only documentation
label remains a provider-contract distinction, not an artificial rejection of
the personal-account read proved below. Use one direct command, not a provider layer.

Satisfied: GET-only device/profile inventory; UTC-bounded first-decision CSV;
authenticated region discovery; redirect refusal; sanitized HTTP/envelope errors;
raw-code/source preservation; non-overwriting local export outside the repo.
Focused real loopback HTTP and synthetic CSV tests passed, together with the
unchanged inheritance tests. Actual inventory read succeeded. Actual account
metadata showed no org ID and returned a region label, not a hostname. Vendor
dashboard source proved the region-to-host mapping. The actual development
command then discovered the region and retrieved one real CSV DNS decision with
the user's READ token. API writes, browser cookies and policy changes were absent.
Public evidence intentionally omits returned identities, queries, IPs and token.
Remaining: none for R06. Full API breadth and an installed analytics UI are not
claimed by this initial increment.
The user supplied a token and explicitly confirmed READ-only permissions. It is
held only in the execution session and will be supplied to the local command
through stdin, not arguments, logs, repository files or GitHub secrets.
Observed personal-account CSV availability is not a documented entitlement for
every account; future server denial remains an error, never a scope/session upgrade.
Blockers: none. Tracked deferrals: none.

## Stage 3 — Real Windows joined record and final reconciliation

Status: **COMPLETE**. Requirement: R07 and integrated R01–R07 reconciliation.

Acceptance: validated read-only application connection + network-byte source;
one real DNS/process/device joined export with honest provenance/confidence;
final checks and verified commits. No dashboard or broad telemetry framework.

Satisfied: AppControl field availability was checked live; missing network fields
are established, not assumed. A narrow GlassWire SQLite source and IPv4/path
decode were independently validated. The implemented on-demand reader queries
an explicit one-second database/UTC interval in read-only transactions including
WAL, preserves raw nullable metadata and provenance, rejects malformed identity/
byte data, and reports limits/unsupported families without invented addresses.
Actual Control D reads and the actual join CLI produced a private local export
with nonzero-byte application/destination records and real DNS candidates, plus
the laptop's live Running TailDNS identity and active matching Control D resolver.
Both source slices were untruncated. Ambiguous candidates, unmatched buckets,
unknown families/answers and source-snapshot/TTL/PID/socket limits remain explicit.
No duplicate byte allocation across candidate domains is performed.
Remaining: none for this initial joined-record increment. Exact implementation
commit: ae9a9e7ab57e147f0b558ac8359fdd6f5cd2b1ac. GitHub focused run
37657894730 SUCCESS verified the TailD contracts and inherited lightweight
version/branding/lifecycle/toolchain/Windows-installer contracts. Native source,
core pin and app identity are unchanged, so the earlier inherited native build
evidence remains applicable; no redundant Android build/device operation occurred.
Private real inputs and joined deliverable are retained in an ACL-restricted
local validation folder. Temporary validation helpers/reports were transactionally
removed, and the session-held token was cleared after the authorized reads.
The elevated inspection is recorded in [GLASSWIRE-READS.md](GLASSWIRE-READS.md);
the implementation and verification in [LOCAL-READER.md](LOCAL-READER.md).

Resolved access blocker B01: R07's real application connection/destination/network-byte
acceptance criterion previously had no accessible validated source. Live AppControl
MCP lacks those fields. GlassWire 3.10.1138 is running, but its service stats folders,
both candidate databases opened in SQLite read-only mode, and ACL inspection deny
access to the current process. No existing CSV/database was found in its scoped
user-side Local/Roaming app folders. No supported live third-party API was found
in the checked vendor guide; its documented Usage Table CSV export is a viable
data source, but no sample has been supplied yet.

Resolution: user supplies a Usage Table CSV with suitable application/host/byte
and time-window information, or authorizes a read-only elevated inspection to
establish whether local service data is usable. Elevated access is not assumed
to guarantee a usable/compatible schema. No ACL changes, service stop/restart,
firewall modification, private protocol bypass or UI operation was attempted.
On October 7 the user authorized elevated read-only inspection. A one-shot
helper opened both databases without ACL/service changes, then established
`traffic_stats` columns for application ID, remote host/port, timestamp, inbound
and outbound network bytes. A normal `mode=ro` transaction including WAL returned
one actual row with nonzero bytes. The schema-only immutable probe is not used
as live-row evidence. Application/address fields are binary and remain to be
validated before any adapter or joined-record claim. Subsequent bounded format
inspection independently matched the observed executable-path field and
little-endian IPv4 encoding plus remote port against Windows' own process/TCP
table. IPv6 and enum meanings are not established. These source counters are
application/destination/time-bucket metrics, not proven individual PID/socket
bytes. The source is an observed internal schema, not a stable third-party API.
Initial database permission
access is therefore no longer an external blocker. The previously remaining
extraction, source integration and actual joined-record proof have now passed.
The first multi-row live read exposed nullable threat metadata; a reproducing
SQLite regression test and focused correction preserve null while retaining
strict network-byte/identity checks. The joined CLI's output and private inputs
contain no API token or private node key. The validation folder has a private
user/SYSTEM/Administrators ACL; no source permission/service/policy was changed.
Fresh focused verification of all TailD contracts passed on the current source,
including existing Control D/inheritance contracts and new reader/join behavior.
Fresh GitHub settings and captured TailDNS/main/core pin were checked unchanged.
Blockers: none.
Tracked deferrals: none.

## Initial-increment reconciliation

R01–R05: satisfied with live repository/settings and exact inherited-build proof.
R06: satisfied with focused contracts plus actual authenticated inventory and
the development command's real personal-account DNS-decision read. Candidate
97d2c677c7ce1b1b0683834c3167db4f84bdedbe passed GitHub focused run 37592262745.
R07: satisfied by real read-only extraction/integration/joined export with actual
device/endpoint context, explicit provenance/ambiguity/byte limitations and fresh
focused/local/GitHub verification of the exact implementation commit above.
R01–R07 initial increment: COMPLETE. Blockers: none. Tracked deferrals: none.
This is not completion of a full analytics product, API breadth, dashboard,
native UI integration, IPv6 decode or continuous collection; those are not
required acceptance criteria of this explicitly bounded initial increment.
No TailD release/deployment occurred. No Control D write request was made.

## Remaining-product stages — specification recorded 2026-10-08

The following stages are planned work, not a claim of implemented components.
Use the [Portmaster source map](PORTMASTER-DESIGN.md) for layout and metrics
traceability. Do not begin a later stage while another stage is ACTIVE.
At implementation start, record the actual candidate revision and focused
verification evidence; do not reuse prototype proof for changed production code.

### Stage 4 — Incremental ingestion, durable history and first local query

Status: **COMPLETE**. Requirements: R09a–c and R14a; preserve R01–R07.

Objective: close the narrow real source -> persisted history -> filtered query
workflow before building the broader analytics runtime or desktop.

Acceptance criteria:

- Verified GlassWire source discovery, one-second selection, database generations,
  read-only WAL access, schema/IPv6 compatibility and unknown-family preservation.
- Transactional facts/checkpoints; correction-aware traffic replay; Control D
  bounded slices, equal-event multiset handling and honest completeness/gaps.
- Versioned private SQLite history, exact byte integers, retention/deletion and
  local query; no source writes, ACL relaxation or service operations.
- Focused crash/replay/rotation/mutation/truncation/late-arrival/retention/migration
  tests and a real persisted-read/restart/replay workflow with conserved totals.

Satisfied, criterion by criterion:

1. Live GlassWire 3.10.1138 service/catalog discovery verified UTF-8 BLOB leaf
   filenames below `stats`, scale-1 selection, two distinct physical daily
   generations and WAL-inclusive read transactions. IPv6 field 3 network-order
   bytes matched an independently known TCP DNS peer/port and Windows executable
   evidence. Malformed known encodings fail closed; unknown families retain bytes.
2. Facts/checkpoints commit atomically; traffic corrections replace canonical
   counters. Bounded DNS multiset/subdivision/late-arrival and gap contracts pass.
   Two live reads of 2,098 completed-window rowids were stable, not proof of universal
   finalization. Conservative retained-horizon replay does not assume immutability.
   Source-retention gaps and endpoint/window-specific coverage are regression-tested.
3. Private versioned SQLite, exact counters/JSON, retention/deletion suppression
   and filtered local queries pass. Live source connections are read-only; no
   source writes/checkpoints, ACL changes, service operations or provider writes.
4. Focused subprocess crash, migration/rollback, WAL, replacement/midnight/rowid
   reuse, mutation, truncation, late-arrival, retention and privacy checks pass.
   Real source -> owned history -> filtered query -> close/reopen/replay conserved
   all 2,550 buckets and exact totals; a fresh unelevated process confirmed durable
   totals/coverage. All 113 retained authorized Control D decisions remain present;
   their earlier import/restart/replay proof is retained, not a new API-read claim.

See [LOCAL-HISTORY.md](LOCAL-HISTORY.md) and [GLASSWIRE-READS.md](GLASSWIRE-READS.md)
for evidence and the bounded internal-source compatibility guarantee.
Remaining: none for Stage 4. Continuous runtime, production query/metrics and
packaging are explicitly assigned to later stages, not claimed here.

Historical blocker B02 (external): R09a/R09b and the first/fourth Stage 4 criteria require
fresh GlassWire source access. Unelevated SQLite read is denied. Both authorized
one-shot RunAs attempts were canceled at UAC before the helper ran. Resolve with
an approved one-shot read-only elevated inspection, then finalize the observed
source contract and perform actual traffic persistence/replay verification.
Resolution: the user returned and approved one-shot elevations on October 8.
Fresh source inspection, contract corrections, independent IPv6 validation and
the actual persisted traffic/restart/replay acceptance workflow passed. B02 is
resolved. No source ACL/service/VPN changes occurred. Later stages were not started.
Blockers: none.
Tracked deferrals: none.
Dependency: completed Stages 1–3.

### Stage 5 — Context-aware correlation and metrics/query vertical slice

Status: **COMPLETE**. Requirements: R10, R11a–b, R08 metrics design.

Objective: query correct, provenance-bearing summaries from actual stored facts.

Acceptance criteria:

- Versioned candidate links, historical context boundaries and endpoint/device
  ambiguity; missing event/TTL/PID data remains explicitly unproven.
- Every required metric dictionary entry, units, denominator, unknown/coverage
  states, exact counters, UTC chart boundaries and byte-conserving drill-downs.
- Allowlisted typed filtering/grouping/ordering/batching, stable pagination and
  consistent revisions; no raw SQL exposure or joins multiplying byte counters.
- Real stored traffic + Control D -> summary/chart/query result, plus focused
  ambiguity/provider-change/gap/injection/large-counter/correction verification.

Satisfied, criterion by criterion:

1. Schema-v4 whitelisted observed snapshots and versioned virtual candidate links
   enforce capture/change/gap boundaries, same-endpoint answer/IP/preceding-time
   matching and explicit historical-binding uncertainty. Fixture verification
   covers shared endpoints/IPs, duplicate/identical/out-of-order decisions,
   provider/account/exit/portal changes, conflicting captures and missing context.
   Real unelevated local READ capture verifies current configuration/identity;
   old traffic remains unbound. TTL/PID/socket and resolver-event routes are not invented.
2. All R11a entries have tested byte/count domains, versions, scope and coverage:
   exact bytes, partial/null-rate UTC bins, observed application identities,
   conserved rankings, canonical DNS counts/questions, unknown-safe outcome
   denominator, correlation partitions/inferred domains, single-answer provider
   geography/ASN and operational health. Numeric outcome meanings remain
   unverified and therefore unknown, with a null block rate, not a fabricated one.
3. Typed field/operator/value/group/order allowlists, literal search, fixed bound
   SQL scopes, bounded batching and revision-bound pagination pass. A real
   concurrent WAL commit cannot mix a batch's read revision. Stale/malformed
   cursors fail explicitly. Compound DNS predicates require one candidate, and
   never multiply traffic bytes. Context/policy snapshot query contracts pass;
   actual policy acquisition belongs to Stage 6 and remains not-collected.
4. The real private-history six-result summary/chart/group/detail/DNS/policy
   batch conserves 2,550 buckets, 113 DNS events and 67,680,901 observed bytes.
   A fresh process independently verifies its private export and shared revision.
   Focused ambiguity/change/gap/injection/large-counter/correction/deletion and
   migration checks plus all TailD local contracts pass. No current binding was
   applied to historical traffic and no incomplete hourly bin became zero traffic.

Portmaster source-to-query/chart traceability and exact evidence are recorded in
[METRICS-QUERY.md](METRICS-QUERY.md). No Portmaster runtime or source was copied.
Remaining: none for Stage 5. No mutating live resolver-change test was authorized;
the specification explicitly makes that test conditional on live-change authority.
Blockers: none. Tracked deferrals: none. Dependency: Stage 4 COMPLETE.

### Stage 6 — Remaining Control D READ coverage and credentials

Status: **COMPLETE**. Requirements: R12 and R14b; maintain R14a safeguards.

Objective: expose policy context and capabilities for the account without writes.

Acceptance criteria:

- Endpoint/client/profile associations and policy categories (filters, services,
  rules/folders, restrictions), each with a verified read route or an evidence-
  backed unavailable capability. No guessed routes or silent category omissions.
- Timestamped policy snapshots, activity reason/answer metadata and a maintained
  documentation/account/scope/pagination/rate-limit capability matrix.
- Optional user-bound credential persistence, secure replacement/removal and
  sanitized redirect/denial/rate-limit/malformed-response handling.
- Actual account reads for every available category; fixtures and captured
  provider evidence for unavailable categories; zero provider mutations.

Satisfied, criterion by criterion:

1. Verified vendor-owned GET contracts and real selected endpoint/profile reads
   cover native/external filters, services, rules, folders, options, restriction
   catalog/enabled state and default rule. The dedicated regional client read
   succeeds despite the legacy inventory field being absent; no guessed route
   or artificial unavailable category is substituted.
2. Private point snapshots persist/reopen/query through the existing schema-v4
   typed policy surface. Every capability records source/route/scope/shape/time,
   pagination and retention uncertainty and rate-limit behavior. Live account
   CSV decisions retain reason/answer/profile/client/geography and unknown fields;
   the bounded account sample is explicitly truncated and never host-attributed.
3. Optional current-user Windows Credential Manager round-trip, replacement and
   removal pass natively with synthetic credentials. Hidden/vault input integrates
   with GET-only capture and private history. Echo fallback, secret exports,
   redirects, malformed data, scope/path injection, denial and 429 handling pass.
   The existing READ token was used only transiently for live validation, not
   installed in the product vault; no new token/re-entry was needed.
4. Live reads passed for all available categories. Real capture -> private store
   -> close/reopen -> exact typed query passed. All current TailD Python contracts
   passed (including Windows native credential and actual SQLite/HTTP boundaries).
   No provider writes, installed-client operations or background installation.

Evidence and commands: [POLICY-READS.md](POLICY-READS.md). Remaining: none for
Stage 6. Blockers: none. Tracked deferrals: none. The inherited native source and
core pin were not changed by this stage. A separate existing inheritance run's
Go checksum-service HTTP/2 error was diagnosed, not hidden by a source patch;
the normal trusted workflow was re-dispatched as run 38382663145 and is tracked
through completion before dependent integration. It does not replace any failed
candidate or change this stage's verified analytics source.
Dependency: Stage 5 COMPLETE; history/context must be integrated into snapshots.

### Stage 7 — Opt-in continuous runtime and privilege boundary

Status: **COMPLETE**. Requirements: R13 and remaining R14a–d.

Objective: safely acquire and query data without manual developer commands.

Acceptance criteria:

- Unelevated owning-user collector/UI and minimally privileged read-only
  GlassWire reader with authenticated allowlisted IPC; no source ACL changes.
- Explicit opt-in, serialized/coalesced acquisition cadence, pause/resume/stop,
  source incompatibility/staleness states and catch-up without timed cancellation.
- Private history/credential isolation, authorized local query access, resource
  bounds, backpressure, disk-full behavior and redacted diagnostics.
- Authorized real lifecycle tests for window closure and restart; live provider
  READ plus source/provider outage/recovery contracts; unauthorized-account/IPC/origin tests;
  unchanged VPN/DNS/firewall and no duplicate or visible-console helpers.

User-authorized October 13 amendment: skip forced live sleep/wake, network loss
and GlassWire stop/update tests because no isolated Windows host is available.
Native wiring and deterministic availability/generation contracts remain required;
the waived physical/live scenarios stay explicitly untested. Natural user reports
may trigger later bug fixes. This is not a required-work deferral or simulated pass.

Verified integrated evidence and final criterion reconciliation are in
[CONTINUOUS-RUNTIME.md](CONTINUOUS-RUNTIME.md). The protected real-source ->
unelevated collector -> authenticated local query/restart workflow passes; native
ownership, bounded lifecycle, HTTP authorization, deletion replay and SQLite FULL
contracts pass. The actual Portmaster-derived/Tailscale-coloured control window,
source-build launcher, actual other non-admin account and live Control D runtime
are now verified. Actual served CSP, literal source text, native lifecycle and
current runtime/history/query contracts pass. Every criterion above is satisfied
under the explicit user waiver; no simulated physical test is claimed.
Remaining: none. Blockers: none. The earlier R02 promotion regression is now
resolved and Stage 8 is ACTIVE.
Tracked deferrals: none.
Dependency: Stage 6 COMPLETE; stages 4–6 data contracts remain enforced.
Installing a service for live validation requires applicable live-test authority;
this documentation request does not install or schedule one.

### Stage 8 — Portmaster-derived desktop analytics

Status: **COMPLETE**. Requirements: R08 layout, R15, R16; preserve R11/R14.

Objective: close overview -> application -> activity -> evidence/export in a
packaged local desktop surface, not a collection of disconnected mockups.

Acceptance criteria:

- Persistent navigation and shared device/time/filter scope; overview cards,
  bandwidth charts/rankings, application list/details, typed activity explorer,
  Control D policy/capability view, source health and settings.
- Exact metric/query revision shared across cards, charts, pagination and exports;
  ambiguity/unknowns/gaps visible, with no unsupported Portmaster firewall cards.
- Saved local queries, compound filters, focused-row-preserving refresh and
  evidence details; private JSON/CSV export, formula safety and exact integers.
- Actual-source desktop drill-down/export and focused keyboard/accessibility/
  scaling/security review; pinned source-map traceability and reuse notices.
- Current Portmaster layout/widget retrieval before presentation work; maximum
  practical literal reuse with per-component adaptation/replacement reasons and
  license/source notices. Real charts, ranked consumers, filters and drill-downs
  must not be replaced with text blocks or a generic card grid. Actual served
  assets must satisfy the design map's responsive/screenshot contract.

Satisfied: every criterion above, reconciled in [DESKTOP-ANALYTICS.md](DESKTOP-ANALYTICS.md).
Actual-source drill-down and private export reconcile 1,773 facts/20,378,798 bytes.
Typed compound filters, saved scoped/grouped queries after restart, stale-revision
rejection, anchored selected-row/focus refresh, exact >2^53 bytes and private native
JSON/CSV save pass. Current Portmaster-derived charts/rankings/explorer meet the
responsive/Tailscale-theme contract. User-accepted app-local 150% zoom measures
949×574 CSS px/DPR 1.5, keyboard/overflow verified and Windows unchanged. Existing
collection lifecycle and source-build launcher pass on the same served assets.
Physical outage tests remain untested under the explicit earlier waiver.
Remaining: none. Blockers: none.
Tracked deferrals: none.
Dependency: Stage 7 COMPLETE; do not substitute mock-only UI for integration.

### Stage 9 — Production packaging and local release-readiness

Status: **COMPLETE**. Requirements: R17 and R18 pre-delivery reconciliation.

Objective: produce and verify an installable product with no developer toolchain
requirement, while preserving the inherited in-place connectivity installation.

Acceptance criteria:

- Complete local desktop/analytics/reader payload, exact inherited core pin,
  TailD-owned minimal integration, license inventory and reproducible provenance.
- Installer/upgrade/uninstall/rollback tested in isolated Windows; service/node/
  Tailnet Lock state preserved; no second VPN service or permanent versions tree.
- Isolated credential-free checks and reviewed signing/release workflow design;
  pinned-key manifest/tamper/replay/version contracts; truthful signature labels.
- Current R01–R17 and pre-delivery R18 evidence reconciliation, clean production
  build, offline launch and packaged-runtime/installer acceptance. No publication,
  updater activation or personal-device rollout merely to close this stage.

Satisfied: all four criteria, reconciled in [PACKAGING.md](PACKAGING.md). Clean
production source ca73b3094ddf03cc44c9be2afdd48da138daf202 produces the locally
production-key-signed 1.105.0+1 payload and reviewed normal Inno installer. Actual
Windows run 38450846929 passes installer/SCM upgrade, external rollback, anti-replay,
tamper, history retention/removal and synthetic account-state preservation. Actual
hook-free Release/frozen-collector offline Overview -> Settings -> normal close
passes; independent installer extraction verifies all signed payload hashes.
Collected notices/provenance and the credential-isolated signing/release design
are recorded. Existing R01–R16 evidence remains applicable to unchanged product
paths. No live authenticated migration, publication or updater is claimed.
Resolved B09 (internal): production payload/isolated recovery/offline acceptance
previously lacked evidence. The integrated checks above resolve it; no Debug
host/component test is presented as installer acceptance.
Remaining: none. Blockers: none. Tracked deferrals: none.
Dependency: Stage 8 COMPLETE. Release and live rollout belong to Stage 10 by
explicit scope separation, not an unmet Stage 9 criterion hidden as a deferral.

### Stage 10 — Authorized release, rollout and updater verification

Status: **ACTIVE**. Requirement: remaining R18, preserving R01–R17.

Objective: deliver the verified Windows product and prove its independent update
channel without redirecting existing TailDNS installations implicitly.

Acceptance criteria:

- Explicit delivery/migration authority, normal signed GitHub release and
  independent download/source/hash/signature/version/architecture/payload proof.
- Approved in-place rollout preserving authentication, addresses, Tailnet Lock
  signing and DNS/GUI behavior; actual product collection/drill-down/export proof.
- Authorized TailD updater activation and real update/rollback, with negative
  replay/tamper/downgrade/interruption tests and no source/account data loss.
- R01–R18 final reconciliation, no required blockers/deferrals, documented source
  compatibility and upstream ownership; existing maintenance tasks unchanged.

Satisfied: explicit delivery/migration/updater authority; normal signed public
release 1.105.0+1 at bde37693a2575b7bd3d5708d18a161a798cffe32; independent public
download and full extracted-payload verification; actual authorized Beacon migration
with node/addresses/signer/service/DNS continuity and public/MagicDNS resolution.
Remaining: production analytics workflow, real updater/recovery verification,
the October 14 left-click desktop/focus and preserved right-click-menu clarification,
then final reconciliation. These remain internal advancement blockers, not deferrals.
Resolved B10 (external): the October 13 explicit "go ahead" authorizes public
release, active Windows replacement and TailD updater activation. No synthetic
Stage 9 result substitutes for the required real production checks.
Resolved B11 (internal): the complete build, isolated installer matrix
and protected payload/installer signing passed run 38463490065. Current-source
0472970 passed build/contracts/payload signing in run 38465087871, but the added
fresh-host full-product migration-refusal check observed exit 0 without an
authenticated baseline. Run 38466700479 captured the cause: connectivity activation
correctly failed; Inno had already committed its framework, ignored the post-install
exception for exit reporting and retained uninstaller/registration after payload
recovery. The correction binds success to full transaction completion and uses
the normal uninstaller after confirmed first-migration core recovery. Signed
retained-member checks support interrupted uninstall without deleting history or
unmigrating twice. Reproducing recovery contracts and the actual full-product
fresh-host correction pass run 38468405916 at bde3769. The same signed candidate
passed actual hook-free Overview -> Settings -> normal shutdown and reviewed
rendering; an earlier invalidated UIA read remains a failed observation, not evidence
of a production app defect. The public normal release was independently downloaded,
its installer digest and all 414 extracted signed members verified, and Beacon
migrated through the elevation gate with fresh private continuity evidence.
Advancement blocker B12 (internal): live installed collection/restart/correction,
reconciled desktop drill-down/export, clarified tray activation and actual signed
channel update/rollback still require their complete workflows. Resolve them and
the final R01–R18 reconciliation before Stage 10 completion. Tracked deferrals: none.
The tray candidate 691e4f2 passed full production/signing run 38472355738 but was
not published: installed collection exposed a separate diagnostic-file sharing
conflict incorrectly disabling ingestion. An actual Windows deny-delete observer
reproduces it; status publication now has separate API-visible health and cannot
set the facts/checkpoint write-error state. Focused regression and source acquisition
pass; the other native runtime checks apply, with the HTTP negative check passing
individually after a host TCP abort in the combined diagnostic run. Current update
finish also stops reapplying the immutable migration's update preference to later
updates; a reproducing contract verifies current preference ownership. These
corrections require the current signed payload and live workflow verification.
Dependency: Stage 9 COMPLETE and explicit publication/deployment authorization.

October 14 B12 update: native drill-down and saved JSON now reconcile the same
203 production facts / 20,684,627 bytes at revision 137 (different display ordering
and equivalent UTC bounds are retained in the export). Installed restart retained
opt-ins/history. The empty recent view is verified against retained traffic ending
October 12, not a plotting failure. The user requests an ingestion notice and the
inherited application icon. A separate real navigation/close stall traced to the
shared source/query queue: after pausing at a committed boundary, catalog took
0.164 s and recent summary 0.009 s. Resolve read-only query/lifecycle isolation,
actual progress notice and icon in this single ACTIVE stage; revalidate their
integrated native workflow before the next signed release. Ingestion is temporarily
paused for diagnosis; VPN/source services and saved opt-in remain unchanged.

The integrated correction now passes the actual native WebView2 workflow: a held
GlassWire source read does not block Overview/Applications/Activity/Health navigation
or ordinary OS Close, enabled collection survives Close and reopening retains its
opt-in. The served themed notice displays its real read interval/committed-read
count and the empty-scope explanation. Revision-bound read-only SQLite views cannot
write and see committed facts during an uncommitted writer transaction. Native
window icon presence and extracted executable pixels match the inherited original.
Type checking, production Angular build and native Debug build pass. Current-task
Windows runtime contracts pass except one combined-run HTTP denial observation
aborted with 10053; the unchanged denial test passes individually. Do not describe
the combined run as a zero-failure result. Physical lifecycle waivers are unchanged.
These are local native/SQLite proofs, not an installed correction or Stage 10 closure.
The earlier signed +2 candidate at 02b6825 is superseded and must not be published.
Next: sign the current coherent correction, independently verify its complete
release payload, and prove installed update/tray/recovery and real collection
continuity. Refactoring assessment: no optional consolidation; the native pipe
serializes read callers, the collector remains the sole SQLite writer,
and diagnostic monitoring never acquires data or changes the displayed revision.

Latest Stage 10 checkpoint, October 14: normal release **1.105.0+2** at
456af1ee493461b7f1ed88cab955d62ed4078db0 passed signing/complete-package matrix
run 38482124246 and independent public download/extraction: installer SHA-256
98dc6ddf3d1abca0c5c42c0574030edde4bc09992fb71109356ff9943349f6dc,
114,056,037 bytes, all 415 signed payload members verified. The actual running
service dispatched the signed updater and completed installation; fresh continuity
checks preserved node/addresses/Tailnet Lock signer/DNS preferences and update
preferences, with public/MagicDNS resolution and installed-package verification.
Actual tray left activation launched the owning unelevated desktop and collector.
These supersede the earlier pending +2 publication/update notes, not the remaining
rollback/recovery, repeated focus/minimized restore/right-menu or final acceptance.
Automatic unattended collector resumption after the update is not yet proven;
the subsequent actual tray launch is not evidence of that separate requirement.

User correction: Control D is the primary integration; source acquisition must
run independently in parallel, not wait for a GlassWire backlog. R13/R18 now
explicitly preserve one SQLite writer while giving each source its own serialized
acquisition loop. GlassWire starts every pass with recent traffic and then advances
a saved, bounded newest-first backfill. No history cutoff, retention or default
chart-range change is authorized. The former shared-worker source design was an
internal advancement blocker for this correction, not a credential failure.

The integrated source correction is verified on Windows: either held source lets
the other read and commit through the sole owning writer; refresh coalesces without
duplicate reads; pause is responsive and prevents unadmitted catalog reads;
pause/resume invalidates the old pass and starts a fresh recent-data opportunity;
shutdown settles the in-flight reads/commits and joins both threads. Real SQLite
continuation survives restart, recent time advances first and replay conserves
traffic totals. Provider denial/recovery and persisted Retry-After, write failure,
read-only views, deletion/retention and the known-file uninstall check remain
verified. The same concurrency contracts run in hosted Linux CI as dispatcher
tests, separately from actual Windows owner/token/native-pipe verification.

The current source also passes the actual isolated native WebView2 workflow:
controls/autosave, ingestion notice, navigation/ordinary Close during held source
IO, reopen with opt-in intact, explicit stop, CSP/injection and icon presence.
This is source-build integration using synthetic SQLite records, not a packaged
or installed Control D correction. Source/runtime and UI validation leave the
installed 1.105.0+2, its real history, VPN, credentials and source services untouched.
The user has expressly asked to stop before the next deployment. Further package
verification may proceed, but installed validation waits for that boundary to be
lifted. B12 remains open for the installed correction and the other enumerated
real workflows/final R01–R18 reconciliation; Stage 10 remains ACTIVE and is not
declared complete. Tracked deferrals: none. Assessment: the separate acquisition
threads serve this demonstrated requirement; no new service, task, framework,
consolidation stage or optional refactoring is introduced.

Pre-deployment candidate checkpoint: source
0a76e1dd917995aa9a4ce0bf2d47315c144544a2 passed hosted check run 38488989232 and
the complete signed candidate workflow 38489010515. Publication was disabled;
the publish job is SKIPPED. The workflow includes actual isolated
install/upgrade/rollback/uninstall and fresh-host complete-product refusal/recovery
without an authenticated baseline. Independent downloaded/extracted installer
verification matches all 415 signed payload members and the pinned core.
Candidate **1.105.0+3** installer SHA-256:
38ea300ac60284dac8dbec346f3cc33ea33584b43ef76f9a8cb33cffd3094d52,
114,063,057 bytes; package-manifest SHA-256:
cf694e3856c715f5ba425ffae8bf5196e09734f70bf17869cc8afa6e31444248.
This is the pinned Ed25519 project identity, not Authenticode signing.

A separately launched, unelevated frozen candidate proves the real READ boundary
without deployment: hold synthetic GlassWire catalog discovery on its actual
protected named pipe first, then enable Control D with the existing owning-user
vault credential passed only in memory. The successful provider run commits while
the gate remains held, 0.464 seconds from provider configure to observed commit.
The response window is empty; this proves a successful source read, not observed
DNS activity or a new host-to-endpoint binding. Cooperative pause/shutdown exits
cleanly. Initial diagnostic observer predicates were corrected and retained as
invalid observations: an expiry gap is not a successful provider commit, and an
older disabled diagnostic-file snapshot is not a failed configure receipt.
The final gate-first proof requires a complete/truncated provider run and the
authenticated enabled receipt; no inferred ordering from simultaneous enablement.

The verified candidate assets/payload and sanitized reports are retained locally
for the next approved delivery. Expendable downloads/extraction, test histories
and WebView caches are removed through exact reviewed cleanup; credentials,
installed history and existing recovery payloads are preserved. Installed Beacon
is freshly confirmed running **1.105.0-taild.2**, and the public normal release
remains **1.105.0+2**. Candidate +3 is neither published nor deployed. The latest
user instruction at that checkpoint held the next deployment. The subsequent
October 14 "You can deploy now" lifts that hold. The +3 payload, inherited core
manifest, release envelope and installer digest were freshly reverified against
the pinned production key; the installed +2 baseline was captured privately in
`D:/Tools/taild-stage10-validation-20261013/live-update-3/before.json`. The existing
rollback-protected in-place installer is submitted once through the elevation
gate (request `44f7aba427944128a5308e94aace3a62`). Submission is not deployment
success. That request subsequently completed with administrator token, installer
exit 0 and complete package/continuity verification. Installed version is
**1.105.0-taild.3**. Node, addresses, Tailnet Lock signer, service path, current
update preference and DNS settings are preserved; public and own MagicDNS resolve.
Both services run. The unelevated `TailD.Background.exe` resumed automatically in
the owning user's session without dashboard activation, retained both opt-ins,
and its authenticated pipe reports committed reads from both independent sources
with no data-write error. Private `after-3.json`, `collector-after.json` and
`collector-acquisition.json` retain the actual evidence alongside the baseline.
The observed current GlassWire interval preceded its older-history read. This
closes installed correction/automatic collector-resumption proof for this manual
update, not all updater/session lifecycle paths. Stage 10 remains ACTIVE.

Normal release `windows-v1.105.0+3` is now published at the exact signed source
`0a76e1dd917995aa9a4ce0bf2d47315c144544a2`, not the later documentation/test commit.
Independent public download verifies both pinned signatures, the package manifest
digest and the complete 114,063,057-byte installer SHA-256
`38ea300ac60284dac8dbec346f3cc33ea33584b43ef76f9a8cb33cffd3094d52`.
Private `public-release-verification.json` records this evidence. No Android
release/device change occurred.

Installer cleanup transaction `cede28bad94ea885b1991a2f6d4a1b32` reviewed only
the exact Inno residual `C:/Users/darka/AppData/Local/Temp/is-BTSGEG2S2C.tmp` and
its empty `{app}` child. Apply reports both directories locked, with zero files
or payload bytes remaining. Current process inspection identifies the working
directory of the running tray child as that `{app}` path. Preserve the valid
partial ticket `6f5c233c785beeaf52ca048ecc6eedbf2ce213d0bbff386a891d5becc2300da4`
until those actual consumers exit; do not force-stop the working tray for cleanup
or claim the directories were removed. This is a concrete installer-lifecycle
finding for B12 reconciliation, not a connectivity or acquisition failure.

B12 still owns integrated collection/drill-down/export continuity, actual rollback
and restoration, unattended service-update collector resume, open-window update handoff, repeated
tray focus/minimized restore/right-click controls and final R01–R18 reconciliation.
The service's signed update path is verified; the standalone `tailscale update`
entrypoint still inherits the upstream updater and needs reconciliation with R18
before any claim that all update entrypoints use the project channel. Do not run
that command on Beacon as a diagnostic. These remain identified current-stage
advancement blockers, not unnamed deferrals or passed acceptance. This checkpoint
finishes the independently verified collector correction up to the requested
pre-deployment stop, not the overall Stage 10 outcome.

### Stage 10 user refinement — 2026-10-14

R15c dashboard optimization: already_authorized by "Optimize the hell out of the
Dashboard". Stage 10 remains the single ACTIVE stage. Compact execution: profile
one fixed retained snapshot → integrate measured aggregate/query and progressive
loading corrections → verify exact baseline parity and complete native workflows
→ reconcile and commit/sync. No additional implementation stage is opened.
B16: RESOLVED for R15c source/native acceptance. The same retained seven-day
snapshot's full output is unchanged; the final current-source batch takes 8.87 s
versus the prior 19.74 s (another optimized run: 6.62 s), with its DNS chart result
at 1.36 s. Actual native pending-domain rendering, latest-navigation supersession,
error restoration, refresh recovery, visible closure during a held query and
exact drill-down/native export pass. Integrated desktop regressions retain the
three representative layouts, 150% native app zoom, six summaries, map, filters,
saved queries and private exports. Backend/pipe/history regressions and production
frontend/native compilation pass. See DESKTOP-ANALYTICS.md for timing boundaries,
index construction/storage cost and diagnostic failures/corrections.
Design-debt assessment: weighted SQL reduction reuses the existing aggregation
logic; per-frame progress reuses the authenticated/receipt-bound pipe. No cached
rollup, cross-revision state, extra service/timer or general streaming framework
was introduced. No current-scope consolidation finding remains. Existing B12 is
unchanged; Stage 10 remains ACTIVE; tracked deferrals: none. No public release or
installed update is inferred from this optimization request.

October 14 R15c delivery checkpoint: already_authorized by "deploy when ready".
Normal **1.105.0+7**, source `52f019951a67e763b5beb80d02d5a7cf83d6f84f`, is
published by successful signed-release run `38584566463`. Independent unauthenticated
download verified the pinned envelope/package signatures, all 417 payload members,
clean source provenance, inherited core and exact tag. Installer SHA-256:
`f03fb8075a402039a054b055cc570a6402d437f0ab923162b7a91d9a8780acf1`;
size 114,289,152 bytes. The ordinary installer completed through the elevation
broker with exit 0 and no rollback, under the updater collision mutex.
Fresh installed verification preserves login, addresses, Tailnet Lock public
signer, service path/start type, update preference and DNS configuration; public
and own MagicDNS resolve. Both services run. The owning-user collector resumed
automatically before dashboard launch, with saved settings unchanged.

The actual installed native dashboard exposes the partial-results announcement
with enabled navigation, then all six enabled summary controls, Refresh and the
ready announcement with no remaining loading state. Actual UTC input values span
exactly 168 hours. The installed package inventory is verified against the public
manifest. No exact launch-to-ready or physical-pixel timing is claimed. This live
history differs from the fixed benchmark; expensive correlated scopes remain a
documented limit, not an instant-render promise.

Verification correction: Codex's MSIX AppData redirection exposed a stale private
history copy while the real collector was healthy. Handle-resolved paths proved
the mismatch. A normal desktop Explorer automation object launched the read-only
verifier outside that package identity; ordinary Shell.Application alone did not.
Actual physical history passes SQLite quick_check and contains both new indexes.
All cached baseline sample keys still exist; DNS samples match exactly, while
some traffic payloads differ. The cached pre-install sample is not a fresh physical
baseline: complete before/after record equality is explicitly NOT claimed.
No database writes, journal deletion, policy/settings change or product workaround
was used for the diagnostic. A stale UIA element invalidated the first hierarchy
observer; a fresh completed-view observation passed.

Private installed evidence: `D:/Tools/taild-stage10-validation-20261013/live-update-7`.
Verified detached public recovery payload: sibling `release-7`. Disposable scripts
were removed through cleanup transaction `e38dbf79d72edcd96ab7085df09c711b`
(20,865 bytes). Ticket `21e21fddce48b54bd4830da064b91c29742bca1cd20114b777ae33aecadfa9ce`
remains partially applied: the installer-created empty `is-9NFQ5QEX8L.tmp/{app}`
and its ancestors were reported locked/not-empty. No ACL relaxation or client
termination was attempted. The prior +6 empty-directory ticket also still reports
locked residuals after its original processes exited. These remain within B12's
existing installer-lifecycle/cleanup finding. Recovery payloads are intentional,
not expendable scratch. R15c release/deployment is verified; Stage 10 remains ACTIVE
for existing B12 final reconciliation. Tracked deferrals: none.

October 14 post-deployment regression B17 (internal, Stage 10 ACTIVE): the actual
+7 collector reports write-error for both sources, with physical history revision
3960 and rollback-journal mode DELETE. A held read_view plus the real collector
commit path reproduces SQLITE_BUSY and the same stopped state; the failed commit
rolls back. The existing concurrent-revision test manually enables WAL, masking
production's missing setup. The original live exception is not retained, so its
exact code is inferred from the matching isolated reproduction, not recovered
from a live log. R13/R15c read/write coexistence is not accepted until corrected.
Resolution within this stage: establish WAL in normal history initialization,
preserve physical read-only snapshot/revision semantics and genuine write-error
freeze/resume, remove the test-only setup, then verify real source commits while a
dashboard batch is held, crash/reopen/privacy contracts and the corrected installed
workflow. No retry, increased busy timeout, forced cancellation or data removal.
Existing implementation/delivery authority is reused for this regression; no new
stage, provider/DNS configuration change or tracked deferral is introduced.

B17 source checkpoint: normal initialization now establishes and verifies WAL
after the existing schema-version guard and before writer transactions. Schema 4,
facts, retention, read-only views and genuine error freeze/resume are unchanged.
Default-mode and DELETE-to-WAL reopen regressions preserve exact old snapshots
while new commits become visible to new readers. The actual owning-user runtime
ingests changed GlassWire counters while a dashboard batch is event-held; the
held batch retains its old revision and the next query sees the correction.
Crash-before/after-commit, private-file ACL, explicit disk-full freeze/restart and
all backend contracts pass. Initial diagnostic invocations contained a nested
transaction in a new test and a nonexistent test_ingestion module; those are
test-invocation defects, not passing product checks. Corrected focused tests and
the full backend discovery pass. Original production failure is demonstrated
without a timeout override. Design assessment: use SQLite's existing concurrent
snapshot mode; no new synchronization owner, retry/fallback or service. B17
remains an installed-acceptance blocker until the corrected release is verified
on the actual physical profile. Existing B12 remains; Stage 10 stays ACTIVE.

Seven-day default amendment: already_authorized by the October 14 request.
Stage 10 remains the single ACTIVE stage. The internal seven-day aggregate
acceptance blocker is RESOLVED: broad traffic aggregates stream without the
100,000-fact detail bound. Exact counters, coverage, revision consistency and
explicit detail/export/DNS-input bounds remain. Native served-asset verification
passes rolling 168-hour presets, shorter/custom scopes, navigation, refresh,
date labels and DNS-bin drill-down. Retained read-only history beyond the old
fact budget reconciles exact traffic bytes, groups and DNS event counts at one
revision. Live counts and scope details stay in private evidence, not GitHub.
Measured broad batch: 28.84 s versus 46.71 s for the exact same scope before the
health-scan correction (initial unoptimized seven-day attempt: 116.73 s at an
earlier rolling scope). No instant-load or live DNS restoration claim. Full
backend contracts, production frontend type-check/build and isolated native
verification pass. Evidence: `D:/Tools/taild-stage10-validation-20261013/seven-day-20261014`.
No DNS/retention change or separate minor release is implied. Existing B12/tray
investigation stays open. Tracked deferrals: none. See the subsequent +6 delivery
checkpoint below for installed state.

October 14 seven-day delivery checkpoint: normal release **1.105.0+6**, source
`b0760a42abf896bd0679147c9b4a56ba033c5f8c`, is published by successful run
`38573569015`. An independent public download verified both pinned Ed25519
signatures, the complete 417-member package and inherited core provenance.
Installer SHA-256: `d7c29058cd6813ddb1bdd60096537936418a72f3bdaacf0d85b7fb2deae1e63f`.
The authorized elevated in-place installation completed with login, node addresses,
Tailnet Lock signer, DNS preferences, saved collection configuration and retained
history samples preserved. Public/MagicDNS resolution passed and owning-user
collection resumed automatically without a manual start.

The actual installed native renderer at its fixed packaged origin shows Last 7
days, exactly 168 elapsed hours, enabled summary/refresh controls, populated traffic
and DNS summaries, and no loading/error control. Public JavaScript assets match
the previously native-verified source build. Private evidence is under
`D:/Tools/taild-stage10-validation-20261013/live-update-6` and the verified public
recovery payload is under the sibling `release-6` directory.
The WindowOpened diagnostic observer missed its event and was explicitly ended
after independent rendered-accessibility proof; its failure is not a product
startup failure or timing measurement. An additional tree probe encountered a
transient ElementNotAvailable error. Screen captures were occluded, so no new
unobstructed visual-layout or exact installed startup-duration claim is made.

Performance remains an observed issue within ACTIVE Stage 10: the earlier retained
seven-day batch measured 28.84 seconds and the desktop awaits the complete batch
before exposing results. Current history has grown beyond the earlier measurement.
No performance correction or tray-popup fix is claimed by +6. Existing B12
lifecycle/updater/final reconciliation remains open; tracked deferrals: none.
Design-debt assessment: transaction-local aggregate fanout and source-health
reuse remove measured repeated work; no cross-revision cache, timer, service or
rollup infrastructure was added. No required consolidation finding.

Stage 10 remains the single ACTIVE stage. R15a adds a connected refresh and
Portmaster-layout refinement, already_authorized by the latest user feedback.
B13: RESOLVED for the source/native refinement acceptance. The complete integrated
loading/error/focus lifecycle, basename identity, transaction-local preparation,
reviewed offline map and Portmaster grid pass focused regressions plus actual
isolated native served-asset/viewport/150%-zoom/drill-down/export verification.
Evidence and explicit real/synthetic boundaries: [DESKTOP-ANALYTICS.md](DESKTOP-ANALYTICS.md).
No additional deployment or release is inferred from this refinement request.
Remaining R15a source acceptance: none. Tracked deferrals: none. Existing B12
remains; overall Stage 10 and installed rollout of this new UI are not COMPLETE.

### Stage 10 report-driven dashboard refinement — 2026-10-14

Deployment authorization is now explicit in the user's response to the readiness
report. Signed normal +4 was published from `4787242` through run `38559423351`,
independently downloaded and installed with verified node/signer/DNS continuity.
B15 (internal, ACTIVE Stage 10): actual owner dashboard launch fails intermittently
because R14a's PowerShell ACL check races SQLite journal removal. Live traced
`GetAcl_PathNotFound` names `history.sqlite3-journal`; this also prevents accepting
automatic owner-collector startup. Resolve with object-bound ACL/link validation,
deterministic disappearance/security tests and a corrected signed installed build.
R15b source acceptance remains valid; live launch/delivery acceptance is blocked
by B15 until that workflow passes. Existing B12 remains; tracked deferrals: none.

B15 source checkpoint: Windows ACL and hard-link/reparse checks now use the same
open object with read/write/delete sharing; only an optional file's not-found
result is treated as absence. Public ACLs and access denial still fail closed.
The deterministic pre-open journal-removal regression failed on the old code and
passes with the correction; removal after open, public ACL, hard-link and denied
access contracts pass. The corrected source launcher opens the actual installed
+4 native dashboard during enabled collection, with all six summary actions
verified in its rendered UIA hierarchy. The packaged hotfix remains required;
source/native diagnosis is not a claim that installed +4 has been repaired.
The first hotfix candidate was refused before signing: the newly enabled hosted
history test exposed an 8.3-vs-canonical fixture path assertion, and the isolated
uninstall test exposed the setup PYZ's missing `win32timezone` dependency for
pywin32 FILETIME conversion. Canonical expected paths and the same explicit
dependency already used by the owner PYZ correct these diagnosed boundaries;
neither weakens the ACL rules or installer acceptance.

B15: **RESOLVED** by normal release **1.105.0+5**, source
`47125e4197adc64a80ade008f7c88fd51836b0bc`, successful protected workflow
`38563621928`. Independent anonymous public download verifies the pinned outer,
connectivity and package signatures and all 417 payload members. Installer:
114,263,685 bytes; SHA-256
`e1a865f9a2f98d980676a1577d38611a71a5f12022b73ee458e41f4857715aa0`.
Elevation request `448cec49edaa4f2fa5fc4181b46a5683` completed with administrator
token and installer exit 0. The manual transaction held the existing updater
collision mutex; node, addresses, signer, service path, update preference and DNS
configuration are unchanged, and public/own MagicDNS resolve. Both services run.
The owner collector resumed automatically without manual restart, preserving its
opt-ins. The actual installed production launcher opened the unelevated native
dashboard; its rendered hierarchy verifies all six enabled scope summaries.
The unchanged frontend assets match the previously verified +4 payload exactly.
Live retained traffic is nonzero and query revisions reconcile; the selected
recent endpoint interval has zero DNS events, so nonempty live DNS proof is not
claimed. Private evidence and the valid native screenshot are retained under
`D:/Tools/taild-stage10-validation-20261013/live-update-5`; the detached verified
+5 payload and installed +4 rollback remain available for explicit recovery.
Existing B12 final lifecycle/updater/recovery reconciliation remains open; this
closes the dashboard deployment and launcher defect, not all of Stage 10.

Cleanup transaction `727d43ba4055de8176be1594a055653a` removed all 2,060,691
disposable payload/log/script/capture bytes from the exact task Temp root. The
reviewed ticket `b041b60bf3dbae078add00e6d3cd193340d10f0e64326bf13ca5a7a5f3489cf3`
was resumed through elevation without changing ACLs; only the empty
`D:/Temp/taild-release-4-20261014/is-RXTNVXV7ZU.tmp/{app}` directory remains
locked, with its two containing directories retained. Preserve this partial
ticket until the actual lock is released; do not stop the working client solely
for cleanup or claim complete removal. This remains part of B12's existing
installer-lifecycle finding, not a dashboard or connectivity failure.
Design-debt assessment: the bounded object check replaces the racy shell/path
inspection; it introduces no additional state owner or general security framework.

Stage 10 remains the single ACTIVE implementation stage. R15b is
already_authorized by "Now, use that report to improve TailD dashboard".
Compact sequence within this stage: integrate mapped dashboard composition and
scope-correct DNS trend/country interactions → verify the complete native
summary/chart/drill-down/export workflow at representative sizes → reconcile
R08/R11/R15b, document and commit. No new implementation stage is opened.

B14: RESOLVED for R15b source/native acceptance. Six summaries, source-context
actions, canonical DNS decision series, clipped-bin drill-down/export and
query-free country focus highlighting pass in the actual isolated native host.
Source relationships and overflow are measured at 1440×900, 1280×800, 1024×768
and native 150% zoom (949×574 CSS px). Retained real traffic reconciles 203 facts /
20,684,627 bytes through drill-down and private export. DNS event/count scenarios
are synthetic; no fresh Control D capture or restored live policy proof is claimed.
Evidence, served hashes and criterion reconciliation are in
[DESKTOP-ANALYTICS.md](DESKTOP-ANALYTICS.md). Remaining R15b source criteria: none.
Existing B12 delivery/recovery acceptance remains unchanged and is not resolved
by this refinement. Tracked deferrals: none. Stage 10 remains ACTIVE.
Installed/public +3 stays unchanged; this request authorizes development, not a
new release or deployment.

Design-debt assessment: this refinement reuses the existing dashboard, chart,
map, status and typed-query boundaries. The narrow DNS series branch removes
the traffic-only metric assumption at its source; no service, provider wrapper,
cross-revision cache, extra timer or speculative framework was introduced.

## Stage 5 execution — 2026-10-08

Authorization: already_authorized by the explicit request to start Stage 5.
Stage 5 was the single ACTIVE stage and is now COMPLETE. Execution sequence:
observed context and revision-bound candidate links -> real stored-data summary,
chart and filtered detail -> complete typed query/metrics contracts and focused
edge-case checks -> real private-history reconciliation -> final verification/commit.
Use [METRICS-QUERY.md](METRICS-QUERY.md) for the concrete contract and R08/R10/R11
traceability. No later stage, elevated GlassWire read, provider write, installed
client change or delivery is authorized or needed for this stored-data workflow.
Final verification: all TailD Python contracts passed, including the actual
SQLite concurrent-commit and migrated-history boundaries. Current local READ
capture and private stored-data batch/export verification passed. No Gradle/native
build was required: inherited app/core source, pin and workflows are unchanged.

## Remaining-product reconciliation at specification creation

Stages 1–3: COMPLETE for their initial scope. Stages 4–10: NOT STARTED.
No ACTIVE implementation stage, no currently established implementation blocker
and no tracked deferral. The remaining-product specification is documented;
the remaining product is not implemented, integrated, packaged or delivered.

## Stage 4 execution reconciliation — 2026-10-08

Stages 1–4 are COMPLETE for their assigned scope. B02 is resolved and every
Stage 4 acceptance criterion above is verified. Stages 5–10 remain NOT STARTED.
There is no ACTIVE stage, unresolved Stage 4 blocker or tracked deferral. This work has not been
released, deployed or represented as a completed analytics product.

## Stage 5 final reconciliation — 2026-10-08

Stages 1–5 are COMPLETE for their assigned scope. Stage 5 has no remaining
acceptance criterion, blocker or tracked deferral. Stages 6–10 remain NOT STARTED;
there is no ACTIVE stage. R10/R11 and the R08 metrics boundary are reconciled
above; the complete R01–R18 product is not declared complete. No provider policy
acquisition, credential recovery, installed runtime/UI, release or deployment
is claimed. Verified changes are committed locally, not pushed or published.

## Stage 6 execution — 2026-10-13

Authorization: already_authorized by the request to continue TailD. Stage 6 was
the single ACTIVE stage and is now COMPLETE. Reuse the GET-only HTTP boundary, private schema-v4
snapshots and existing typed policy queries. First prove secure credential entry
-> explicit endpoint/profile selection -> verified policy reads -> timestamped
private snapshot -> existing query. Then close remaining capability/error/unknown
contracts and real-account verification. Never recover a transcript credential
for installation in the product vault. The user reminded us that the existing
READ token is already supplied: bounded on-demand validation can reuse it solely
in process memory, without persistence, argument/log exposure or scope changes.
Provider policies, source services, installed clients and background tasks stay
unchanged. Stage 7 does not start before Stage 6 closes or is genuinely parked.

## Stage 7 execution — 2026-10-13

Stage 7 is the single ACTIVE stage. First prove an unelevated owning-user
collector -> authenticated, fixed-schema read-only GlassWire pipe -> private
history -> existing query, with deterministic start/pause/resume/stop and no
overlapping source reads. Then verify opt-in acquisition cadence, scoped source
errors/catch-up, credentials and IPC ownership, interruption/disk-full behavior
and the required live lifecycle matrix. No permanent service/startup task, client
replacement, provider write, updater change or release is implied. A privileged
reader exists only to satisfy the verified source ACL boundary; it receives no
provider credential or arbitrary SQL/path/shell operation.

The actual R13 control window belongs to Stage 7 because window closure is an
existing acceptance criterion. It may reuse the retrieved Portmaster themed panel
and control primitives, with license/source notices before import. This is not
Stage 8 analytics implementation: overview metrics, explorer, charts and exports
remain NOT STARTED until Stage 7 closes. No criterion is moved merely to close it.

The October 13 user instruction separately authorizes current Portmaster layout
research now. The full Angular/shared-asset tree at bb6c444 is retrieved and its
immutable inventory/design map recorded before Stage 8 presentation work. This
research does not activate Stage 8 implementation or satisfy its UI criteria.
Replacement standing instructions were reread along with the installed
spec-gated-implementation, frontend-design and transactional-cleanup skills;
advancement blockers are distinct from justified BLOCKED execution status, and
component diagnostics are not feature acceptance validation.

## December 18 upstream maintenance

Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+88/core
cb1c4df6d9d7b5b529ae82f5ffa4f3a62c177894 (Darkaxt/tailscale PR #87: manual
LocalBackend field union with upstream machineKeySet advertisement, net/dns
ts.net host routing and OS resolver fallback, routemanager snapshots, wgengine
inactive-peer sync, StatusBuilder.MutatePeerStatus, tailscale/wf bump) and
Android 1.103.312+86/source e0fa56f79f3bff22d6a0d5718c6febb3921fe892 (core pin
only). No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261218.

## December 19 upstream maintenance
Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+89/core
20e1ddb77ed58344441e31a1890e5e33741e098b (Darkaxt/tailscale PR #88: clientupdate
distsign v2 roots, ipn backend/local, net/dns resolved, conn25, routecheck, tpm,
release/dist, Go toolchain rev) and Android 1.103.312+87/source
db06b154c2bc21839179ea023fa121215ad70d6b (Taildrop OutgoingFile uri/inlineShare
constructor fields, NavHost transition helpers with predictive back, core pin,
go.toolchain.rev). No overlay source file or VERSION.txt (1.107.0) changed, so
only core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261219.

## December 21 upstream maintenance
Stage10 remains the sole ACTIVE product stage; B12 stays open. Independently
verified prerequisite releases are TailDNS Windows 1.107.0+90/core
0997981ce84a66594e63fc6be178749c3855bd11 (Darkaxt/tailscale PR #90:
util/execqueue, plus the December 20 flake.nix-only PR #89) and Android
1.103.312+88/source 16cb58eade57a4a626557ef155f996a6bf43ab9a (core pin only).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Compact receipts: D:/Projects/TailD-support/maintenance/20261221.

## December 23 upstream maintenance
Stage10 remains the sole ACTIVE product stage; B12 stays open. Prerequisite
releases are TailDNS Windows 1.107.0+91/core
62999efb22deb4ed56f3a8a3e8500884ada9542a (Darkaxt/tailscale PR #92: DERP TLS
dial closes its connection on failure, zstd coder pooling; plus the December 22
policy-only PR #91; independently verified) and Android 1.103.312+89/source
6941d0fc498440c7c858c1b9af7f3a81ab303e69 (core pin only).
No overlay source file or VERSION.txt (1.107.0) changed, so only
core/module/checksum/overlay-pin constants advance.
Audited by Fable at core 62999ef: AUTHORIZE (0 findings fixed, 1 nit declined).
Compact receipts: D:/Projects/TailD-support/maintenance/20261223.
