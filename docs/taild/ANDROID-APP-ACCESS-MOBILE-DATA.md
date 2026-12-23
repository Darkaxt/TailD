# TailD Android: mobile-data blocking, new-app prompt, app-list tools

Version 1.1, 2026-12-23 (revised after the approach audit). Extends the F0 contract in
[TRAFFIC-AUDIT-AND-BLOCKING-SPECIFICATION.md](TRAFFIC-AUDIT-AND-BLOCKING-SPECIFICATION.md)
and R37 in [ANDROID-EXPANSION-PROPOSAL.md](ANDROID-EXPANSION-PROPOSAL.md). Where this
document is silent, those contracts hold (ownership journal, preflight, readback, no
automatic retry or re-block, shared-UID disclosure, 48 dp targets).

Design ideas: [Athena](https://github.com/Kin69/Athena) at 6840af2 (per-network app
toggles, install notification, pinned apps, app-list filters).

## Request

On 2026-12-23 the user asked for design ideas from Athena and then accepted the
recommended set: block an app on mobile data only, a prompt when a new app is
installed, and an easier app list. Not in scope: Wi-Fi-only blocking (needs a watcher
that runs all the time), a filtering pause, log grouping, root mode, a second VPN.

## Platform facts, proven before planning

Probed 2026-12-23 on a disposable Android 15 (API 35, Connectivity module 350820300)
emulator, calling IConnectivityManager as the shell uid, which is what Shizuku provides.
Two app uids opened TCP connections directly and sent UDP into a VpnService that, like
TailD, uses `setMetered(false)` (inherit). App A had the rule, app B did not.

| Network | A direct | A through VPN | B |
| --- | --- | --- | --- |
| Wi-Fi, unmetered | pass | pass | pass |
| Wi-Fi marked metered | refused | blocked | pass |
| Mobile data (eth0) | refused | blocked | pass |
| Mobile data -> Wi-Fi | pass | pass | pass |
| Wi-Fi -> mobile data | refused | blocked | pass |
| Mobile data, rule removed | pass | pass | pass |

- P1. Chain 12 (METERED_DENY_ADMIN): `setUidFirewallRule(12, uid, 2)` sets the
  `PENALTY_BOX_ADMIN_MATCH` bit; rule 1 clears it; clearing an absent bit throws.
  `getUidFirewallRule(12, uid)` returns 2 or 1. The chain has no on/off state:
  `getFirewallChainEnabled(12)` throws UnsupportedOperationException.
- P2. It is independent of chain 8 and of Android's own background-data restriction
  (`PENALTY_BOX_USER_MATCH`): setting and clearing either leaves the other bits.
- P3. Enforcement follows Android's metered flag per interface, tun0 included.
- P4. If the metered setting of the *connected* Wi-Fi changes while a VPN is up, the VPN
  interface can keep its old status until the network reconnects. Switching networks
  is not affected.
- P5. The rules live in kernel maps and are gone after a restart, like chain 8.

- P6. Android's own policy code also writes chain 12, yet the rule and the blocking survived
  every case on Android 15 (module 350820300) and Android 16 (API 36, module 360527520):
  app to foreground and back, Data Saver on and off, a background-data restriction added
  and removed, an in-place app update and a force stop. Direct and VPN traffic were checked
  after each step, with a second uid still passing.
- P7. Android 14 (API 34, module 340818080) has no chain 12. The getter throws
  ServiceSpecificException "Invalid firewall chain: 12" (code 22) and the setter
  IllegalArgumentException; chain 8 works as before.
- P8. While blocked on a metered network the app's DNS lookups fail as well, so a blocked
  app also stops appearing in the DNS log there.

Unproven: Samsung builds, because no writes are allowed on the user's devices. R1's
capability check and full readback decide at run time; a device that does not support it
shows that and changes nothing.

## Requirements

- **R1 Mobile-data block.** Each app row that can be blocked has a second control that
  blocks the app on mobile data only, using chain 12. Preview, journal, readback,
  reconcile, removal and refusal rules are the ones F0 defines. The full block and the
  mobile-data block are independent and each is removed only by its own control.
  A deny TailD did not set is shown as not owned and is never removed. If the platform
  lacks chain 12, the control is absent, the setup panel says so, and full blocking
  works as before.
- **R2 Honest wording.** The control says "mobile data". The review dialog says that the
  rule follows Android's metered setting: metered Wi-Fi, such as a phone hotspot, is
  blocked too, mobile data marked as unmetered is not, traffic through the TailD VPN is included,
  and after changing a connected Wi-Fi's metered setting it must reconnect (P4).
- **R3 Blocks survive app updates.** Today an app update changes the recorded
  fingerprint, so a block can neither be removed nor reconciled until a restart.
  A recorded block may be removed or reconciled when the uid, the exact package names,
  their signing certificates and first install times are unchanged; version and update
  time may differ. A reinstall, a changed signer or a changed package set still refuses.
  Creating a block still requires the exact current identity.
- **R4 Restore after a restart.** When recorded blocks of the shown profile are no longer
  in force and their apps are unchanged (R3), the list offers one "Restore blocks"
  action. Its dialog lists every app and scope; after confirmation each rule goes through
  the normal journaled write, one at a time, stopping at the first failure. Nothing is
  reapplied without that confirmation. Each write stores Android's boot count. When
  TailD's process starts and active blocks date from an earlier boot, it posts one notice
  per boot on the R5 channel, saying that the restart ended them and opening the Firewall.
  Entries from versions without a boot count get the current one at first load, so an
  upgrade never causes the notice.
- **R5 New-app prompt.** When an app that can use the network is installed for this
  user, TailD posts one notification naming it, with "Block mobile data" (when
  supported) and "Block all". Each opens the Firewall with that app's review dialog
  ready; Apply is still the user's. Several prompts collapse into one notification group.
  Whether to prompt is decided at delivery, because Android can deliver the event late:
  the app must still be installed, installed within the last 10 minutes and not already
  blocked by TailD. Tapping the notification body opens the Firewall
  searched to the app. Updates, TailD itself and apps without the INTERNET permission
  never prompt. The prompt exists only after Shizuku blocking has been set up, has its
  own Android notification channel, and has a switch in the setup panel (on by
  default). It uses a runtime receiver: no background work, no wakeups, no manifest
  receiver; while TailD's process is not running there is no prompt, and the switch says
  so. The switch row also says when Android's notification permission or the channel is off
  and opens that setting. If the app is gone or Shizuku is not connected when an action is tapped, the
  Firewall says so and changes nothing.
- **R6 Pin.** Long press on an app row pins it to the top or unpins it, with an
  accessible long-press action label and a visible pin mark. Pins are per profile and
  package, survive updates and restarts, and keep the existing order among themselves.
- **R7 Filters.** A filter menu beside search offers "Blocked only", "Hide system apps"
  and "Hide apps without network access". All are off by default, so the list is
  unchanged until used; choices persist. An active filter is visible on the button.
- **R8 Explicit empty state.** When search or filters hide every app, the list says so and
  offers one action that clears both.
- **R9 Preserved.** Existing journals decode unchanged as full blocks. No new permission,
  service, poll or alarm. The idle-pause battery behavior is untouched. Layout keeps the
  U5/U6/U8 criteria at 360 dp and font scale 1.5.

## Design

- `AppAccessScope { ALL, METERED }` with its chain and dump token. Snapshot gains
  `meteredSupported` and `meteredUids`, both part of `revision`. Request and owned entry
  gain `scope`, default ALL, so existing JSON decodes and full blocks encode as before.
  The journal key becomes (uid, scope).
- `appAccessBlockedUids(lines, scope)` reads either token from one complete dump. The
  service cross-checks every uid with the typed getter on both chains.
- Capability: below API 35 chain 12 is never called and is unsupported. From API 35,
  `getUidFirewallRule(12, …)` must answer; IllegalArgument, UnsupportedOperation or a
  ServiceSpecificException with code 22 (EINVAL) means unsupported. Any other failure is
  an error.
- `sameInstallation(old, new)` implements R3 beside the strict fingerprint.
- `AppAccessPackage` gains `system` and `internet`; neither is in the fingerprint. The local
  inventory additionally requests GET_PERMISSIONS for it.
- `AppAccessPrompt.kt`: runtime `PACKAGE_ADDED` receiver, notifications, and an explicit
  immutable `PendingIntent` to `MainActivity`. Its extras carry the package, the optional
  scope and a random token kept in TailD's private preferences. MainActivity is exported,
  so it opens the Firewall or a review only when the token matches. The public
  `taildns://navigate` link is not extended and keeps its navigate-only contract.
- `AppListTools.kt`: pure ordering and filtering plus the stored pins and filters.
  The row and dialogs move out of `AppAccessView.kt` so no file or function crosses the
  audit size limits.

Failure handling, settled by the deployment audit (#18-#29):

- Ownership ends with the boot that set the rule, or as soon as a complete read shows the rule
  gone. A deny found later is not TailD's; the old record only offers Restore, or is dropped
  by Reconcile. Only a newly confirmed write owns a rule again.
- The service throws IllegalArgumentException only before its first write; the journal then
  returns to its previous entry. Any later or unknown failure stays pending.
- No write, Restore included, starts while an outcome is pending. Restore reviews and applies
  the identities installed at review time; an app updated in between is refused.
- Each scope of a row has its own state and its own Reconcile.
- The prompt needs one successful inspection by this version, not only a started setup.
- A notification request waits for a running operation, survives activity recreation until
  answered, and shows its app whatever the filters say.
- If chain 12 cannot be read, a mobile-data record is kept and shown as such.

## Stages

| Stage | Requirements | Closes when |
| --- | --- | --- |
| S1 Policy, journal, model, service | R1, R3, R4, R9 | Source compiles with the existing UI (scope defaults to ALL); policy, journal and capability tests pass |
| S2 List, dialogs, prompt, routing | R1, R2, R4–R8 | Source reconciled; ktfmt, unit tests, lint and assemble pass |
| S3 Integrated acceptance and release | all | Emulator run below; audit AUTHORIZE; signed candidate published and verified |

S1 hands S2: `AppAccessSnapshot.meteredSupported/meteredUids`, `AppAccessScope`,
`AppAccessModel.review(identity, blocked, scope)`, `reviewRestore()`, `target` state for
R5. Each stage is built once, when its source is complete.

Unit tests: old-journal decoding; both scopes on one uid are independent; metered block
ignores chain 8's disabled state; foreign metered deny is not adopted; update keeps
removal possible while reinstall, signer or package changes refuse; dump parsing per
scope; restore candidates; pin order; each filter; prompt eligibility (update, self, no
INTERNET, not set up, switched off, late delivery, already blocked, already removed);
capability per API level and refusal type; restart notice once per boot.

Emulator acceptance (Android 15, real Shizuku, the built APK driven through its UI):
in-place upgrade from 1.103.312.67 with a live full block, which stays shown and removable
without a restart notice;
mobile-data block of a real app, traffic refused on mobile data and allowed on Wi-Fi, and
still refused after foregrounding it and toggling Data Saver; both scopes on one app, with
traffic checked after removing each; app update then removal; emulator restart, the notice,
then Restore; real install then each notification action, including a shared-uid app, one
tap with Shizuku stopped and one after the app is gone; two installs in a row; filter to
empty and clear; screenshots at 360 dp with font scale 1.0 and 1.5. On Android 14: the
mobile-data control is absent and a full block still applies, reads back and is removed.

## Review Focus

1. An app updates while blocked: the user must still be able to unblock it.
2. The phone restarts: blocks are visibly not in force and one action restores them.
3. A shared-uid app is installed or blocked from the notification: every affected app is
   listed before anything changes.
4. A tapped notification action finds Shizuku stopped or the app uninstalled.
5. A second block scope on an app that already has the other one: removal of one leaves
   the other in force and correctly shown.

## Rulings

- Ruling: notification actions open the review instead of writing in the background -
  F0 requires a reviewed change and shared uids must be disclosed - one extra tap.
- Ruling: runtime receiver only - Android 8+ does not deliver PACKAGE_ADDED to manifest
  receivers, and TailD's process runs whenever its VPN does - no prompt while it is off.
- Ruling: Android versions whose module lacks chain 12 get no mobile-data block, rather
  than the older `updateMeteredNetworkDenyList` path that has no matching readback -
  older phones keep full blocking only.
- Ruling: R3 and R4 are added to the accepted set - without them a mobile-data block
  gets stuck at the next app update and silently ends at the next restart.
- Ruling: `AppAccessView` keeps only the layout the Firewall uses; its variant without traffic
  had no caller left and is removed instead of split - none.
- Ruling: every plan finding of the approach audit (#8-#14 and both nits) is accepted; the
  document-size issues #15-#17 are maintenance and are batched into a later change.

## Ledger

| Stage | State | Evidence |
| --- | --- | --- |
| Probe | done | Table and P1-P8 above (Android 14, 15 and 16) |
| Approach audit | AUTHORIZE at ee91074 (Fable; round 1 BLOCK at 8820a2b) | #8-#14 resolved; 2 nits taken |
| S1 | done at fdc6c8a5 | AppAccessPolicyTest 10/10; existing UI compiled against it |
| S2 | done | 52 unit tests, `ktfmtCheck`, `lintVitalRelease`, `assembleDebug` pass; full `lintDebug` is not a gate and only adds style hints here |
| Deployment audit | AUTHORIZE at 614c7f08 (Astra; rounds 1 and 2 BLOCK at 024d337d and e74eecd8) | #18-#30 all accepted and fixed; #15-#17 stay maintenance |
| S3 | done | Build of the audited source: 57 tests, format, lint and assemble pass. Android 15 on that build, real Shizuku: both scopes with traffic, app update, foreign rule after a restart, refusal before the write, prompt under a filter, review kept across recreation, restart notice and Restore, dark theme, 360 dp at font scale 1.0 and 1.5. On 024d337d: upgrade from .67 with a live block, Data Saver and foreground, prompt group, shared UID, Shizuku stopped, app gone. Android 14 on that build: upgrade from .67 with a live block, removed, set again and removed with traffic checked each time, mobile-data control absent with the reason shown, new-app prompt offers only Block all. Released as v1.103.312.68 from 019b8dce (candidate run 51333421146), published files verified |
