# Cloudreve

[Cloudreve](https://cloudreve.org) is a cloud drive you run yourself: upload files in a browser, preview them, share them by link, and reach them over WebDAV. This template runs the official community image, version 4.20.0, with its SQLite database and the files on one volume.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 5 GB at `/cloudreve/data`, for the SQLite database, the settings and the uploaded files. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the files on it.
- **No secrets.** Cloudreve makes its own keys on its first start and keeps them on the volume.

## Monthly cost

About $4.44 in Ashburn (`iad`): $3.69 for the Machine and $0.75 for the 5 GB volume. Each extra GB of files is $0.15. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/session/signup` right after the deploy and create your account. The first account becomes the admin. Until you do, anyone who opens the URL can.
2. Turn off sign-ups, unless you want strangers to store files on your drive: open the **Dashboard**, then **Settings**, **User session**, and turn off **Accept new signups**. Add other people under **Users**.
3. On the dashboard's **Summary**, accept the offer to set the site URL to `https://<app>.fly.dev`. Share links and WebDAV use it.

## Known limits

- **Sign-ups are open until you close them.** Cloudreve has no setting that creates the admin or closes sign-ups at launch.
- **512 MB is the size.** It served 10 users listing folders for a minute with no errors and about 230 MB free. At 256 MB, the same load got 62 answers in a minute and the health check timed out.
- **One Machine only.** The database and the files are on one volume.
- **The volume holds the files.** To store more, extend it: `fly volumes extend <volume id> -s <GB> -a <app>`. To keep files in a bucket, add a storage policy in the dashboard.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: remote downloads (Aria2), WebDAV, email, Office previews, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** in `fly ssh console`, run `python3 -c "import sqlite3; sqlite3.connect('/cloudreve/data/cloudreve.db').backup(sqlite3.connect('/cloudreve/data/backup.db'))"` to copy the live database. Then run `fly ssh sftp get -R /cloudreve/data` on your computer for that copy, the settings and the files. To restore, use `backup.db` as `cloudreve.db`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Quotas and WebDAV:** new users get 1 GB and no WebDAV. Change both under **Groups**, in the User group. The admin group starts with 1 TB, whatever the size of the Volume. Each user then makes a WebDAV account, with its own password, under **Connect & Mount**.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Older versions of files:** Cloudreve keeps up to 10 by default, and they count toward the quota.
- **Office previews:** Word and Excel files open in Google's or Microsoft's online viewer, which fetches the file through a temporary link.
- **A lost admin password:** another admin can set a new one under **Users**, so put a second account in the Admin group now. The reset email needs a mail server.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then make it the site URL under **Settings > Basic**, because share and download links use it.

## Troubleshooting

- **Share links or WebDAV point at `localhost:5212`.** The site URL is still the default. Set it to `https://<app>.fly.dev` under **Dashboard**, **Settings**, **Basic**.
- **Strangers have accounts.** Sign-ups are still on. Turn off **Accept new signups** and delete the accounts under **Users**.
- **The Machine stops answering during uploads.** It has less than 512 MB. Set `memory = "512mb"` in `fly.toml` and deploy again.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 40 s |

The first account became the admin, a wrong password was refused, and the account and an uploaded file survived a restart and a redeploy.

The logo is [`public/static/img/cloudreve.svg`](https://github.com/cloudreve/frontend/blob/092c1f54dfbead46213fc7d389283d8528779fc9/public/static/img/cloudreve.svg) from the Cloudreve frontend repo.
