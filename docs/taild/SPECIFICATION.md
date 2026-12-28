# TailD: lineage and inheritance requirements

What keeps TailD a faithful derivative of TailDNS. The product itself is specified in
[ANDROID-EXPANSION-PROPOSAL.md](ANDROID-EXPANSION-PROPOSAL.md); the procedure is in
[RELEASE.md](../../RELEASE.md); status is in the repository's issues.

- **R01 Public lineage:** TailD preserves the complete TailDNS history, source,
  licenses and attribution. It is not a fresh fork of vanilla Tailscale. GitHub allows
  one fork per network, so TailD is a normal public repository and does not claim a
  fork badge. Never import signing secrets, release tags or unrelated branches.
- **R02 Automatic inheritance:** a daily and manually runnable workflow merges captured
  TailDNS main into TailD main after checks. It preserves TailD's own commits, fails on
  genuine conflicts or check failures, never force-pushes main and never publishes a
  release. No-update, successful merge, local preservation and conflict behavior are
  tested with real Git repositories.
- **R03 DNS and UI inheritance:** keep TailDNS DNS behavior and its exact shared core
  require/replace pin. Shared behavior is fixed in TailDNS or core and inherited, not
  copied here. The pin is verified against the captured upstream, with the inherited
  DNS, branding and lifecycle contracts and an unsigned Android/core build when source
  changes.
- **R04 Workflow isolation:** inherited TailDNS workflows stay disabled in TailD's
  GitHub settings, with their source kept for merges. Verification jobs have read-only
  repository authority and no production credentials. A separate promotion job may push
  only the exact checked candidate, by fast-forward from an unchanged main. New
  inherited workflow names require explicit review before promotion.
- **R05 Truthful identity:** the README describes what TailD actually does and where it
  comes from. TailD keeps the TailDNS package name and signer so that it upgrades an
  existing installation; it does not redirect installed TailDNS updates.
