# DbGate

[DbGate](https://dbgate.io) is a database client in the browser. It browses, edits and queries Postgres, MySQL, SQL Server, SQLite, MongoDB, Redis and more. This template runs the official image, version 7.4.0, behind one login.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again at the next visit.
- **One volume:** 1 GB at `/root/.dbgate`, for your saved connections, queries and settings. Fly.io takes a snapshot each day and keeps it for 5 days.

It asks for the password of the user `admin`. DbGate keeps it as the app secret `PASSWORD`.

## Monthly cost

At most $3.84 in Ashburn (`iad`), always on: $3.69 for the Machine and $0.15 for the volume. The Machine stops when idle, so it is usually less. Outbound data is extra.

## First sign-in

1. Open the app's URL and sign in as `admin` with the password from the deploy.
2. Select **New connection**. A database in the same Fly.io organization is at its private address, such as `<name>.flycast` for Managed Postgres or `<app>.internal` for an app. A database on the internet needs its public address.

## Known limits

- **DbGate checks the password on each sign-in.** To change it: `fly secrets set PASSWORD=<new> -a <app>`.
- **A restart or deploy signs you out.** DbGate makes a new session key each time it starts.
- **512 MB is the size.** It ran 10 queries at once of 5,000 rows each from a 200,000-row SQLite table for a minute with no errors and about 300 MB free. At 256 MB one request failed and 40 MB was free.
- **The first visit after a stop takes a few seconds,** while the Machine starts.
- **The free edition.** Some features in DbGate's docs, such as several users with roles, are in the paid Premium edition.
- Not tested: an upgrade, and a connection to Managed Postgres.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open DbGate so the Machine runs, then run `fly ssh sftp get -R /root/.dbgate`. The copy holds the key that opens your saved database passwords, so store it like a password. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **How passwords are kept:** DbGate encrypts each one with a key that sits in the same data folder, so anyone with a copy of the folder can read it. For a production database, choose **Don't save, ask for password**, and tick **Is read only** on connections you only look at.
- **Stay signed in longer:** a sign-in lasts one day. `TOKEN_LIFETIME = "30d"` under `[env]` changes that. An idle stop, a restart or a deploy also signs you out. To prevent idle stops, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy. The Machine is then billed all the time.
- **Add a login:** set a secret named `LOGIN_PASSWORD_<name>`. Every login sees the same connections.
- **Open a SQLite file:** with DbGate open, run `fly ssh sftp put <file> /root/.dbgate/<file>`, then add a SQLite connection with that path.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 26 s |

The admin signed in with the password from the launch, and a wrong password was refused. A saved connection survived a restart and a redeploy.

The logo is [`packages/web/public/logo512.png`](https://github.com/dbgate/dbgate/blob/a2b36ee098b586811c89d5dcbe454c44023ee389/packages/web/public/logo512.png) from the DbGate repo, at v7.4.0.
