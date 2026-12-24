# NocoDB

[NocoDB](https://nocodb.com) turns a database into tables you edit like a spreadsheet, with grid, form, gallery and kanban views, and a REST API for each table. This template runs the official image, version 2026.12.0, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/usr/app/data`, for the SQLite database with the users, tables, rows and uploads. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `NC_AUTH_JWT_SECRET`, which keeps people signed in after a deploy.

It asks for the admin's email and password.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open the app's URL and sign in with the admin email and password from the deploy.
2. Turn off open sign-up at once: open **Account settings**, then **Users**, then **Settings**, and turn on **Allow signup only using invite url**. Until you do, anyone who opens the URL can make an account and their own bases.
3. Create a base, then a table. To add people, invite them from **Account settings**, then **Users**.

## Known limits

- **The admin from the launch is set at each start.** A new `NC_ADMIN_PASSWORD` with `fly secrets set` changes the admin's password at the next start.
- **Open sign-up is on until you turn it off.** To start with it off, add `NC_INVITE_ONLY_SIGNUP = "true"` to `[env]` in `fly.toml` before the first deploy.
- **1 GB is the size.** It took 873 new rows from 10 writers in a minute and answered filtered reads of a 3,000-row table with no errors, with about 240 MB free. Filtered reads were slow, at about 2 a second. At 512 MB the same load ran out of memory and the Machine restarted.
- **One Machine only.** The data is in SQLite on one volume.
- **No email.** Invites and password resets by email need SMTP settings (`NC_SMTP_*`).
- **The license is NocoDB's Sustainable Use License.** You may run it for your own business or for personal use, but not sell it as a service.
- **Integrations can't reach private addresses at first.** To connect one to a private host, such as your own model server, list its range in `NC_SSRF_ALLOWED_CIDRS`.
- Not tested: a connection to an outside database, and integrations.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 12 s |

The admin signed in with the email and password from the launch, and a wrong password was refused. A stranger could sign up until invite-only sign-up was on, and was refused after. With `NC_INVITE_ONLY_SIGNUP`, a stranger was refused from the first start. A table, its row and the sign-up setting survived a restart, a redeploy and an upgrade from 2026.11.0. 10 writers and 10 readers at once for a minute gave no errors, with about 225 MB free.

The logo is [`packages/nc-gui/assets/img/brand/nocodb-logo.svg`](https://github.com/nocodb/nocodb/blob/97aaa5aee6ab5da50f1348a46f8dbb8a2640f4bc/packages/nc-gui/assets/img/brand/nocodb-logo.svg) from the NocoDB repo, at 2026.11.0.
