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
2. Create a project, then a table.
3. To add someone, open **Admin Panel**, then **User Management**, and select **Invite User**. Send them the link it shows, which works for 24 hours, and add them to a project, or they see nothing. Nobody can sign up without an invite.

## Known limits

- **The admin from the launch is set at each start.** A new `NC_ADMIN_PASSWORD` with `fly secrets set` changes the admin's password at the next start.
- **Sign-up is by invite only,** because `NC_INVITE_ONLY_SIGNUP = "true"` is in `[env]`. To open it, go to **Admin Panel**, then **Settings**, and turn off **Allow signup only using invite url**.
- **1 GB is the size.** It took 873 new rows from 10 writers in a minute and answered filtered reads of a 3,000-row table with no errors, with about 240 MB free. Filtered reads were slow, at about 2 a second. At 512 MB the same load ran out of memory and the Machine restarted.
- **One Machine only.** The data is in SQLite on one volume.
- **No email.** Invites and password resets by email need SMTP settings (`NC_SMTP_*`).
- **The license is NocoDB's Sustainable Use License.** You may run it for your own business or for personal use, but not sell it as a service.
- **Integrations can't reach private addresses at first.** To connect one to a private host, such as your own model server, list its range in `NC_SSRF_ALLOWED_CIDRS`.
- Not tested: a connection to an outside database, and integrations.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the release notes first.
- **Back up:** open `fly ssh console` and run `node -e "new (require('node:sqlite').DatabaseSync)('/usr/app/data/noco.db').exec(\"VACUUM INTO '/usr/app/data/backup.db'\")"`. Then copy the folder with `fly ssh sftp get -R /usr/app/data`, and delete `backup.db` before the next one. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **More memory:** NocoDB's docs ask for at least 2 GB. Raise `memory` under `[[vm]]` in `fly.toml` and deploy before a team relies on it.
- **Connect your own Postgres or MySQL:** open a project and select **Connect External Data**. For a database on Fly.io's private network, first set `NC_ALLOW_LOCAL_EXTERNAL_DBS = "true"` under `[env]` in `fly.toml` and deploy. Set the secret `NC_CONNECTION_ENCRYPT_KEY` before you connect, and never change it. Without it, NocoDB stores that database's password as plain text. Don't use `fly mpg attach`: its `DATABASE_URL` makes NocoDB itself start empty there.
- **SQLite or Postgres for NocoDB's own data:** choose before you add data. `NC_DB` or `DATABASE_URL` makes NocoDB start empty on the new database, and its migration tool needs a paid Business license.
- **Attachments:** anyone with an attachment's link can open the file. To change that, set `NC_ATTACHMENT_ACCESS_CONTROL_ENABLED = "true"` under `[env]` and deploy. Old links then stop working.
- **A lost admin password:** `fly secrets set NC_ADMIN_PASSWORD=<new password>`, with at least 8 characters. NocoDB sets the admin's password to this secret at every start, which undoes a change made inside NocoDB.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `NC_PUBLIC_URL` in `fly.toml` to the new address and deploy, or links in emails keep the old one.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 6 s |

The admin signed in with the email and password from the launch, and a wrong password was refused. A stranger was refused from the first start, and a person with an invite could join. A table, its row and the sign-up setting survived a restart, a redeploy and an upgrade from 2026.11.0. 10 writers and 10 readers at once for a minute gave no errors, with about 225 MB free.

The logo is [`packages/nc-gui/assets/img/brand/nocodb-logo.svg`](https://github.com/nocodb/nocodb/blob/97aaa5aee6ab5da50f1348a46f8dbb8a2640f4bc/packages/nc-gui/assets/img/brand/nocodb-logo.svg) from the NocoDB repo, at 2026.11.0. NocoDB and the NocoDB trademark are trademarks of NocoDB Inc doing business as NocoDB.
