NocoDB turns a database into tables that people edit like a spreadsheet, as a self-hosted alternative to Airtable. Teams use it for trackers, contact lists and intake forms. Developers put it on an existing Postgres or MySQL database to get an editing screen and a REST API.

## What you can do with NocoDB

- See the same records as a grid, gallery, kanban board or calendar.
- Collect records with a form, and share a view by link, with or without a password.
- Link tables, then add lookups, rollups and formulas.
- Import an Airtable base, or a CSV, Excel or JSON file.
- Send a webhook when a record changes.

## Hosting NocoDB on Fly.io

NocoDB keeps users, tables and rows in SQLite unless you give it Postgres. Its docs ask for at least 2 GB of memory.

This template runs NocoDB on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and the uploads. The launch creates the admin account. It starts with less memory than that, so raise `memory` in `fly.toml` and deploy before a team relies on it.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Close sign-up now. Until you do, anyone with the URL can make an account and their own projects. Go to **Account settings** > **Users** > **Settings** and turn on **Allow signup only using invite url**.
2. Invite people from the same **Users** page and send them the link yourself. NocoDB sends no email until you add its `NC_SMTP_*` settings.
3. Anyone with an attachment's link can open the file. To change that, set `NC_ATTACHMENT_ACCESS_CONTROL_ENABLED = "true"` under `[env]` and deploy. Old links then stop working.
4. For your own backup, open `fly ssh console` and run `node -e "new (require('node:sqlite').DatabaseSync)('/usr/app/data/noco.db').exec(\"VACUUM INTO '/usr/app/data/backup.db'\")"`. Then copy the folder with `fly ssh sftp get -R /usr/app/data`, and delete `backup.db` before the next one.
5. Before an update, read the release notes, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run NocoDB on Fly.io

- **Shared forms open at any hour,** with no wait for NocoDB to start.
- **Rows and attachments are on one Volume, encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.
- **It can edit a private database.** Postgres or MySQL in the same Fly.io organization needs no public port.

## Questions

### How do I connect my own Postgres or MySQL database?

Open a project and select **Connect External Data**. For a database on Fly.io's private network, first set `NC_ALLOW_LOCAL_EXTERNAL_DBS = "true"` under `[env]` in `fly.toml` and deploy, because NocoDB refuses private addresses by default. Set the secret `NC_CONNECTION_ENCRYPT_KEY` too, or NocoDB stores that database's password as plain text.

### I lost the admin password. How do I get back in?

Run `fly secrets set NC_ADMIN_PASSWORD=<new password>`, with at least 8 characters. NocoDB sets the admin's password to this secret at every start, which undoes a change made inside NocoDB.

### Can I move from SQLite to Postgres later?

Not with a setting alone: `NC_DB` or `DATABASE_URL` makes NocoDB start empty on the new database. Its migration tool needs a paid Business license, so choose Postgres before you add data.

### Is NocoDB free?

The Community Edition is, under the Sustainable Use License, "for your own internal business purposes or for non-commercial or personal use". You can't sell NocoDB as a service. Single sign-on, audit logs and table permissions need a paid license, which needs Postgres. Fly.io bills the Machine and the Volume.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `NC_PUBLIC_URL` in `fly.toml` to the new address and deploy, or links in emails keep the old one.

## Links

- [NocoDB website](https://nocodb.com/)
- [NocoDB source on GitHub](https://github.com/nocodb/nocodb)
- [NocoDB self-hosting docs](https://nocodb.com/docs/self-hosting)
- [NocoDB environment variables](https://nocodb.com/docs/self-hosting/environment-variables)
- [Community and paid editions](https://nocodb.com/docs/product/account-settings/cloud-enterprise-edition/community-vs-paid-editions)
- [Move from SQLite to Postgres](https://nocodb.com/docs/self-hosting/migration-guide)
