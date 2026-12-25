# Metabase

[Metabase](https://www.metabase.com) is an open-source tool for questions and dashboards on your own databases. This template runs the official image, v0.65.10.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for Metabase's own data: accounts, questions and dashboards.
- **Two generated secrets:** `MB_ENCRYPTION_SECRET_KEY` encrypts the database passwords you save in Metabase. `MB_SESSION_SECRET_KEY` signs the sessions.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $17.39 in Ashburn (`iad`): $13.39 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Add the database you want to ask questions about, under **Admin settings > Databases**.

## Known limits

- **Never change or lose `MB_ENCRYPTION_SECRET_KEY`.** Metabase can't read the saved database passwords without it. A new `MB_SESSION_SECRET_KEY` signs everyone out.
- **The first start needs two CPUs.** It runs 1,659 database migrations. With one shared CPU, the deploy failed after 10 minutes. With two CPUs and 1 GB, Metabase wasn't healthy in 10 minutes.
- **Each deploy takes Metabase down for about 2 minutes.** A restart right after a deploy can take 6 minutes.
- **One Machine.** Two could use more than the 20 connections that the Developer plan allows.
- **An upgrade changes the database.** Back up first: `fly mpg backup create <cluster id>`.
- **Too many wrong passwords block an address for a while.** `MB_SOURCE_ADDRESS_HEADER = "Fly-Client-IP"` in `fly.toml` makes Metabase count each visitor's own address.
- Not tested: an upgrade, a custom domain, email, a real data source, and many users.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Metabase changes its database when it starts, and the safe way back is that backup. The Developer plan keeps its daily backup for 1 day, so keep a `pg_dump` of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. For a major upgrade, go straight to the latest minor version of the major you want.
- **Keep the encryption key:** `fly ssh console -C "printenv MB_ENCRYPTION_SECRET_KEY"`. Without it, or with another key, Metabase won't start.
- **Email and Slack:** set them up under **Admin > Settings**. Until you do, no alert or subscription goes out, an invite gives you a temporary password to pass on, and only an admin can reset a password.
- **Memory:** Metabase asks for 1 GB to start, plus 2 GB and one CPU for every 20 people using it at once.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then change the site URL under **Admin > Settings > General**.

## Troubleshooting

- **The deploy fails while Metabase still starts.** Check that `[[vm]]` has two CPUs, and keep `wait_timeout = "10m"`.
- **`LockException: pg_advisory_unlock() returned false` in the logs.** Metabase reached Postgres through PgBouncer. On a plan above Developer, `MB_DB_CONNECTION_URI` must hold the direct address.
- **Accounts and dashboards are gone after a deploy.** `MB_DB_CONNECTION_URI` isn't set, so Metabase used a file on the Machine's own disk.
- **Links in alerts show the old address after you add a custom domain.** Change **Site URL** under **Admin settings > General**.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36 | `iad` | 3 min 30 s |
| Dec 15, 2026 | v0.5.34 | `sjc` | 4 min 37 s |

Setup, sign-in and 24 dashboard queries worked, and the sign-in still worked after a restart.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`metabase-logo.svg`](https://github.com/metabase/metabase/blob/29a53ee01a8bc8ccbe16112fd2531da0c02817c6/resources/frontend_client/app/instance-loading-page/img/metabase-logo.svg) from the Metabase repo.
