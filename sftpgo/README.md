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
- **20 connections at a time from each address.** SFTP and the web pages count together, and so do connections that haven't signed in. People behind one office or home address share the 20. To change it, set `SFTPGO_COMMON__MAX_PER_HOST_CONNECTIONS` under `[env]` in `fly.toml` and deploy.
- **WebDAV and FTP are off.** SFTPGo can serve them too. They need their own ports in `fly.toml`.
- **256 MB is enough for light use.** 10 uploaders at once left about 115 MB free. For more, add memory with `fly scale memory 512 -a <app>`.
- **The volume holds the files.** Grow it with `fly volumes extend <id> -s <GB> -a <app>`.
- **One Machine only.** The data is on one volume.
- Not tested: the browser client's pages, WebDAV, FTP, two-factor sign-in and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open **Server Manager > Maintenance** and select **Backup your data**. The JSON file holds users, password hashes and settings, but no files and no host keys. Copy those with `fly ssh sftp get -R /var/lib/sftpgo`, and keep both copies private. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Set a quota for each user.** Without one, a single user could fill the Volume that also holds the database.
- **Public links:** a user can make a link to their files. To stop that, select `shares-disabled` in the user's **Web client/REST API** settings.
- **What an admin can reach:** every file, by setting a new password or by adding another user on the same folder, which the owner won't notice.
- **A lost admin password:** if it's still the one from the launch, `fly ssh console -C "printenv SFTPGO_DEFAULT_ADMIN_PASSWORD"` prints it. If you changed it, another admin can set a new one.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app. SFTP and the web pages both work on it.

## Troubleshooting

- **`sftp` warns that the host key changed.** The keys are on the volume, so they stay the same across restarts and deploys. A new volume makes new keys.
- **`sftp` can't connect.** Check that the app has a dedicated IPv4 address with `fly ips list -a <app>`. The shared address doesn't carry SFTP.
- **SFTP closes the connection for everyone, and the web pages answer 403.** The app was made from an older version of this template, where all visitors count as one address, so 20 open connections from anyone block everybody. Copy the four `PROXY` lines under `[env]` and the `handlers` line of port 22 from this template's `fly.toml` into yours, and deploy them together.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.37 | `iad` | 22 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

The admin from the deploy got an API token, and a wrong password got 401. A user added through the API uploaded a file over SFTP on port 22 with an SSH key, and got a token with its password. The file, the admin and the SSH host key were the same after a restart and a redeploy. At 256 MB, 10 SFTP clients uploading 1 MB files at once for 60 s (182 uploads) had no failures, with about 115 MB free and the check passing.

On Dec 24, with the visitor's address passed on: 25 idle connections to port 22 from one address got that address refused, and SFTP, the web pages and the API still worked from another. An SFTP file and the host key were the same after a restart and a redeploy. Copying the lines into an app made from the older version fixed it too.

The logo is [`img/logo.png`](https://github.com/drakkan/sftpgo/blob/bf7454b85bff219305f063ca8453423762a428f4/img/logo.png) from the SFTPGo repo, made smaller.
