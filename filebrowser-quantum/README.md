# FileBrowser Quantum

[FileBrowser Quantum](https://filebrowserquantum.com) is a file manager in the browser. You upload, preview, edit, search and share files, and give each person their own rights. It's a maintained fork of File Browser, which was archived in September 2026. This template runs the official image, version 2.1.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts at the next visit.
- **One volume:** 10 GB at `/data`. Your files are in `/data/files`, the database in `/data/database`, and thumbnails in `/data/cache`. Destroying the app destroys the volume and the files on it.
- **One generated secret:** `FILEBROWSER_TOTP_SECRET`, which encrypts the two-factor keys in the database.
- **One settings file,** in base64 in `containers.json`. It keeps the files, the database and the thumbnails in three folders on the volume, asks for passwords of 12 characters, turns off open sign-up, gives each new person a folder of their own, and trusts only Fly.io's proxy for the visitor's address. `cacheDir` is written as `/data/files/../cache` because FileBrowser Quantum makes that path at its first start, and `/data/files` with it.

The container runs as `root`: a new volume belongs to `root`, and the image's own user can't write to it.

## Monthly cost

About $5.19 in Ashburn (`iad`) if it runs all month: $3.69 for the Machine and $1.50 for the 10 GB volume. It costs less when the Machine stops. Each extra GB is $0.15. Downloads are outbound data, which is extra.

## First sign-in

1. Read the first password. FileBrowser Quantum makes it at its first start and prints it once in the app's log, so do this soon after the launch:

   ```
   fly logs -a <app> --no-tail | grep 'initial admin password'
   ```

2. Open `https://<app>.fly.dev` and sign in as `admin` with it. The page then asks you to choose your own password.
3. Drag files into the page to upload them.
4. Add people under **Settings > User management**. Each new person gets a folder with their name, sees only that folder, and can upload, change and delete files in it. To let someone work in a shared folder, add them first, then edit them and change the folder in the **Files** row.

## Known limits

- **Keep `FILEBROWSER_TOTP_SECRET`.** With a new value, people who use two-factor codes can't sign in. It must be 32 bytes in base64, as `openssl rand -base64 32` makes. With another length, nobody can turn on two-factor codes.
- **WebDAV uses an API token as the password,** not the account's password. Make one under **Settings > API Tokens**, without customization. The address is `https://<app>.fly.dev/dav/Files/`.
- **Office files show a preview.** To edit them in the browser, you need an OnlyOffice server, which isn't in this template.
- **Some short videos get no thumbnail.**
- **One Machine only.** The database is SQLite on one volume.
- Not tested: sign-in with OIDC or LDAP, passkeys, OnlyOffice, phone apps, a library with very many files, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/gtsteffaniak/filebrowser/releases) first, and use a version that ends in `-stable`. The release notes list security fixes. Install those soon, because your files are on a public address.
- **Back up:** `fly ssh sftp get -R /data/files ./files -a <app>` copies the files. The accounts and links are in `/data/database`. Fly.io's daily snapshots, kept 5 days, hold all of it.
- **Copy a folder in:** `fly ssh sftp put -R ./photos /data/files/photos -a <app>`. The remote folder must not exist yet.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Change a setting:** the file is the `raw_value` in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. `echo '<text>' | base64 -d` shows it. Put the new text back with `base64 < config.yaml | tr -d '\n'`, then run `fly deploy`. The [settings list](https://filebrowserquantum.com/en/docs/reference/fullconfig/) has every option.

## Troubleshooting

- **The first password is gone from the log, or you forgot yours.** Set a new one, then restart the app:

  ```
  fly ssh console -a <app> -C "filebrowser user set admin --password <new password>"
  fly apps restart <app>
  ```

- **"Too many requests" at sign-in.** After several wrong passwords, FileBrowser Quantum refuses that visitor for up to 15 minutes.
- **The first page takes a few seconds.** The Machine was stopped. To keep it on, set `auto_stop_machines = "off"` and `min_machines_running = 1` in `fly.toml`, then run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 21 s |

The admin signed in with the password from the log and chose a new one. After a stop and a start, the new one worked and the first one didn't. A new person got a folder of their own, could upload there, and couldn't open the admin's files. A shared folder that the admin set for them stayed after a restart. Without a sign-in, the files, search, settings, API pages and WebDAV all gave a 401, and sign-up was refused. Uploads up to 60 MB, search, thumbnails, a folder as a zip file, and WebDAV worked. A link with a password, a link with an end date and an upload-only link with a size limit did what they should. A member with a folder of their own couldn't write, share or open anything above it. Two-factor codes worked before and after a restart. After several wrong passwords the visitor was refused, also with faked address headers. Files, accounts and links stayed after a restart, a redeploy, a stop and start, and an update from 2.1.0. With 20 visitors at once, large photos and videos, more than 200 MB of memory stayed available.

The logo is [`favicon.svg`](https://github.com/gtsteffaniak/filebrowser/blob/3c48cfa5391a9fdd42af29730b990fb7a1592c95/frontend/public/img/icons/favicon.svg) from the FileBrowser Quantum repo.
