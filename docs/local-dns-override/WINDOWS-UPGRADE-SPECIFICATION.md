# Windows upgrade and updates — specification

Companion of [SPECIFICATION.md](SPECIFICATION.md), which holds the shared requirements and the Windows boundary (R10).

### R21 — Transactional Windows in-place upgrade

Provide a supported Windows AMD64 upgrade that attaches the TailDNS daemon and
resolver CLI to the already-installed `Tailscale` Windows service rather than
creating a second daemon, profile or machine. Reuse the existing default named
pipe and `%ProgramData%\Tailscale` state so the machine login, node identity,
tailnet IPs and Tailnet Lock signing key remain unchanged. Do not copy, export,
log or recreate private state. The required driver and official installation
may remain as migration plumbing; do not remove the official MSI or GUI before
the TailDNS tray client and current matching daemon/CLI are running and verified.

Keep the existing service image path byte-for-byte unchanged. After verifying
release checksums, service identity, state presence and administrator context,
stop the service and atomically replace its installed `tailscaled.exe` and
`tailscale.exe` with the mutually matching current TailDNS build. Keep the
Wintun runtime and `%ProgramData%\Tailscale` state untouched. Install the
independently branded tray client and resolver companion beside them. Before
activation, retain exact hash-verified copies of both original binaries in a
narrowly owned recovery directory and record all original/replacement hashes,
the unchanged service path and prior auto-update preferences in a non-secret
deployment manifest. Disable official automatic application of updates until
R22 is verified so it cannot silently replace only part of the compatible set.
A failed activation or verification must restore both exact original binaries
and updater preferences while leaving the service path unchanged. Deliberate
rollback has the same contract and must not delete machine state.

After activation, verify the same node ID, tailnet addresses, running backend,
Tailnet Lock enabled state and local trusted signing key. Apply the explicitly
supplied Windows Control D HTTPS endpoint through the authenticated TailDNS
LocalAPI, then verify configured/applied status, a public lookup and MagicDNS.
Treat the Windows hosts-file projection as an optional single-label lookup
optimization, not a prerequisite for the VPN or DNS engine. If the existing
hosts file is explicitly read-only, preserve its contents and attributes,
skip that optional projection with a diagnostic log, and continue applying the
NRPT/interface DNS configuration. Do not clear the attribute, replace the file
or let the optional write force the backend to `NoState`. A writable hosts file
must retain the upstream update behavior, and non-read-only write failures must
remain visible failures rather than being silently ignored.

The tray client must cover connect/disconnect, login and profile switching,
current device/address access, exit-node selection and LAN access, route and DNS
acceptance, incoming-connection shielding, unattended mode, TailDNS resolver
configuration/status, update preference, version/about information, access to
the admin and detailed settings surfaces, and explicit Exit. A persistent IPN
bus watch owns the interactive backend connection. Startup is per interactive
logon and single-instance per session. A small same-binary supervisor may
restart an abnormally terminated tray child, but an explicit Exit must terminate
both processes. Do not use periodic polling or arbitrary sleeps for lifecycle
or service synchronization. The Windows tray must use the preserved official
client's actual multi-resolution connected, disconnected, exit-node-online and
exit-node-offline icon groups with recorded source hash and resource IDs rather
than visually approximating those states. A generated icon is permitted only
for a transient state for which that official binary contains no corresponding
grouped resource.

The release archive must include the tray client, installer, rollback/status path and an
automated contract covering fail-closed preconditions, state preservation,
rollback metadata, checksum enforcement and release packaging. Windows
executables remain truthfully documented as unsigned unless Authenticode
signing is added.

Acceptance: a test-first deployment contract fails before and passes after the
installer implementation; trusted validation and tag-bound release workflows
package the exact reviewed installer and binaries; independently downloaded
assets match their checksums and provenance; and the Windows PC performs an in-place
upgrade from the existing official service with no login or new machine entry.
The pre/post node ID, addresses and trusted Tailnet Lock signing key match,
official auto-update no longer applies updates, the supplied resolver is
configured and applied, public plus MagicDNS lookups pass, and the documented
rollback remains available. On the Windows PC's read-only hosts file, repeated daemon
and TailDNS tray reconnect verification must keep the backend `Running`, preserve the
file's hash and read-only attribute, and pass public plus fully qualified
MagicDNS lookups. Publish a Windows release identified as
`windows-v<upstream-version>.<sequence>` without increasing the upstream
Tailscale version component. The daemon, CLI and tray client keep
`VERSION_SHORT=<upstream-version>`; TailDNS sequence metadata is recorded
separately and in the release manifest rather than presented as a newer
official Tailscale version.

### R22 — Fork-aware Windows auto-update and upstream promotion

The TailDNS tray client's **Automatically install updates** preference is the
single user control. A TailDNS daemon must never use it to install an
official-only MSI over a fork deployment. When the TailDNS update provider is
present and verified, the existing `AutoUpdate.Apply` preference controls that
provider. Until then it remains false. Do not implement this as a blind base-URL
substitution: the upstream Windows updater expects Tailscale-specific latest
metadata, official MSI filenames/version grammar and Tailscale Authenticode.

Publish a small signed update manifest from the public TailDNS project. It must
identify the exact upstream version, positive TailDNS sequence, Windows
architecture, source revisions, installer asset URL, payload size and SHA-256,
minimum supported installed state, and signing-key identity. The client embeds
only the verification public key and project endpoint. The private manifest key
exists only in protected GitHub release secrets. Reject unsigned, malformed,
replayed, lower-sequence, wrong-architecture, wrong-upstream-base or
hash-mismatched updates without changing the installation. Logs and diagnostics
must not expose private state or resolver identifiers.

For another TailDNS sequence on the same upstream base, invoke the verified
transactional installer directly. For a newer upstream base, update only when a
matching TailDNS release is available. The update transaction replaces daemon,
CLI and TailDNS tray client as one verified set. It preserves the installed
driver when the new core declares it compatible; only an explicit driver
requirement may stage the corresponding official package after verifying its
version and Tailscale Authenticode. It must not reinstall the proprietary GUI as
a version-lock dependency. The bootstrapper must remain outside binaries being replaced,
preserve `%ProgramData%\Tailscale`, node identity, addresses and Tailnet Lock
material, and restore the last verified complete set if overlay activation fails.
Never leave a mixed daemon/CLI/tray version set classified as successful.

GitHub remains responsible for upstream discovery and trusted candidate checks.
The existing task-attached monitor must consume those results, promote core
first, refresh and promote Android/Windows candidates, create the next signed
platform releases, independently verify public artifacts and repair bounded
failures. A passing candidate is merged and released rather than merely
reported. The monitor stays quiet when current and healthy, and notifies only
on a completed release, genuine blocker or required user action. Device changes
are never automatic.

Acceptance: test-first contracts cover manifest signature and schema validation,
version/sequence ordering, same-base update, official-base transition, mixed-set
rejection, interrupted activation rollback and updater-preference mapping. A
GitHub rehearsal publishes a signed candidate manifest and independently verifies
it. The Windows PC then updates between two TailDNS Windows sequences with automatic
updates enabled while retaining the TailDNS tray connection, service path,
machine identity, Tailnet Lock signer, resolver configuration, public DNS and
MagicDNS. A rehearsed upstream-base transition verifies the official MSI before
overlay and proves failure containment. The task-attached monitor performs the
dependency-ordered promotion/release path and records its automation identity.
