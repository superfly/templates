# PhotoPrism

[PhotoPrism](https://www.photoprism.app) is your own photo library in a browser. It indexes your photos and videos, and its built-in AI tags what's in them, finds faces, and puts photos on a map. Its AI models run on your own Machine. This template runs the official community image, build 261223, with SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 2 GB, always on.
- **One volume:** 10 GB at `/photoprism`, for your originals (`/photoprism/originals`), the database, thumbnails and the AI index (`/photoprism/storage`). Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the photos on it.
- **One generated secret:** the admin password.

## Monthly cost

About $14.20 in Ashburn (`iad`): $12.70 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Outbound data is extra.

## First sign-in

1. Save the admin password from the deploy's steps. Read it later with `fly ssh console -a <app> -C "printenv PHOTOPRISM_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`. PhotoPrism takes about a minute to start after a deploy.
3. Select **Upload** and add photos. PhotoPrism imports and indexes them; faces and labels follow in the background.
4. To change the password, open **Settings**, **Account**. A changed password stays; the secret only sets the first one.

## Known limits

- **2 GB leaves room above the smallest size that passed.** 1 GB on one shared CPU held 10 clients browsing for a minute while it indexed 10 new photos, with 380 MB free. PhotoPrism's own docs ask for more memory for big imports, RAW files and video, so the template starts at 2 GB. For a very large library, raise it in `fly.toml`.
- **Indexing is slow on one shared CPU.** A big first import can take hours. `size = "shared-cpu-2x"` is faster.
- **The volume holds the photos.** To store more, extend it: `fly volumes extend <volume id> -s <GB> -a <app>`.
- **One Machine only.** The database is SQLite on one volume.
- **Some features need a PhotoPrism membership.** The library, AI labels and faces don't.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- **10 wrong passwords block an address,** which then gets one more try a minute. `PHOTOPRISM_TRUSTED_PLATFORM = "Fly-Client-IP"` in `fly.toml` makes PhotoPrism count each visitor's own address.
- Not tested: video, RAW files, the mobile web app, and WebDAV.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `fly ssh console -C "photoprism backup -i -f"` to dump the database. Copy it off with `fly ssh sftp get -R /photoprism/storage/backup`, and the photos with `fly ssh sftp get -R /photoprism/originals`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Before a large import:** raise `size` and `memory` under `[[vm]]` in `fly.toml` and deploy, and extend the Volume. PhotoPrism's docs ask for at least 2 CPU cores and 3 GB, and more for RAW files. The upload page takes up to 5 GB at a time.
- **More than a few thousand files:** this template uses SQLite, which PhotoPrism's docs call enough for a small library. For a larger one they recommend MariaDB, which this template doesn't set up.
- **Copy a library or back up a phone:** connect a WebDAV app to `https://<app>.fly.dev/originals/` with your PhotoPrism sign-in. Indexing starts a few minutes after the copy. The PhotoSync app can send an iPhone's or Android phone's pictures there.
- **Add a guest:** in `fly ssh console`, run `photoprism users add -r guest -p <password> <name>`. Without a membership, an account is an admin, who can see and delete everything, or a guest, who sees only what you share.
- **Maps and place names** send photo locations to PhotoPrism's own service. To turn both off, select **Settings > Advanced > Disable Places**, then run `fly apps restart <app>`.
- **License:** PhotoPrism's code is open source under the AGPL, but this image uses the company's own Plus License.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `PHOTOPRISM_SITE_URL` in `fly.toml` to `https://<domain>/` and deploy.

## Troubleshooting

- **The Machine stops at once, and the log says `s6-overlay-suexec: fatal: can only run as pid 1`.** PhotoPrism must run as a container. Keep `machine_config = "containers.json"` in `fly.toml`.
- **Photos are gone after a restart.** The volume isn't at `/photoprism`. The image fixes its paths there, and `PHOTOPRISM_STORAGE_PATH` or `PHOTOPRISM_ORIGINALS_PATH` in `[env]` can't move them.
- **The admin password from the secret doesn't work.** It was changed in Settings, which wins. Reset it with `fly ssh console -a <app> -C "photoprism passwd admin"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 66 s |

The generated password signed in as admin and a wrong one was refused. Uploaded photos were indexed and survived a restart, a redeploy and an upgrade from the October 29 release. 10 clients browsing for a minute gave no errors, with about 1.6 GB free.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`assets/static/icons/logo.svg`](https://github.com/photoprism/photoprism/blob/57fd77f28290c2959f168ae3eb2de22019630eb3/assets/static/icons/logo.svg) from the PhotoPrism repo.
