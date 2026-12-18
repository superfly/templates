# Syncthing

[Syncthing](https://syncthing.net) keeps folders in sync between your devices, peer to peer, with no company in the middle. This template runs it on an always-on Machine, so your devices always have a peer to sync with, even when the others are off. It runs the official image, version 2.2.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 5 GB at `/var/syncthing`, for the settings, the database and your synced folders. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A dedicated IPv4 address** for the sync port, TCP 22000. Syncthing encrypts it end to end with its own TLS, which the shared address can't carry.
- **No public web page.** The Syncthing page, on port 8384, is reached only through `fly proxy` from your organization.

Destroying the app deletes the volume and its copy of your files. The copies on your devices stay.

## Monthly cost

About $4.94 in Ashburn (`iad`): $2.19 for the Machine, $0.75 for the volume and $2 for the IPv4 address. Outbound data is extra.

## First sign-in

1. Run `fly proxy 8384 -a <app>` and leave it running.
2. Open `http://localhost:8384`. Select **Actions**, then **Show ID**, and copy the device ID.
3. In Syncthing on your computer, select **Add Remote Device** and paste the ID. Under **Advanced**, set **Addresses** to `tcp://<app>.fly.dev:22000`.
4. Back on the server's page, accept your computer when it asks, then share a folder from your computer and accept it on the server.

## Known limits

- **The page has no password.** It is reachable only through `fly proxy` or from other apps in your organization's private network. To add one, select **Actions**, **Settings**, **GUI**.
- **Use the address `tcp://<app>.fly.dev:22000`.** Fly.io Machines send from a different address than the one they take connections on, so global discovery may not find the server. Without the address, your devices may reach it only through a slower relay.
- **TCP only.** The QUIC transport on UDP 22000 and local discovery on UDP 21027 aren't open.
- **5 GB of files.** Make the volume bigger with `fly volumes extend <volume id> -s <GB> -a <app>`.
- **One Machine only.**
- Not tested: more than a few hundred MB, file versioning, and an upgrade.

## Troubleshooting

- **The device stays "Disconnected".** Check that the address on your computer is `tcp://<app>.fly.dev:22000`, and that `fly ips list -a <app>` shows a dedicated v4 address and no shared one.
- **`localhost:8384` doesn't open.** `fly proxy 8384 -a <app>` must be running. If port 8384 is in use on your computer, run `fly proxy 18384:8384 -a <app>` and open `http://localhost:18384`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 21 s |

A Syncthing on a laptop connected straight to `tcp://<app>.fly.dev:22000` and synced a folder to the server. The files survived a restart and a redeploy. Syncing 3,104 files and 236 MB took 86 seconds and left 89 MB of 210 MB free.

The logo is [`assets/logo-only.svg`](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/assets/logo-only.svg) from the Syncthing repo.
