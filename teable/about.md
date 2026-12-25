Run your team's data in something better than a shared spreadsheet, without paying for each seat or counting rows. [Teable](https://teable.ai) is an open source no-code database that you host yourself, and a self-hosted alternative to Airtable. It looks and feels like a spreadsheet, but every table is a real Postgres table, so it stays quick as the rows pile up and your other tools can read it with plain SQL. Link records between tables, collect entries with a form, and see the same data as a grid, a kanban board, a gallery or a calendar.

This template runs Teable on Fly.io with its own Postgres database, Redis, a disk for attachments and an HTTPS address, ready for your first table a few minutes after you choose Deploy.

## What you can do with Teable

- **Replace the spreadsheet everyone is afraid to touch.** Import the CSV or Excel file, give each column a real type, and let the whole team edit it at the same time.
- **Run a CRM that fits you.** Link companies, contacts and deals, and drag each deal across a kanban board as it moves.
- **Collect answers without copying them.** Share a form for job applications or event sign-ups, and each reply lands as a row.
- **Plan content on a calendar.** Give each post a date and a status, and switch between the calendar, the board and the grid.
- **Settle who changed what.** Comment on a record, look through its history, and undo a mistake.
- **Check the numbers from your phone.** Teable's iPhone and Android apps can sign in to your own server.
- **Build on your own data.** Read and write every table over the API, or point a dashboard tool at the Postgres database underneath.

## Teable compared with other tools

### Teable vs Airtable

Airtable is the hosted service that made this kind of tool popular, with a large template gallery, many integrations and a polished interface builder. Its plans are priced by seat and limit how many records each base can hold. Teable feels familiar to anyone who has used it, sets no price per person when you host it, and leaves the size of a table to your database. Pick Airtable if you want its integrations and nothing to run. Pick Teable if seats and record limits are what hurts.

### Teable vs NocoDB

NocoDB is the other well-known Airtable alternative to host yourself, and its strength is existing data: connect a Postgres or MySQL database you already have, and it becomes a spreadsheet. Teable is made for tables you start in Teable, with live collaboration, record history and undo built around them. Pick NocoDB to put a friendly face on a database you already run. Pick Teable to start fresh and work in it as a team. Fly.io has a template for each.

### Teable vs Baserow

Baserow is an open source database builder that also runs on Postgres and comes with its own builder for small web apps on top of your tables. Teable puts its effort into the table itself: bulk edits, many views, formulas and fast work on large tables. Pick Baserow if you want to publish a small portal from your data. Pick Teable if the grid is where your team spends the day.

## Teable Cloud or self-hosting

Teable's makers sell a hosted version at teable.ai. It needs no server, and it includes automations and the AI parts: a chat that works on your data, AI fields and an app builder. Its plans are priced by seat, with limits on rows, automation runs and attachments.

Self-hosting is free without a license key and gives you tables, views, forms, live collaboration and the API, on your own database, with no limit on rows. Automations, permissions for single tables and fields, and audit logs need a paid license, and AI and the app builder aren't part of this setup. See [Teable's pricing](https://teable.ai/pricing) for both. Running it yourself normally means a server, Postgres, Redis, a disk, HTTPS and a secret key, and this template sets all of them up.

## Hosting Teable on Fly.io

This template runs Teable on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for attachments. Your tables live in a Postgres database on Fly.io's Managed Postgres, and Upstash Redis carries live updates and background jobs. Teable reaches the database over your organization's private network. The launch generates the secret key that protects sessions and saved credentials, and sets the app's public address, so links and forms work from the start. You choose a name and a region.

## Why run Teable on Fly.io

- **Your data is in a database you can use.** Managed Postgres holds real tables, so a script or a dashboard such as Metabase, in the same Fly.io organization, can query them over the private network.
- **The database has its own care.** Managed Postgres comes with daily backups and automatic failover, apart from the server that runs the app.
- **Everyone sees edits as they happen.** Fly.io passes live connections straight through, so two people in one table see each other's changes as they type.
- **Customer data stays protected.** The tables and the attachments are encrypted at rest, and Fly.io keeps the secret key and the database password encrypted in a vault.
- **Start small, then grow.** Add memory with one line in `fly.toml` when more people join, or move the database to a larger plan from the dashboard.

## After you deploy

1. Open the app and create your account right away. The first account is the admin.
2. In System Admin, under Instance settings, turn off "Allow creating new accounts". Turn it on for a moment when someone new joins.
3. Make a space, then import a CSV or Excel file, or start with an empty table.
4. Add a second view of the same table, such as a kanban board by status.

The deploy notes below cover updates, backups, email and your own domain.

## Questions

### Is Teable free?

Yes, to host yourself. The community edition is open source under the AGPL-3.0, and the official image runs without a license key, with no price per seat. The ready-made image also holds Teable's paid parts, which aren't open source. Paid licenses add automations, finer permissions and audit logs. On Fly.io you pay only for the server, the database and Redis.

### How much does it cost to self-host Teable?

{cost} Teable charges nothing for the free edition. You pay for one Machine, its Volume, a Managed Postgres database and Redis, and the bill is the same for three people or thirty.

### What are the alternatives to Teable?

Airtable, if you would rather not run anything. NocoDB, if you want a spreadsheet on top of a database you already have. Baserow, if you also want to build small web apps on your tables.

### Can I move from Airtable to Teable?

Yes. Export each Airtable view as a CSV file and import it into Teable, then set the column types and link the tables again. Interfaces and automations don't come along, and automations in Teable need a paid license.

### Is there a row limit?

The free self-hosted edition sets no limit on rows. The real limit is the database: its disk space and the memory you give it. Move to a larger Managed Postgres plan when a project outgrows the first one.

### Does self-hosted Teable have AI?

Not in this setup. AI chat, AI fields and the app builder need a paid plan and extra servers that Teable runs beside the app. You can start with the tables now and add the rest later, with your data in place.

### Can I query my tables with SQL?

Yes. Each table you make in Teable is a table in Postgres, so any Postgres client or reporting tool can read it. Make changes in Teable or through its API, so that history and links stay right.

### Is my data safe?

Your tables are in Managed Postgres, encrypted at rest and backed up every day, and attachments are on an encrypted Volume with a daily snapshot. Close sign-ups, and only people with an account can get in.

## Deploy Teable on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the database, Redis and the HTTPS address. A few minutes later you create the admin account, import your first spreadsheet and share it with the team, with no seats to count.

## Links

- [Teable website](https://teable.ai)
- [Teable source on GitHub](https://github.com/teableio/teable)
- [Teable help center](https://help.teable.ai)
- [Teable plans and pricing](https://teable.ai/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
