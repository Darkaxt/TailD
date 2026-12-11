# Pathweft traffic source

From 2026-12-11 TailD reads Windows application traffic from the Pathweft network
monitor instead of GlassWire, which is no longer used. Pathweft's LocalSystem
service `PathweftNetwork` (`pathweft-netd.exe`, Pathweft 1.1.148 and later)
records traffic from Windows ETW without a driver, and serves it through a
documented, versioned local API: the named pipe `\\.\pipe\Pathweft.Network.v1`,
one JSON request and one JSON response per line (Pathweft
`docs/NETWORK-MONITOR.md`, section 5, requirement NET-08). This replaces the read
of GlassWire's private SQLite files ([GLASSWIRE-READS.md](GLASSWIRE-READS.md)).

## What TailD reads

| Operation | Use |
|---|---|
| `rows_range(start, end, limit)` | Fine-tier rows in `[start, end)`: `id`, `t`, `app`, `ip`, `port`, `proto`, `iface`, `in`, `out`, `dns`, `dns_match`; plus `truncated`, `retention_from` and the recorded `gaps` overlapping the range. |
| `apps(ids)` | Each application's `path`, `kind`, `name`, `publisher`, `version`, `sha256` and hosted `service`. |

TailD never sends Protect or any other changing operation. Every request
carries `v: 1`; a refused request, another API version or a malformed answer
stops the read before anything is stored.

## Boundary and trust

- The elevated TailD traffic reader service (`TailDReadOnlyReader`, LocalSystem)
  does the reads and passes them to the unelevated collector through its existing
  owner-authenticated pipe, as before.
- The reader requires the `PathweftNetwork` service to be registered with the
  binary `pathweft-netd.exe`. Before each request it checks that the pipe's server
  process is that running service's own process (same process id); a pipe served
  by any other process is refused. This check needs only query rights, so it also
  works unelevated.
- The Pathweft pipe also admits the user who installed Pathweft, so
  `scripts/taild/pathweft.py` works without elevation for on-demand exports
  ([LOCAL-READER.md](LOCAL-READER.md)).

## Mapping into TailD history

- One logical store: the fine tier (`pathweft-network-v1:fine`) with apps
  (`pathweft-network-v1:apps`). Its earliest retained second (`retention_from`)
  is the catalog start; older requested history is a `source-expired` gap.
- Each row keeps TailD's traffic fields: UTC second, application id and path,
  destination IP and port, `protocol_raw` (`tcp`, `udp` or `other`), inbound and
  outbound bytes. It adds `interface_class`, `dns_name`, `dns_match`,
  `application_name` and `application_service`.
- Row identity uses Pathweft's monotonic row id, which is never reused, with the
  second, app, address, port and protocol. Re-reading a window updates changed
  counters in place.
- Applications without an executable path (System, shared svchost groups,
  vEthernet guests, tunnel overhead, name-only processes) keep `application_path`
  null with an explicit `application_status`; no path is invented.
- Periods Pathweft did not record (`service_stopped`, `lost_events`, `sleep`,
  `clock_change`) become TailD `source-not-recorded` gaps, never zero traffic.

## Differences from GlassWire

- Rows are per connection-second (`byte_attribution: application-connection-second`)
  instead of GlassWire's application/destination time buckets.
- Retention follows Pathweft's fine tier (14 days by default) instead of
  GlassWire's two retained daily one-second files.
- Loopback traffic is not in the fine tier. WSL and Hyper-V guests behind NAT
  have no host socket and appear only in Pathweft's own roll-ups.
- Traffic history collected from GlassWire before the switch-over stays in local
  history under its original source until normal retention expires it.

## Privacy

Application paths, addresses, DNS names and history are private. They stay in the
owner's local history and private exports and are never published.
