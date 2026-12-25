# Nextcloud

[Nextcloud](https://nextcloud.com) is your own cloud storage: files that sync across your computers and phones, shared folders and links, and optional apps such as calendars and contacts. This template runs the Docker official image, version 35.0.4.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with two containers from the same image: `nextcloud`, which serves the site, and `cron`, which runs Nextcloud's background jobs every 5 minutes with the image's own `/cron.sh`.
- **One volume:** 10 GB at `/var/www/html`, for your files, the settings and the apps you add. It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Managed Postgres cluster** on the Developer plan, for accounts, shares and the file index.
- **One generated secret:** the admin password.
- **One small script,** `fly.sh`, in base64 in `containers.json`. The image runs it once, after the installation. It adds the database indexes and file types that Nextcloud otherwise asks the admin to add.

Destroying the app deletes the volume and your files. It leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $18.89 in Ashburn (`iad`): $13.39 for the Machine, $1.50 for the 10 GB volume and $4 for Postgres. Each extra GB of files is $0.15. Outbound data is extra.

## First sign-in

1. Save the admin password from the deploy's steps. Read it later with `fly ssh console -a <app> --container nextcloud -C "printenv NEXTCLOUD_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`. The first start copies Nextcloud to the volume and installs it, so it takes a few minutes.
3. To make an account for someone else, open **Accounts** in the menu under your picture. Nobody can sign up on their own.
4. Install the [desktop and phone apps](https://nextcloud.com/install/), and give each one the app's URL.
5. For calendars and contacts, open **Apps** as the admin and add Calendar and Contacts.

## Known limits

- **One Machine only.** Your files are on one volume.
- **The volume stops growing by itself at 100 GB.** For more, run `fly volumes extend <volume id> -s <GB> -a <app>`. A volume can't shrink.
- **Editing Office documents needs a document server.** Text and Markdown files open in the browser. Word and Excel files need Nextcloud Office with a separate server, which this template doesn't have.
- **No email.** Shares by email, password resets and reminders by email need a mail server. Add it in **Administration settings**, **Basic settings**.
- **2 GB is the size.** With 10 clients at once, 1.6 GB stayed free. With 1 GB, only 42 MB did.
- **No Redis.** Postgres does the file locking. Nextcloud recommends Redis for busy servers.
- **PHP accepts up to 512 MB in one upload** (`PHP_UPLOAD_LIMIT`). The web page and the apps send large files in parts. The largest file tested was 60 MB.
- **Heavy background jobs run from 1:00 to 5:00 UTC.** To move them, change `NC_maintenance_window_start` in `fly.toml` to another hour, in UTC, and run `fly deploy`.
- **Wrong passwords slow down an address.** The three proxy settings in `fly.toml` make Nextcloud count each visitor's own address, and a faked address header doesn't get around it.
- Not tested: the desktop and phone apps, the Calendar and Contacts apps, Nextcloud Talk, the volume growing, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up both parts before an update.** For the files, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. For the database, run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished.
- **Update one major version at a time.** Nextcloud refuses to start if you skip one, and it can't go back. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep a copy of your own.** Volume snapshots last 5 days, and the Developer plan keeps its daily database backup for one day. The desktop app keeps a full copy of the folders it syncs.
- **Run Nextcloud's admin tool:** `fly ssh console -a <app> --container nextcloud -C "su -s /bin/sh www-data -c 'php /var/www/html/occ status'"`. Put another `occ` command in place of `status`, such as `user:resetpassword admin`.
- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Change `OVERWRITECLIURL` under `[env]` in `fly.toml` to `"https://<domain>"` and run `fly deploy`. Then trust the domain with the `occ` command `config:system:set trusted_domains 2 --value=<domain>`.

## Troubleshooting

- **"Access through untrusted domain".** Nextcloud doesn't know the address you opened. Add it to `trusted_domains`, as above. `NEXTCLOUD_TRUSTED_DOMAINS` is read only at the first start.
- **The app takes minutes to answer after the first deploy.** It copies its files to the new volume and builds the database. Watch it with `fly logs -a <app>`.
- **The health check fails after you change it.** Nextcloud refuses a host name it doesn't know, so the check sends `Host: localhost`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 3 min 49 s |
| Dec 25, 2026 | v0.5.42 | `iad` | 3 min 28 s |

The admin signed in with the generated password. A small file and a 60 MB file were uploaded over WebDAV, and a share link opened with no sign-in. A file survived a redeploy and a restart. Nextcloud's background jobs ran from the `cron` container. Three wrong passwords counted against the visitor's own address, and none against the addresses in faked headers. 10 clients at once reading a file for 35 seconds gave no errors. On Dec 25, after a redeploy, a restart and the first background job, Nextcloud's own check, `occ setupchecks`, showed no warning and no error. The 60 MB file, the share link and the wrong passwords were tested on a first app with 1 GB, and the 10 clients on that app after it got 2 GB.

The logo is [`core/img/favicon.svg`](https://github.com/nextcloud/server/blob/f2afccfd569b7c6de0234514a321409dc238dc2a/core/img/favicon.svg) from the Nextcloud repo.
