# Safe upstream update pipeline

TailDNS separates detection, candidate integration, validation, signing and
release. An upstream change never replaces the last verified release merely
because it merged or compiled.

## Daily flow

1. The shared-core fork checks canonical `tailscale/tailscale` first. When its
   `main` branch is behind, it composes
   `automation/upstream-core` and opens or updates a pull request. It does not
   execute merged upstream code and has no signing secret.
2. The Android fork later checks canonical `tailscale/tailscale-android` and
   the reviewed head of `Darkaxt/tailscale:main`. It composes
   `automation/upstream-candidate`, updates the exact Go-module pin when needed,
   and opens or updates a pull request.
3. The updater explicitly dispatches a trusted default-branch check for the
   exact candidate ref. Candidate code executes with read-only repository
   access and no signing or release authority. The checks cover the affected
   core suites, Android formatting/tests/release assembly, and Windows
   cross-compilation. A candidate-branch push trigger also validates later
   human fixes without granting write or secret access.
4. The task-attached monitor reviews exact heads and passing checks, promotes
   core before Android, then creates the next owner-controlled release tag on
   the exact merged Android commit. The tag-bound workflow alone receives the
   signing identity and publication permission. The monitor independently
   downloads and verifies the release; it never controls a device. The release
   keeps upstream `VERSION_SHORT` unchanged and appends only the numeric TailDNS
   release count as `.N`. The count restarts at 1 whenever `VERSION_SHORT`
   changes; only the Android version code always rises.

The core schedule is 02:17 UTC daily and the Android schedule is 04:17 UTC
daily. Manual dry runs detect and compose locally but deliberately push no
branch or pull request.

## Failure containment and recovery

The detector permits automatic Go toolchain selection only while tidying and
inspecting the newly pinned, reviewed core module. This lets a core Go patch
upgrade update the Android `go` directive before the trusted candidate and release
jobs select their toolchain from `go.mod`. The exact module pin/replacement and
fork Go revision synchronization remain checked.

A merge conflict, module-resolution failure, test failure or build failure
leaves the current `main`, persistent signing key and published release
unchanged. Never bypass a failing check, expose signing secrets to the
candidate, or tag the candidate directly.

To recover, inspect the failed run and candidate diff, fix only the bounded
compatibility problem on the automation branch, and rerun its read-only checks.
If the candidate is unsuitable, close the pull request and delete only its
`automation/upstream-*` branch. Rerunning the detector recreates the branch from
the current trusted base. Rollback of a mistakenly merged but unpublished
candidate uses an ordinary reviewed revert; the last release remains available.

Signing continuity is independent of the updater. The certificate and recovery
procedure in [SIGNING.md](SIGNING.md) remain authoritative. A new upstream
revision does not authorize key rotation, silent acceptance-criteria changes,
automatic device mutation or a release.

## Release order

Merge the checked core candidate, publish and independently verify
`windows-v<VERSION_SHORT>.N` from that exact core commit, then refresh and merge
the Android candidate and publish and verify `v<VERSION_SHORT>.N`. A failure
leaves the last verified releases in place. The scheduled run never installs
anything on a device, rotates the signer or changes a tailnet registration.
