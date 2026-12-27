# Wallabag

[Wallabag](https://wallabag.org) is a read-it-later app that you run yourself. You save a web page, and it keeps the article's text to read later in the browser, on a phone or on an e-reader. This template runs the official image, version 2.6.19.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on, so pages you save from a phone are fetched at once.
- **One 1 GB volume** at `/var/www/wallabag/data`, for the SQLite database.
- **One generated secret,** `SYMFONY__ENV__SECRET`, which replaces the image's public default.
- **One settings file,** in `fly.toml`: Wallabag's own `parameters_addons.yml` with one more line. The line puts the key for site logins beside the database, because Wallabag can't write to the folder it uses by default.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/config` right after the deploy and sign in as `wallabag` with the password `wallabag`. Open the **Password** tab and change it. Until you do, anyone who opens the URL can sign in with it. Wallabag has no setting for the first admin.
2. Open the **User information** tab and replace the placeholder email address, `wallabag@wallabag.io`.
3. For the browser extension or a phone app, open **API clients management** in the account menu and create a client. The app asks for its ID and secret, your username and password, and `https://<app>.fly.dev`.

Sign-up is closed. To add people, open **Users management** in the account menu.

## Save paywalled articles

Wallabag can sign in to sites that you pay for. Open **Internal Settings** in the account menu, set **Enable authentication for paywalled websites** to `1`, and add each login under **Site credentials**.

## Known limits

- **One Machine only.** The data is in SQLite on one volume.
- **Some sites come in without their text.** In a test, pages from `blog.cloudflare.com` and `gnu.org` were saved as a link only. The browser extension can send the page from your browser for such sites.
- **Images load from the original site.** Leave **Download images locally** off, because Wallabag stores those files outside the volume and a deploy deletes them.
- **No email.** "Forgot your password?" needs a mail server in `SYMFONY__ENV__MAILER_DSN`.
- **Imports run in the page,** one article after another, so a list with thousands of links can time out. Split the file.
- Not tested: an update to a newer version, email, the phone apps, and the browser extension.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Then update the database. Wallabag doesn't do this by itself, and a deploy can't do it either, because the database is on the volume and only the running app reaches it:

  ```
  fly ssh console -C "su -s /bin/sh nobody -c 'php /var/www/wallabag/bin/console doctrine:migrations:migrate --env=prod --no-interaction'"
  ```

- **On an update,** also compare `parameters_addons.yml` in `fly.toml` with the new version's own file, and keep the last line.
- **Back up:** export all articles as JSON from the **Export** menu above the list, or copy the database with `fly ssh sftp get /var/www/wallabag/data/db/wallabag.sqlite`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `SYMFONY__ENV__DOMAIN_NAME` in `fly.toml` to `https://<domain>` and run `fly deploy`.

## Troubleshooting

- **Forgotten password.** Run this, with your username and a new password:

  ```
  fly ssh console -C "su -s /bin/sh nobody -c 'php /var/www/wallabag/bin/console fos:user:change-password <username> <password> --env=prod'"
  ```

- **The page has no style, or links go to another address.** `SYMFONY__ENV__DOMAIN_NAME` doesn't match the address in the browser.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 53 s |

The default login worked once, the password change stopped it, and a wrong password was refused. A stranger was sent to the sign-in page. Articles from five sites came in with their text. A Pocket export file came in with its tags. A client of the phone apps' API saved articles, and a call without a token was refused. The articles, the password and a site login survived a restart and a redeploy. The `migrate` and password commands above ran. Ten people loading the list for 30 seconds had no errors, with about 80 MB free.

The logo is [`web/img/logo-square.svg`](https://github.com/wallabag/wallabag/blob/c9c8bac6089a3266ae7fa4d1cd7e2a335ff7d955/web/img/logo-square.svg) from the Wallabag repo.
