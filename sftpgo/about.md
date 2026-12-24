SFTPGo is a file server for SFTP, with a web page for the same files. An admin gives each user a folder, a quota, and a password or an SSH key. The community edition is open source under the AGPLv3 license. A paid Enterprise edition adds document editing, PGP encryption and antivirus scanning.

## What you can do with SFTPGo

- Give a client, a partner or a backup script an SFTP account that sees only its own folder.
- Share one folder between several users with a virtual folder.
- Let people upload and download in the browser, and send share links with a password, an end date or a download limit.
- Keep a user's files in an S3-compatible bucket, Google Cloud Storage or Azure Blob Storage instead of on the server.
- Call a webhook when a file arrives, with a rule in the Event Manager.

## Hosting SFTPGo on Fly.io

SFTPGo is one process with an SFTP port and a web port. It needs a disk for its SQLite database, the users' files and its SSH host keys.

This template runs SFTPGo on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for all three. SFTP has a dedicated IPv4 address, billed monthly, and the web pages are on HTTPS. FTP and WebDAV are off.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/web/admin` on your app and sign in with the admin name and password from the launch. Turn on two-factor sign-in.
2. Add a user under Users, with a password or a public key. Set a quota too: without one, a single user could fill the Volume that also holds the database.
3. The user connects with `sftp <user>@<app>.fly.dev`, or signs in to the web page at `/web/client`.
4. For a backup, open Server Manager > Maintenance and select "Backup your data". The JSON file holds users, password hashes and settings, but no files and no host keys. Copy those with `fly ssh sftp get -R /var/lib/sftpgo`, and keep both copies private.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run SFTPGo on Fly.io

- **SFTP is on its usual port, 22.**
- **A nightly upload script finds the server running.** The Machine stays on.
- **Files and password hashes are on a Volume encrypted at rest.** Fly.io snapshots it daily and keeps each snapshot for 5 days.

## Questions

### Who can get into SFTPGo?

Only users that an admin adds. A user can also make a public link to their files. To stop that, select `shares-disabled` in the user's "Web client/REST API" settings. An admin can reach every file: by setting a new password, or by adding another user on the same folder, which the owner won't notice.

### How many people can use SFTPGo at once?

About 20 connections, counting strangers who haven't signed in. SFTPGo allows 20 for each IP address, and here every visitor has Fly Proxy's address, so one stranger can block SFTP and the web pages for everyone. To raise it, set `SFTPGO_COMMON__MAX_PER_HOST_CONNECTIONS` under `[env]` in `fly.toml` (`0` means no limit) and deploy. Leave automatic blocking off, because it would block everyone too.

### How big a file can I send to SFTPGo?

The user's quota and the free space on the Volume decide. To add space, run `fly volumes extend <volume id> -s <size in GB>`. A Volume can't shrink.

### What if I lose the SFTPGo admin password?

If it's still the one from the launch, `fly ssh console -C "printenv SFTPGO_DEFAULT_ADMIN_PASSWORD"` prints it. If you changed it, another admin can set a new one.

### Can I use my own domain for SFTP and the web page?

Yes, for both. Run `fly certs add <domain>` and point its DNS at the app.

## Links

- [SFTPGo website](https://sftpgo.com)
- [SFTPGo source on GitHub](https://github.com/drakkan/sftpgo)
- [SFTPGo docs](https://docs.sftpgo.com/latest/)
- [Two-factor sign-in](https://docs.sftpgo.com/latest/tutorials/two-factor-authentication/)
- [Public network services on Fly.io](https://docs.fly.io/networking/services)
- [Manage Fly Volumes](https://docs.fly.io/volumes/volume-manage)
