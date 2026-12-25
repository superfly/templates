# Kutt

[Kutt](https://kutt.to) is a link shortener: it makes short links on your own address and counts how often each one is opened. This template runs the official image, version 3.2.7.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/var/lib/kutt`, for the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `JWT_SECRET`, which signs sign-in sessions.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/create-admin` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Paste a long URL on the home page to make a short link.

Sign-up is closed, and only signed-in users can make links. To add people, open **Admin** and create their accounts.

## Known limits

- **512 MB is the smallest size.** At 256 MB, Kutt runs out of memory as it starts. At 512 MB it served 10 visitors at once for a minute with no errors and 240 MB free.
- **Visits from bots and scripts aren't counted.** Kutt skips any visitor whose user agent looks like a bot, such as `curl`.
- **Email is off.** Without SMTP, password reset and email change don't work. See Update and back up.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Kutt.
- Not tested: email and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open `fly ssh console`, run `cd /kutt`, then `node -e "require('better-sqlite3')('/var/lib/kutt/data.sqlite').backup('/tmp/kutt.sqlite')"`. Copy it off with `fly ssh sftp get /tmp/kutt.sqlite`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Turn on email,** which password reset needs: set `MAIL_ENABLED`, `MAIL_HOST` and the other `MAIL_` settings from Kutt's [`.example.env`](https://github.com/thedevs-network/kutt/blob/v3.2.7/.example.env) in `fly.toml`, save the mail password with `fly secrets set MAIL_PASSWORD=<password>`, and run `fly deploy`.
- **Use a long password.** Kutt doesn't limit sign-in attempts by default.
- **See where a link goes:** add `+` to a short link. Anyone can, unless the link has a password.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `DEFAULT_DOMAIN` in `fly.toml` to the domain, without `https://`, and run `fly deploy`. New links use it, and links on the fly.dev address keep working.

## Troubleshooting

- **The Machine restarts in a loop with "Out of memory" in the logs.** It has 256 MB. Kutt needs 512 MB.
- **Short links show the wrong address.** `DEFAULT_DOMAIN` in `fly.toml` must be the app's host, such as `<app>.fly.dev`, with no `https://`.
- **A link's visit count stays at 0.** The visits came from a script or a bot. Open the link in a browser.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 35 s |

The admin account and a short link survived a restart, a redeploy and an upgrade from 3.2.6, a second admin and a stranger's sign-up were refused, and visits from a browser were counted.

The logo is [`static/images/logo-github.png`](https://github.com/thedevs-network/kutt/blob/9d1c873897c3f5b9a1bd0c74dc5d23f2ed01f2ec/static/images/logo-github.png) from the Kutt repo.
