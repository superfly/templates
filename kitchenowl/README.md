# KitchenOwl

[KitchenOwl](https://kitchenowl.org) keeps a household's shopping lists, recipes, meal plan and shared expenses, with apps for phones and the web. This template runs the official all-in-one image, version 0.9.1.

## What it creates

- **One Machine:** `shared-cpu-2x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and the photos. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `JWT_SECRET_KEY`, which signs the sign-ins. Changing it signs everyone out.

`wsgi.ini` in this folder is the web server's settings file from KitchenOwl 0.9.1, with two lines changed. They keep the internal port 5000 inside the Machine. In the image's own file, every app in your Fly.io organization can reach that port, with no password. Each deploy copies the file to `/usr/src/kitchenowl/wsgi.ini`.

## Monthly cost

About $4.54 in Ashburn (`iad`): $4.39 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. **Open `https://<app>.fly.dev` at once and create your user.** The first visitor becomes the admin. After that, nobody can sign up.
2. Create a household, and choose if it uses the meal planner and the balances.
3. For each person, open **Settings**, **Users**, and choose **Add user**. Then add the person to your household with **Add member**.
4. Install the app from [Google Play](https://play.google.com/store/apps/details?id=com.tombursch.kitchenowl) or the [App Store](https://apps.apple.com/app/kitchenowl/id1557453670). Type `https://<app>.fly.dev` as the server, and sign in.

## Known limits

- **Ingredient detection reads English.** When you import a recipe from a web page, other languages need an AI provider's key, with `LLM_MODEL` and the key as in [KitchenOwl's docs](https://docs.kitchenowl.org/latest/self-hosting/ingredient_parsing/). Then the recipe text goes to that provider.
- **Some sites refuse the import.** Copy the recipe by hand there.
- **Keep two CPUs and the swap.** With 10 people at once and three recipe imports, about 75 MB stayed free and nothing failed. On one CPU, a restart after that load took more than 4 minutes, against 42 seconds on two. The swap is for the management command, which starts a second copy of the app.
- **No email.** Password resets by email need the `SMTP_*` settings. Reset a password with the command below.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: the phone apps, email, AI providers, sign-in through an identity provider, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. KitchenOwl changes its database when it starts, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Check [KitchenOwl's own `wsgi.ini`](https://github.com/TomBursch/kitchenowl/commits/main/backend/wsgi.ini) for changes since 0.9.1, and make the same ones in this template's copy. After a dashboard launch, that copy is the `raw_value` under `[[files]]` in the saved `fly.toml`. Edit it there, or move its text into `wsgi.ini` and replace `raw_value` with `local_path = 'wsgi.ini'`.
- **Keep a copy of your own.** Copy the database first, then the folder: `fly ssh console -C "python -c \"import sqlite3; sqlite3.connect('/data/database.db').backup(sqlite3.connect('/data/backup.db'))\""`, then `fly ssh sftp get -R /data kitchenowl`. `backup.db` is the safe copy of the database, and `upload` holds the photos.
- **Restore that copy,** also into a new app from this template. It replaces everything in the app:

```sh
fly ssh sftp put kitchenowl/backup.db /data/restore.db
fly ssh sftp put -R kitchenowl/upload /data/restore-upload
fly ssh console -C "python -c \"import sqlite3; sqlite3.connect('/data/restore.db').backup(sqlite3.connect('/data/database.db'))\""
fly ssh console -C "sh -c 'cp -r /data/restore-upload/. /data/upload/ && rm -r /data/restore-upload /data/restore.db'"
fly apps restart <app>
```

- **Forgotten password:** run `fly ssh console -C "sh -c 'cd /usr/src/kitchenowl && gosu kitchenowl python manage.py'"`. Choose **Manage users**, **Update user**, type the username, and choose **Update password**.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then type the new address in the phone apps.
- **More space for photos:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **The page asks you to create a user, but you had one.** The volume isn't mounted at `/data`. Check `[[mounts]]` and `fly volumes list`.
- **The list doesn't update on another phone.** Something on that network blocks WebSockets. Try mobile data.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 28, 2026 | v0.5.41 | `iad` | 51 s |

The launch ran in a development build of flyctl, and the rest in v0.5.41. The first visitor made the admin, and a second try was refused, as was a sign-in token made with the image's default key. A list, a recipe with a photo and an expense survived a redeploy and a restart. An item added in one session reached another in under a second. Another app in the organization couldn't connect to port 5000, also after the redeploy and the restart. 10 people at once for 35 seconds gave no errors, with about 250 MB free. The backup copy opened on a computer, and the management command started. On Dec 29, a backup went into a second new app, and its user, list, recipe, photo and expense were all there. Tested on Dec 25, before `wsgi.ini` was added: a browser, a recipe imported from a web page, and a password changed with the management command.

The logo is [`docs/docs/img/logo.png`](https://github.com/TomBursch/kitchenowl/blob/fce44b6e7200100d0258f46e1ac7ca2c2a059160/docs/docs/img/logo.png) from the KitchenOwl repo.
