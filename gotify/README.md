# Gotify

[Gotify](https://gotify.net) is a server for push notifications. A script or service sends a message with one REST call, and the Gotify app on Android or the web page shows it at once over a WebSocket. It keeps its data in SQLite. This template runs version 3.2.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next request.
- **One volume:** 1 GB at `/app/data`, for the database, app images and plugins. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One secret,** `GOTIFY_DEFAULTUSER_PASS`, a random password for the first account, `admin`. Gotify reads it only when the database has no users yet.

## Monthly cost

About $2.34 in Ashburn (`iad`) when it runs all the time: $2.19 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Save the admin password from the launch. It shows once.
2. Open the app's address and sign in as `admin`.
3. Under **Apps**, create an app. Its token sends messages: `curl "https://<your app>/message?token=<app token>" -F "message=Hello"`.
4. Under **Clients**, or with the Android app, add each device that receives them.

## Known limits

- **A stopped Machine delays the first message.** A connected phone keeps the Machine running. With nothing connected, it stops, and the next message waits a few seconds while it starts.
- **Changing `GOTIFY_DEFAULTUSER_PASS` later does nothing.** Change the admin password in Gotify.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Gotify.
- Not tested: the Android app, plugins and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Android:** sign in to the app with your app's address, and turn off battery optimization for Gotify, or Android can stop it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** stay signed in to Gotify in a browser tab so the Machine runs. In `fly ssh console`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /app/data/gotify.db ".backup /tmp/gotify.db"`. Copy it off with `fly ssh sftp get /tmp/gotify.db`. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
- **A lost admin password:** load Gotify's page to start the Machine. In `fly ssh console`, run `cd /app && ./gotify-app user set-password admin` and type a new one. Then run `fly apps restart <app>`, because Gotify's docs warn against changing users under a running server.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 21 s |

`admin` with the password `admin` was refused, and the launch password signed in. A message sent with an app token reached a client on the WebSocket stream. The message and the app token survived a restart and a redeploy. Idle, the Machine had 152 MB of memory free.

The logo is [`gotify-logo-small.svg`](https://github.com/gotify/logo/blob/25c1d2c08894fcb0ed39c36a2816316a161c0e57/gotify-logo-small.svg) from the Gotify logo repo, under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. The original Go gopher was designed by [Renee French](http://reneefrench.blogspot.com/).
