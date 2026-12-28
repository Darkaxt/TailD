# TailDNS 1.103.312+90

- **Remove an account from this device.** Long-press an account in the account list, on its picture or its name, and choose "Remove from this device". Added by Tailscale; the removed account's own DNS setting on this device goes with it.
- Switching accounts no longer leaves an endless spinner when it fails, and it shows the right error.
- A removed account disappears from the list at once, also when the list can't be reloaded.
- Updated network libraries in the shared core.

Install it over the existing TailDNS app; accounts and settings are kept. The signing identity is unchanged.

For Windows, use the [Windows releases](https://github.com/Darkaxt/tailscale/releases). The Windows archive attached here is a legacy companion, not the supported installer.
