Give your team the tables they like without the limits they keep running into. [NocoDB](https://nocodb.com/) is a self-hosted Airtable alternative, a real database that people use like a spreadsheet. Build a tracker, a contact list or an intake form in the browser, look at it as a grid, a kanban board, a gallery or a calendar, and share it with a link. The free Community Edition has no charge per user and no cap on rows per table, and every table is also an API for your developers.

This template runs NocoDB on Fly.io, always on, with an admin account, a disk for your data and an HTTPS address.

## What you can do with NocoDB

- **Replace the spreadsheet everybody edits.** Give each column a type, link tables together, and stop losing data to a wrong paste.
- **See the same work in different ways.** The team uses the kanban board, the manager uses the calendar, and it is all one table.
- **Collect answers with a form.** Share the link for orders, sign-ups or bug reports, and each answer becomes a row.
- **Put a friendly face on a database you have.** Connect Postgres or MySQL, and let support staff fix records without SQL.
- **Bring your Airtable base with you.** The importer copies the tables, or start from a CSV, Excel or JSON file.
- **Connect it to the rest.** Use the REST API, or send a webhook when a record changes.

## NocoDB compared with other tools

### NocoDB vs Airtable

Airtable is more polished, with better app building, more templates and nothing to run. It charges for each person who edits, and each plan limits the records in a base. NocoDB looks familiar to anyone who knows Airtable, costs nothing per editor, and keeps the rows in your own database. Pick Airtable if you want its interface designer and its automations. Pick NocoDB when the team or the table grows and the bill does too.

### NocoDB vs Baserow

Baserow is the other well-known open source alternative to Airtable, with a clean interface, an app builder and its own hosted plans. It runs on several parts, such as Postgres and Redis. NocoDB can start as one container, and it can sit on top of a database that you already have. Pick Baserow to build apps for people outside the team. Pick NocoDB for a light start or an existing database.

### NocoDB vs Directus

Directus is made for developers who need a content API for a website or an app, with an admin page for editors. NocoDB is made for the team that wants tables and forms today. Pick Directus as a headless CMS. Pick NocoDB as a shared workspace. Fly.io has a template for each.

### NocoDB vs Google Sheets

Google Sheets is best for sums and quick lists. When rows have to link to other rows, when columns need rules, or when a form and an API have to share the data, a database such as NocoDB holds up better.

## NocoDB Cloud or self-hosting

NocoDB Cloud is the hosted version. It has a free plan for a few editors, and paid plans with more records, storage and automations, plus single sign-on and row-level rights in the higher ones. See the [NocoDB pricing page](https://nocodb.com/pricing).

Self-hosting the Community Edition has no limit on editors or records, and the data stays on your server. Setting up the server, the storage, HTTPS and a closed sign-up is the part most teams put off. This template does it at launch.

## Hosting NocoDB on Fly.io

The template runs NocoDB from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the files people upload. The launch creates your admin account, closes public sign-up so that only people you invite can join, generates the key that keeps everyone signed in after an update, and gives the app an HTTPS address. You choose the region.

## Why run NocoDB on Fly.io

- **Forms answer at any hour.** The Machine stays on, so a customer who opens your form at midnight doesn't wait.
- **It can edit your private databases.** A Postgres or MySQL in the same Fly.io organization needs no public address. One setting lets NocoDB connect to it.
- **One bill, however many editors.** Invite the whole company, and the cost is still one Machine and one disk.
- **Your rows are backed up daily.** Fly.io takes a snapshot of the encrypted Volume every day and keeps each one for 5 days.

## After you deploy

1. Sign in with the admin email and password from the deploy.
2. Create a project, then a table, or import an Airtable base.
3. Add a form or a kanban view and share its link.
4. Invite your team from the Admin Panel.

The deploy notes below cover updates, backups, email and connections to outside databases.

## Questions

### Is NocoDB free?

The Community Edition is free to host, with no charge per user, for your own business or for personal use. Its Sustainable Use License doesn't let you sell NocoDB as a service. Single sign-on, audit logs and table permissions are in the paid editions. NocoDB and the NocoDB trademark are trademarks of NocoDB Inc doing business as NocoDB.

### How much does it cost to self-host NocoDB?

{cost} The software costs nothing, so the cost is one Machine and a Volume, whatever the number of editors. A busy team may want more memory, which costs more.

### What are the alternatives to NocoDB?

Airtable, if you want the most polished hosted tool. Baserow, if you want an app builder too. Directus, if you need an API for a website. Google Sheets, if a simple list is enough.

### Can I import my Airtable base?

Yes. NocoDB has an importer that takes an Airtable access token and the link to a shared base, and copies the tables, links and views it supports. Formula fields don't come over, so create them again afterwards, and check your automations too.

### Can I use my existing Postgres or MySQL database?

Yes. Connect it as external data, and NocoDB shows its tables without moving them. Your app and your team then work on the same rows.

### Is NocoDB hard to set up?

Not with this template. There is no Docker file to write and no database to install. You sign in and make a table.

### Is my data safe?

Only people you invite can sign in. The tables and uploads are on your own Volume, encrypted at rest. Anyone who gets a public form or view link can open that one item, so share those links with care.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set NocoDB's public address to the new one.

## Deploy NocoDB on Fly.io

Choose Deploy, enter your email, and pick a name and a region. Fly.io creates the Machine, the Volume, the admin account and the HTTPS address, and a few minutes later your first table replaces a spreadsheet.

## Links

- [NocoDB website](https://nocodb.com/)
- [NocoDB source on GitHub](https://github.com/nocodb/nocodb)
- [NocoDB self-hosting docs](https://nocodb.com/docs/self-hosting)
- [NocoDB pricing](https://nocodb.com/pricing)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
