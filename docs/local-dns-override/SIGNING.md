# Fork identity and validation signing

App: **TailDNS**, package `io.github.darkaxt.taildns`; navigation scheme `taildns://navigate`. Exported VPN broadcasts use the fork package prefix. The fork does not share package identity with the official app and does not import its credentials. Both apps can be installed, but Android permits only one active VPN per user; switching or removing a VPN app is a deliberate deployment action.

Public signing certificate SHA-256:

```text
dcd0ede91eb7e0ed88a72b5289f84f8d4a61ccc22707f36378e15540b99d32e1
```

The persistent independent RSA-4096 identity was provisioned with `scripts/provision-fork-signing.ps1`. Local custody is `%LOCALAPPDATA%\TailDNS\signing`, restricted to the provisioning Windows user. `taildns.jks` is the primary key; `password.dpapi.xml` is protected by that Windows account's DPAPI. `signer.der` is public. Do not delete this directory during build cleanup or rotate it during updates.

Recovery on this Windows account: rerun the provisioning script to validate the existing key and re-upload the encrypted GitHub secrets. The script rejects a missing key/password pair rather than generating a replacement. DPAPI is account/machine-bound: migration to another machine needs a deliberate secure password/key export before losing the old account. GitHub secrets cannot be downloaded as a backup. No plaintext password copy is created.

GitHub secrets: `TAILDNS_KEYSTORE_BASE64`, `TAILDNS_KEYSTORE_PASSWORD`. Public variable: `TAILDNS_SIGNER_SHA256`. Signing jobs must compare the APK certificate to this pin. Fork pull requests cannot access these secrets.

The manual `TailDNS validation build` workflow only runs on this fork's `main`. Build/test and signing run on separate fresh runners; no repository code or build plugins run with secrets. It uploads a signed validation artifact, not a release. Validation and release builds derive the version-code base deterministically from the tagged commit time in Unix minutes, times ten; the final digit remains reserved for the Android platform variant. This keeps codes monotonic across both pipelines while reproducing the exact code for a commit.

The tag-only `TailDNS release` workflow accepts the updater-compatible pattern `vMAJOR.MINOR.PATCH.N` only in this repository and only when initiated by the repository owner. Its unprivileged job checks the exact tag target, tests the pinned Android/core sources, builds the unsigned APK and packages the Windows AMD64 companion. A separate job has release and signing access but performs no checkout and executes no repository code, Gradle plugin or packaged binary. It signs with the persistent key, verifies the certificate/package/version, checks the inert Windows archive layout, generates checksums and creates a non-draft GitHub release. A pre-existing tag or release is not overwritten.

Core provenance: `require tailscale.com` and its fork replacement must pin the same version. `scripts/fork-mkversion.sh` supplies the fork's Git history to upstream version generation, which otherwise ignores replacements. The embedded core hash must match the resolved module. For local builds, `TS_MKVERSION_OSS_GIT_CACHE` may point at the existing `Darkaxt/tailscale` checkout; otherwise an isolated `taildns-core` version cache is created. A different-origin cache is rejected, not repurposed.

Release versioning preserves upstream `VERSION_SHORT` unchanged and leaves the Go runtime's required `VERSION_LONG=<VERSION_SHORT>-t<core>-g<android>` form intact. The release-only formatter writes `TAILDNS_VERSION_NAME=<VERSION_SHORT>.N`; Android uses that value as its visible version name, and the tag is `v<VERSION_SHORT>.N`. Android `versionCode` remains separately monotonic for upgrade installation. A fork release must never increment the Tailscale major, minor or patch component merely to distinguish TailDNS builds. Releases through sequence 6 used `-taildns.N` and sequences 7 to 90 used `+N`; an installation of a `-taildns.N` release already classified as pseudo by its updater needs one direct in-place update to a corrected public APK, after which successive releases compare normally.
