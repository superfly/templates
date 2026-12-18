# SFTPGo

[SFTPGo](https://sftpgo.com) is a file server. People and scripts send and fetch files over SFTP, or in the browser on its web client, and you manage the users and their folders on an admin page. This template runs the official image, version 2.8.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stays on, so uploads work at any time.
- **One volume:** 1 GB at `/var/lib/sftpgo`, for the database, the users' files, backups and the SSH host keys. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A dedicated IPv4 address** and an IPv6 address. SFTP is raw TCP, which the shared IPv4 address doesn't carry. SFTP is on port 22, and the web pages are on HTTPS.

It asks for the admin username and password. SFTPGo makes that admin when the database is new.

## Monthly cost

$4.34 in Ashburn (`iad`): $2.19 for the Machine, $2 for the dedicated IPv4 address and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/web/admin` and sign in with the admin username and password from the deploy.
2. Add a user with a password or an SSH public key. Each user gets a folder under `/var/lib/sftpgo/data`.
3. Connect with `sftp <user>@<app>.fly.dev`, or open `https://<app>.fly.dev/web/client` and sign in as that user.

## Known limits

- **The admin password in the deploy is used once.** It makes the admin when the database is new. Change it later on the admin page.
- **WebDAV and FTP are off.** SFTPGo can serve them too. They need their own ports in `fly.toml`.
- **256 MB is enough for light use.** 10 uploaders at once left about 115 MB free. For more, add memory with `fly scale memory 512 -a <app>`.
- **The volume holds the files.** Grow it with `fly volumes extend <id> -s <GB> -a <app>`.
- **One Machine only.** The data is on one volume.
- Not tested: the browser client's pages, WebDAV, FTP, two-factor sign-in and an upgrade.

## Troubleshooting

- **`sftp` warns that the host key changed.** The keys are on the volume, so they stay the same across restarts and deploys. A new volume makes new keys.
- **`sftp` can't connect.** Check that the app has a dedicated IPv4 address with `fly ips list -a <app>`. The shared address doesn't carry SFTP.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.37 | `iad` | 22 s |

The admin from the deploy got an API token, and a wrong password got 401. A user added through the API uploaded a file over SFTP on port 22 with an SSH key, and got a token with its password. The file, the admin and the SSH host key were the same after a restart and a redeploy. At 256 MB, 10 SFTP clients uploading 1 MB files at once for 60 s (182 uploads) had no failures, with about 115 MB free and the check passing.

The logo is [`img/logo.png`](https://github.com/drakkan/sftpgo/blob/bf7454b85bff219305f063ca8453423762a428f4/img/logo.png) from the SFTPGo repo, made smaller.
