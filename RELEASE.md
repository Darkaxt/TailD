# Maintaining and releasing the TailD family

How upstream changes reach the three forks, how a release is made and checked, and the
traps already hit. This is a procedure, not a log: put status in issues, history in the
release notes, and change this file in place when a step or trap changes.

## The chain

| Step | Repository | Upstream | Release tag |
| --- | --- | --- | --- |
| Core (also the TailDNS Windows client) | `Darkaxt/tailscale` | `tailscale/tailscale` | `windows-v<base>.N` |
| TailDNS (Tailscale with custom DNS) | `Darkaxt/TailDNS` | `tailscale/tailscale-android` | `v<base>.N` |
| TailD Android (the full product) | `Darkaxt/TailD` | TailDNS, by inheritance | `v<base>.N` |

Releases up to `windows-v1.107.0+91` and `v1.103.312+90` used `+N`.

- Fixes to shared behaviour land in TailDNS or core and are inherited; they are not patched only here.
- TailD for Windows was retired on 2026-12-15 and its source removed. The Windows client is
  the core release.
- `N` rises with every release and restarts at 1 when the upstream base changes, in all three
  repositories; only the Android version code never goes down. The core updater and the TailD
  publish check compare the base first. Read the current values from the published releases, not from a document.
  The Android base is the frozen `TAILSCALE_BASE_VERSION.txt`, not the validation build's version name.
- Both Android apps share one package ID and signer, so installing one silently replaces the other.
- Core has issues disabled; track core work in TailDNS.

## Rules

- Merge only an exact head whose trusted checks passed. Never bypass a check, force-push, rotate a
  signing key or change repository visibility. CI is not device validation, so do not claim it is.
- Changed behaviour is audited before it is released. Audit the source, then build once.
- Release only when the payload changes. Badge, documentation, CI, policy, `flake.nix`, k8s and
  Windows-only changes give the Android app the same payload, so merge them and let the next real
  release state the skipped range (`A -> N`). Decide by checking whether `libtailscale` imports
  the changed package and whether its build tags apply to Android.
- Keep these through every merge: local DNS and captive-portal handling, `NetworkChangeCallback`
  `meteredFallbackDelay`, `taild/IdlePause.kt`, `taild/UpdateReconnect.kt`, and remote log upload
  disabled (`remoteLogUploadEnabled`, `SetNoLogsNoSupport`). The release verifier does not check
  them; read the `android/` and `libtailscale/` diff.
- Never add a limit that deletes a user's data without an opt-in setting.
- Work in an isolated clone with the Darkaxt noreply address as `user.email`. Write files with LF.
  Run `git status` before `git add -A`: a stray `.pyc` has been committed twice.

## A maintenance cycle

1. **Compare the full range**, not only the newest upstream commit. A badge commit can sit on top of
   a real release.
2. **Core.** Use the open `automation/upstream-core` pull request, or dispatch workflow 361728634
   with `dry_run=false` (the default is a dry run). The check run's own `headSha` shows main; confirm
   in its log that it checked out the pull request's head. Merge with a merge commit, create a
   lightweight tag through the API (`gh api repos/<repo>/git/refs`), wait for the Windows release
   and verify it. When a merge touched `client/systray/systray.go`, first build `taildns-ipn` under
   another name and click its Exit item: the log must say `exiting (reason=quit)` and the supervisor
   must stop with exit code 42. Upstream's plain `systray.Quit()` there passes every test, but then
   Exit no longer closes the tray.
3. **TailDNS.** Dispatch workflow 361728677 with `dry_run=false` (by ID; the core workflow's file name
   does not exist there), wait for the checks, merge, tag and verify the same way. Before the tag,
   rewrite `docs/local-dns-override/RELEASE-NOTES.md` on main for this version: the release page
   publishes that file as it is.
4. **TailD pin.** Copy `go.mod`, `go.sum` and `go.toolchain.rev` from TailDNS main, update `CORE`,
   `CORE_MODULE` and `CORE_SUM` in `scripts/taild/core_manifest.py`, and run the suite below. Push
   this **before** the next step, or `test_reviewed_pin_matches_inherited_module` fails.
5. **Inherit.** Dispatch `taild-inherit.yml` and wait until it has promoted main before pushing again.
6. **TailD Android release**, below.

A core or TailDNS upstream conflict makes the scheduled candidate fail. Resolve it as a real merge,
fast-forward the automation branch to it, and dispatch the trusted checks. For TailDNS, merge the
resolution first and then dispatch the candidate, which then only bumps the pin.

## TailD Android release

1. Raise `TAILD_ANDROID_SEQUENCE.txt` (or set it to 1 after a base change) and add a section at the top of
   `docs/taild/ANDROID-RELEASE-NOTES.md`; it becomes the release body.
2. Get the audit, then push to main.
3. `gh workflow run taild-android-release.yml -R Darkaxt/TailD --ref main` builds the signed candidate
   (10 to 20 minutes). Check that the run's `headSha` is your commit; right after a push it can be the
   previous one.
4. Tag that commit through the API **before** publishing, or publishing fails with a 404.
5. Run the same workflow with `-f publish=true -f candidate_run=<run id>`. Do not push to main between
   the candidate and this step.
6. Verify independently from the downloaded files: normal (not draft or prerelease) release, tag at
   the source commit, asset digests and `SHA256SUMS`, package, version name and code, the pinned
   signer in `docs/local-dns-override/SIGNING.md`, the embedded core and module, and that the TailDNS
   source is contained in the release.

## Tests

- `python -B -m unittest discover -s scripts/taild -p 'test_*.py'` needs only
  Python 3.14 and Git.
- `go test ./libtailscale/trafficaudit` runs anywhere. The `libtailscale` package itself needs Android
  cgo and is excluded from CI, so its tests (`nologs_test.go`) do not run there.
- On a memory-limited machine use `go test -p=1` and `go build -p=1`. Local `go vet` of
  `libtailscale` for Android needs more than 4 GiB; the candidate build covers it.
- Known on Windows without our changes: goroutine timeouts in `ipn/ipnlocal` `TestStateMachine` and
  `TestUpdateNetmapDeltaAutoExitNode`.
- CI checks formatting: run ktfmt 0.64 with `--meta-style` on hand-merged Kotlin.

## Conflict traps

- **Inheritance conflict.** Commit the integrated file on TailD main, add a focused guard test, and
  add the exact stage blobs under the upstream commit in `REVIEWED_RECONCILIATIONS`
  (`scripts/taild/inherit.py`). A reconciliation restores whole files from TailD main, so the prepared
  files must include upstream's non-conflicting changes too. Simulate with `inherit.py` in a detached
  worktree first.
- **Navigation.** TailD keeps a flat typed `NavHost` and owns the routes that upstream made private in
  `taild/TailDRoutes.kt`. Do not call `settingsGraph` or `exitNodesGraph`; they duplicate routes.
- **Clean merges can still break.** If upstream adopts something the fork had already backported, both
  copies survive. Search the merged files for the upstream change's identifiers.
- The candidate workflow restores the fork's workflow files, so workflow conflicts never block it.
- `git checkout -b` during a merge drops the second parent, and `git merge --abort` discards
  uncommitted edits. Create the branch and commit first, and check `git log -1 --format=%P`.

## Failures that are not ours

- A transient `foojay` plugin or asset download failure: rerun the failed jobs.
- A new Go patch release: `setup-go` answers 403 until `actions/go-versions` lists it. Wait, then rerun.
- A schedule that did not fire: dispatch the workflow by hand.
