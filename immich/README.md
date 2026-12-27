# Immich

[Immich](https://immich.app) is a photo and video library with phone backup, albums, face groups and search by what is in the picture. This template runs the official images, version 4.0.1.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB, always on, with four containers: `immich` (the app), `machine-learning` (faces, objects and text in photos), `postgres` (Immich's own Postgres image, with its vector extension) and `valkey` (the job queue, saved on the volume).
- **One volume:** 10 GB at `/var/lib/postgresql`, for the photos (`immich` in it), the machine-learning models (`models`, about 3.4 GB) and the database. It grows by 10 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two secrets:** `DB_PASSWORD`, generated for the database, and `MACHINE_LEARNING_CACHE_FOLDER`, which isn't private: it is the folder for the models. The machine-learning image sets its own value, and only a secret replaces that.

Valkey and the machine-learning service listen only inside the Machine. Other apps in your organization can reach the database over the private network, and it refuses them without the password. Immich's background worker also opens one port there, with a new random number at each start. It answers 404 to every request, and Immich has no setting that closes only this port.

Destroying the app deletes the volume, with all photos.

## Monthly cost

About $28.29 in Ashburn (`iad`): $26.79 for the Machine and $1.50 for the 10 GB volume. Each extra GB of photos is $0.15, so 100 GB costs $15 a month. Outbound data is extra.

## First sign-in

1. **Open `https://<app>.fly.dev/auth/register` at once and create the admin account.** The first visitor becomes the admin. After that, the page is closed.
2. Install the [Immich app](https://docs.immich.app/features/mobile-app) on your phone, type `https://<app>.fly.dev` as the server, sign in, and choose the albums to back up.
3. For someone else, open **Administration**, **Users** and create their account. Nobody can sign up on their own.
4. To bring photos from Google Photos, use [immich-go](https://github.com/simulot/immich-go) with a Google Takeout export.

## Known limits

- **The volume stops growing by itself at 100 GB.** For more, run `fly volumes extend <volume id> -s <GB> -a <app>`. A volume can't shrink. Previews and converted videos add 10 to 20% to the size of your photos.
- **Machine learning needs a few minutes after the launch.** It downloads its models once, about 3.4 GB, at the first start and with your first photos. In the test, search by content was ready about 4 minutes after that start. After a later deploy or restart, it was ready in about 10 seconds.
- **4 GB is less than Immich's docs ask for,** which is 6 GB with machine learning on. In the test, 43 photos and videos went through every job, and at least 700 MB stayed free. With two CPUs instead of four, those jobs timed out. For a large library, set `memory = "6gb"` in `fly.toml` and run `fly deploy`, which adds $12 a month.
- **The first pass over a large library is slow.** Faces and objects are found on the CPU, two photos at a time, and videos convert there too. You can use the library meanwhile. A deploy or restart keeps the photos that still wait.
- **No email.** Invitations by email need a mail server, under **Administration**, **Settings**.
- **One Machine only.** The photos and the database are on one volume.
- Not tested: the phone apps, a library of thousands of photos, the volume growing, a restore, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Don't let this be the only copy of your photos.** Snapshots last 5 days. Copy the library to your computer with `fly ssh sftp get -a <app> --container immich -R /var/lib/postgresql/immich immich`. It also holds the database dump that Immich writes each night, in `backups`.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update two images to the same version.** Change the version and its `@sha256` digest on the `image` line in `fly.toml`. Do the same for the `machine-learning` container in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. A new tag with the old digest deploys the old version. Use a full version such as `v4.0.1`. Immich changes its database when it starts, and refuses to go back to an older version. Update the phone apps first. If the [release's Compose file](https://github.com/immich-app/immich/releases) names a new Postgres image, read its notes before you change `postgres`.
- **A new Postgres major version** also needs its number in `VALKEY_EXTRA_FLAGS`. Valkey keeps the queue in a `valkey` folder inside Postgres's own, `/var/lib/postgresql/19/docker`, the only one on the volume that its user can write to.
- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Then set the external domain under **Administration**, **Settings**, **Server Settings**, so that shared links use it.

## Troubleshooting

- **Search says it failed, or finds nothing, right after the launch.** The models are still downloading. It works in a few minutes.
- **Some photos have no faces or can't be found by content.** A deploy or restart stopped their jobs halfway. Immich tries each of these jobs once and has no setting to try again. Open **Administration**, **Job Queues**, and run **Missing** for Smart Search, Face Detection and OCR.
- **Uploads fail and the disk is full.** The volume is at its limit. Run `fly volumes extend <volume id> -s <GB> -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 56 s |
| Dec 25, 2026 | `fly launch --template`, development build | `iad` | 1 min 42 s |

The first visitor made the admin account in a browser, and a second try was refused. 42 photos and a 56 MB video were uploaded, and Immich found the ones that were uploaded twice. Face detection, text recognition and search by content finished for all of them: "waves on a beach" and "a dog" found the right photos. The photos survived a deploy and a restart. With 200 photos and 600 jobs in the queue, a restart and then a deploy lost none. About 15 that were running failed each time, and **Missing** starts those again. On the second launch, search by content found the right photos 10 seconds after a restart and 9 seconds after a deploy. 10 readers at once for 35 seconds gave no errors. The backup command copied the photos to a computer. From another Machine, the database refused a connection without the password.

The logo is [`design/immich-logo.svg`](https://github.com/immich-app/immich/blob/276e3c4d6ad2090ae82fbd530a3cef6912ecae1a/design/immich-logo.svg) from the Immich repo.
