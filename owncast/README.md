# Owncast

[Owncast](https://owncast.online) is your own live streaming server with chat. You stream to it from OBS or any RTMP app, and viewers watch in the browser at your app's address. This template runs the official image, version 0.3.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 5 GB at `/app/data`, for the settings database, chat and the live video segments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A dedicated IPv4 address.** OBS sends video over raw TCP on port 1935, which Fly.io's shared IPv4 can't carry.

## Monthly cost

About $6.44 in Ashburn (`iad`): $3.69 for the Machine, $0.75 for the volume and $2 for the IPv4 address. Video to viewers is billed as outbound data: one viewer at the default quality uses about 0.5 GB an hour.

## First sign-in

1. **Change the admin password and the stream key now.** Both start as `abc123`, which anyone can look up. Open `https://<app>.fly.dev/admin` and sign in as `admin` with `abc123`. Under **Configuration**, **Server Setup**, set a new admin password, then replace the default stream key.
2. In OBS, choose **Settings**, **Stream**, **Custom**. Set the server to `rtmp://<app>.fly.dev/live` and the stream key to your new key.
3. Start streaming, then open `https://<app>.fly.dev` to watch.

## Known limits

- **CPU:** Owncast re-encodes the stream. A 720p stream used about 40% of one CPU, more than a shared CPU guarantees over hours, so a long stream may stutter. Turning on passthrough under **Configuration**, **Video** skips the re-encode; it was not tested here. `fly scale vm performance-1x -a <app>` gives a full CPU.
- **One Machine only.** Settings and chat are SQLite on one volume.
- Not tested: an upgrade, and streams longer than 2 minutes.

## Troubleshooting

- **OBS can't connect.** Check that `fly ips list -a <app>` shows a dedicated `v4` address, and that the stream key is the new one. The log says `invalid streaming key` for a wrong key.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 23 s |

The admin signed in with `abc123` and changed the password and the stream key; afterwards `abc123` got 401. A stream with the old key was rejected. A 720p test stream with the new key went live, and the HLS segments played back. During the stream, 49 playlist requests a second for 30 seconds all answered 200, and the Machine kept 225 MB of 460 MB free. The password and stream key survived a restart and a redeploy.

The logo is [`web/assets/images/logo.svg`](https://github.com/owncast/owncast/blob/4b09a1b11693977400fb6f6cb06a7b9891bdca6d/web/assets/images/logo.svg) from the Owncast repo.
