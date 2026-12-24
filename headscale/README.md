# Headscale

[Headscale](https://github.com/juanfont/headscale) is an open-source control server for Tailscale clients. Your laptops, phones and servers join it with the normal Tailscale app and form a private network, without a Tailscale account. This template runs the official image, version 0.29.9.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stays on, so devices can always reach it.
- **A 1 GB volume** at `/var/lib/headscale` for the database and the server's private key.
- **No secrets.** `HEADSCALE_SERVER_URL` is set to the app's URL. The other settings are in `config.yaml`, which goes with each deploy.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First device

Headscale has no web page. You manage it with its command line, through `fly ssh console`.

1. Create a user:

   ```sh
   fly ssh console -a <app> -C "headscale users create me"
   ```

2. Make a key to join a device. It works once and lasts one hour. Add `--reusable` to join several devices with one key.

   ```sh
   fly ssh console -a <app> -C "headscale preauthkeys create --user 1 --expiration 1h"
   ```

3. On the device, with Tailscale installed:

   ```sh
   tailscale up --login-server https://<app>.fly.dev --authkey <key>
   ```

4. See the devices with `fly ssh console -a <app> -C "headscale nodes list"`.

## Known limits

- **Every device can reach every other one.** There is no access policy. To limit it, add a policy file and set `policy.path` in `config.yaml`.
- **Relays are Tailscale's.** When two devices can't connect directly, their traffic, still encrypted end to end, goes through Tailscale's public DERP relays. Headscale's own relay needs UDP port 3478, which this template doesn't open.
- **Device names end in `tailnet.internal`.** Change `dns.base_domain` in `config.yaml` before you join devices.
- **256 MB is the size.** With 13 devices on the network, 10 of them joining at the same time, 144 MB stayed free. 10 clients on the health check for a minute had no failures.
- Not tested: devices behind different networks (the test devices were on one network, so they connected directly), and the Tailscale apps for phones and desktops.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Headscale won't start if you skip a minor version or go back.
- **Back up:** Fly.io's daily snapshots are kept 5 days. `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60.
- **Join a phone:** on Android, open **Settings**, then **Accounts**, and under the three dots choose **Use an alternate server**. On an iPhone, tap the account icon, then **Log in**, and in the menu choose **Use custom coordination server**. Enter the app's URL. The next page shows a `headscale auth register` command. Put your user's name in it and run it with `fly ssh console -C "<command>"`.
- **Remove a lost device:** `fly ssh console -C "headscale nodes delete --identifier <id> --force"`. `headscale nodes list` shows the ID.
- **Use an exit node:** on the device, run `tailscale set --advertise-exit-node`, then approve it with `fly ssh console -C "headscale nodes approve-routes --identifier <id> --routes 0.0.0.0/0"`. Linux also needs IP forwarding on.
- **Change `config.yaml`, or limit who reaches what:** in the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `config.yaml` and replace `raw_value` with `local_path = 'config.yaml'`, then run `fly deploy`. For a policy, write it in `policy.json`, add a second `[[files]]` block with `guest_path = '/etc/headscale/policy.json'` and `local_path = 'policy.json'`, and in the config set `path: /etc/headscale/policy.json` under `policy:`.
- **Your own domain, best before devices join:** run `fly certs add <domain>` and point its DNS at the app, then set `HEADSCALE_SERVER_URL` under `[env]` in `fly.toml` to the new address and deploy. Devices that joined earlier keep using the old address.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 19 s |

The steps above created a user and keys. Linux Tailscale clients joined with them, got addresses, and reached each other by name with `tailscale ping`. A used one-time key was refused. After a restart, a redeploy and an upgrade from 0.29.8, the devices were still listed and online, and a new device joined.

The logo is [`headscale3-dots.svg`](https://github.com/juanfont/headscale/blob/5aeae67c551d681f79e14be45eddac093c604de8/docs/assets/logo/headscale3-dots.svg) from the Headscale repo.
