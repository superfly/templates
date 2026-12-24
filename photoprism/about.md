PhotoPrism is a photo and video library that you host yourself. It groups your pictures by face, labels what they show, and puts them on a map. The AI for faces and labels runs on your own server.

## What you can do with PhotoPrism

- Search for "beach" and get photos that you never tagged.
- Name a face once, and find the other pictures of that person.
- Browse a trip on a map.
- Send family an album as a secret link with an end date.
- Import old folders, sorted by date and without duplicates.

## Hosting PhotoPrism on Fly.io

PhotoPrism is a Go server with a database, a folder for your originals and a folder for thumbnails. Its docs ask for at least 2 CPU cores and 3 GB of memory, and more for RAW files and large collections. They call SQLite enough for a few thousand files.

This template runs PhotoPrism on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the photos and a SQLite database. It starts with less CPU and memory than the docs ask for, so begin with a small library.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. `fly ssh console -C "printenv PHOTOPRISM_ADMIN_PASSWORD"` shows it again.
2. Before a large import, raise `size` and `memory` under `[[vm]]` in `fly.toml` and deploy. Make room with `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID). A Volume can't shrink.
3. Select Upload and drop in photos or folders, up to 5 GB at a time.
4. For a backup, run `fly ssh console -C "photoprism backup -i -f"` to dump the database. Copy it off with `fly ssh sftp get -R /photoprism/storage/backup`, and the photos with `fly ssh sftp get -R /photoprism/originals`.
5. Before an update, run `fly volumes snapshots create <volume id>` and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. For your own domain, run `fly certs add <domain>`, point its DNS at the app, then set `PHOTOPRISM_SITE_URL` in `fly.toml` to `https://<domain>/` and deploy.

## Why run PhotoPrism on Fly.io

- **Indexing goes on after you close the tab.** The Machine stays on.
- **You can size it up for the first import,** then change `[[vm]]` back.
- **Family photos sit on an encrypted disk.** Originals and face data are on a Volume encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Does PhotoPrism send my photos to anyone?

Not with these settings. Faces and labels are found on your server. For maps and place names, it does send photo locations to PhotoPrism's own service. To turn both off, set `PHOTOPRISM_DISABLE_PLACES = "true"` under `[env]` in `fly.toml` and deploy. Pictures go to an outside AI only if you connect one.

### What is free, and what needs a membership?

The library, faces, labels, albums and sharing are free. A paid membership adds satellite and 3D maps and more account roles. PhotoPrism's code is open source under the AGPL, but this image uses the company's own Plus License. Fly.io bills the Machine, the Volume and the data sent out.

### How do I add my existing library or my phone?

Connect a WebDAV app to `https://<app>.fly.dev/originals/` with your PhotoPrism sign-in. Folder names stay, and indexing starts a few minutes after the copy. The PhotoSync app can back up an iPhone or Android phone there.

### Can my family have accounts?

Yes. Without a membership, an account is an admin, who can see and delete everything, or a guest, who sees only what you share. Add a guest with `photoprism users add -r guest -p <password> <name>` in `fly ssh console`.

### How do I reset the admin password?

Run `fly ssh console`, then `photoprism passwd admin`. The secret sets only the first password.

## Links

- [PhotoPrism website](https://www.photoprism.app)
- [PhotoPrism source on GitHub](https://github.com/photoprism/photoprism)
- [PhotoPrism docs](https://docs.photoprism.app)
- [Compare the PhotoPrism editions](https://www.photoprism.app/editions/)
- [Resize a Volume on Fly.io](https://docs.fly.io/volumes/volume-manage)
