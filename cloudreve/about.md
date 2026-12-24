Cloudreve is a cloud drive you host yourself. People sign in to upload, preview and share files in a browser, and each account has a storage quota. The community edition is open source under the GPL-3.0 license, and a paid Pro edition adds single sign-on and activity logs.

## What you can do with Cloudreve

- Share a file or a folder by link, with a password or an end date if you want. Whoever opens it needs no account.
- Give a family or a team their own accounts, with a quota for each group.
- Play video and music, read PDF and ePub files, and edit text in the browser. Word and Excel files open in Google's or Microsoft's online viewer, which fetches the file through a temporary link.
- Go back to an older version of a file. Cloudreve keeps up to 10 by default, and they count toward the quota.
- Keep files in an S3-compatible bucket instead of on the server, with a storage policy.

## Hosting Cloudreve on Fly.io

Cloudreve is one process with a web port. It keeps its SQLite database, its settings file and the uploaded files in one data folder.

This template runs Cloudreve on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/session/signup` on your app and create your account right away. The first account becomes the admin, whoever makes it.
2. Open the Dashboard. When it asks you to confirm the site URL, select "Set as primary site URL". Until then, download and share links point to `localhost` and don't work.
3. Sign-up stays open to everyone. To close it, turn off "Accept new signups" under Settings > User session, then add people under Users.
4. New users get a 1 GB quota and no WebDAV. Change both under Groups, in the User group.
5. For a backup, first copy the live database: in `fly ssh console`, run `python3 -c "import sqlite3; sqlite3.connect('/cloudreve/data/cloudreve.db').backup(sqlite3.connect('/cloudreve/data/backup.db'))"`. Then, on your computer, run `fly ssh sftp get -R /cloudreve/data` to download that copy, the settings and the files. To restore, use `backup.db` as `cloudreve.db`.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Cloudreve on Fly.io

- **Shared links open at any hour.** The Machine stays on.
- **Files sit on an encrypted disk in the region you pick.** The uploads and the database are on a Volume encrypted at rest. Fly.io snapshots it daily and keeps each snapshot for 5 days.

## Questions

### How big a file can I upload to Cloudreve?

Cloudreve sets no limit by default, so the user's quota and the free space on the Volume decide. The quota doesn't follow the size of the Volume: the admin group starts with 1 TB. To add space, run `fly volumes extend <volume id> -s <size in GB>`. A Volume can't shrink.

### Can the Cloudreve admin see everyone's files?

Yes. An admin can open any file under Files in the Dashboard.

### Can I use Cloudreve from my computer or phone?

Yes, in the browser or over WebDAV. An admin first turns on WebDAV for the user's group. Then make a WebDAV account, with its own password, under Connect & Mount. The iPhone app needs a paid subscription, and the Windows sync client the Pro edition.

### What if I lose the Cloudreve admin password?

Another admin can set a new one under Users, so put a second account in the Admin group now. The reset email needs a mail server.

### Can I use my own domain for Cloudreve?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then make it the site URL under Settings > Basic, because share and download links use it.

## Links

- [Cloudreve website](https://cloudreve.org)
- [Cloudreve source on GitHub](https://github.com/cloudreve/cloudreve)
- [Cloudreve docs](https://docs.cloudreve.org/en/)
- [Storage policies](https://docs.cloudreve.org/en/usage/storage/)
- [Manage Fly Volumes](https://docs.fly.io/volumes/volume-manage)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
