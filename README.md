# TailD

Your tailnet and DNS decisions, on Android.

TailD expands **TailDNS** (Tailscale with custom DNS support) with **Control D history
and incident management**, a private seven-day **Dashboard** and an optional app
**Firewall**. It is one native Android app and follows the system's light/dark mode.

[Downloads](https://github.com/Darkaxt/TailD/releases) ·
[Install and upgrade notes](docs/taild/ANDROID.md) ·
[Issues](https://github.com/Darkaxt/TailD/issues)

## What TailD brings together

| Area | What you can do |
|---|---|
| Tailscale | Searchable device list with addresses, owner, OS, routes and last contact; exit node, DNS and connection controls; TailDrop and observed activity history. |
| Control D | Recent DNS decisions with reasons, Allow/Block on a decision, and rule, filter, service and profile-option changes with verified readback. |
| Firewall | Received and sent traffic per app for the last day, hourly charts, destinations and DNS evidence. Optional app blocking through Shizuku, including on mobile data only. |
| Dashboard | DNS totals and trends, an offline geography map, app traffic with estimated domains, and private export. |
| Custom DNS | Everything TailDNS adds: a custom resolver or Follow Android, per account, with captive-portal handling. |

Recording is optional and off by default, and history stays on the device for seven
days. Reading Control D needs a READ token; changing its policy needs a separate Write
token. Neither recording nor opening a page changes VPN, DNS or firewall settings.

## Honest metrics by design

- A DNS decision is not a connection or a transferred byte.
- Traffic is measured inside the Tailscale VPN. Traffic that bypasses it is not seen, and missing coverage is not zero activity.
- Bytes per domain are estimates: every name that recently resolved to the contacted address gets an equal share.
- The country of a DNS answer is not a measured route or the device's location.
- Failed and unknown provider actions are not silently counted as allowed.

## Built on TailDNS, kept in sync

TailD is a public, history-preserving derivative of
[Darkaxt/TailDNS](https://github.com/Darkaxt/TailDNS), with the shared core pinned
through [Darkaxt/tailscale](https://github.com/Darkaxt/tailscale). TailDNS stays a
separate product with [its own releases](https://github.com/Darkaxt/TailDNS/releases).
For Windows, use the [TailDNS client](https://github.com/Darkaxt/tailscale/releases);
TailD no longer has a Windows app, and its old Windows releases remain only as history.

The daily **Inherit TailDNS improvements** workflow checks the exact candidate and
core pin, preserves TailD's own changes and promotes passing history to main. Failed
checks or conflicts stop promotion; main is not force-pushed. Inheritance itself does
not publish releases or install updates on devices. GitHub allows one fork per
network, so this repository preserves Git history without a fork badge.

## Documentation

- [Install, upgrade and scope](docs/taild/ANDROID.md)
- [Product specification](docs/taild/ANDROID-EXPANSION-PROPOSAL.md)
- [App traffic and blocking](docs/taild/TRAFFIC-AUDIT-AND-BLOCKING-SPECIFICATION.md) and [mobile-data blocking](docs/taild/ANDROID-APP-ACCESS-MOBILE-DATA.md)
- [Lineage and inheritance requirements](docs/taild/SPECIFICATION.md)
- [Maintaining and releasing](RELEASE.md)
- [Inherited Android build reference](docs/INHERITED-ANDROID.md)

## Attribution and license

TailD is an independent community fork, not an official Tailscale product or
endorsed by Tailscale, Control D or Safing.

Original Tailscale code retains its [BSD 3-Clause license](LICENSE). The offline map
derives from [Safing Portmaster](https://github.com/safing/portmaster) data under
[GPL-3.0](android/src/main/assets/taild-map-license.txt); all bundled notices are in
[taild-notices.txt](android/src/main/assets/taild-notices.txt).
Tailscale and other product names remain their owners' trademarks. WireGuard is a
registered trademark of Jason A. Donenfeld.

Contributions require Developer Certificate of Origin `Signed-off-by` lines.
