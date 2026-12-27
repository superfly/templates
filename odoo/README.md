# Odoo

[Odoo](https://www.odoo.com) is a set of business apps on one database: CRM, sales, invoices, stock, purchasing, manufacturing, projects, a website and a shop. This template runs Odoo Community 20.0 from the official image, with its own Postgres 18.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with three containers: `odoo`, `postgres` for its databases, and `nginx` in front of Odoo. Only nginx takes requests from outside.
- **One volume:** 3 GB at `/var/lib/postgresql`, for the databases and Odoo's files (`odoo` in it). It grows by 3 GB each time it is 80% full, up to 30 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `ODOO_ADMIN_PASSWD` is the master password, which guards the page that creates, copies, restores and deletes databases. `POSTGRES_PASSWORD` is for Odoo's connection to Postgres.

**Why nginx:** Odoo reads the proxy's headers only when `X-Forwarded-Host` is one of them, and Fly.io doesn't send that one ([Odoo issue](https://github.com/odoo/odoo/issues/242709)). Without it, Odoo makes `http://` links. The nginx settings are the `files` entry in `containers.json`, in base64.

**Managed Postgres doesn't work:** Odoo creates its own databases, and a Managed Postgres user can't.

## Monthly cost

About $13.84 in Ashburn (`iad`): $13.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Save the master password that the launch shows. To read it later, run `fly ssh console -a <app> -C "printenv ODOO_ADMIN_PASSWD"`.
2. Open `https://<app>.fly.dev/web/database/manager`. Enter the master password, a database name, your email and a password of your own. You sign in with that email and password. This takes about 20 seconds.
3. On the **Apps** page, choose **Activate** on the apps you need. Each takes up to a minute, and other people wait during it. Apps with an **Upgrade** button need Odoo Enterprise.
4. Under **Settings**, add your company's details and invite your colleagues.

## Known limits

- **Community only.** Full accounting, the phone apps, Documents, Sign, Helpdesk and Studio are in Enterprise. See [the list](https://www.odoo.com/page/editions).
- **No email until you add a server.** Under **Settings**, turn on **Use Custom Email Servers** and add an SMTP server on port 587 or 465. Until then, invitations and quotations aren't sent.
- **The size fits a small team.** With six apps, five people at work, two printing invoices and two in the shop, no request failed and about 1.4 GB stayed free. With 1 GB, some pages took more than 10 seconds.
- **Strangers can make a customer account** as soon as Sales or Website is on. That is Odoo's default. They see an empty customer page, and none of your orders or customers. To stop it, open **Settings > General Settings**, set **Customer Account** to **On invitation**, and choose **Save**. With Website on, the same setting is under **Settings > Website**.
- **One Machine only.** The databases are on its volume. A deploy or a restart stops Odoo for about 20 seconds.
- **One database is best.** With two or more, visitors must choose one before they see the website.
- Not tested: sending and receiving email, online payments, a custom domain, and an upgrade to a new image.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the containers in its `machine_config` line, and the commands below read it.
- **Back up:** open `/web/database/manager`, choose **Backup** and enter the master password. The zip file has the database and the files. **Restore** on the same page reads it, on this server or on another one with Odoo 20.0.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the date in the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Stay on `20.0`: an [update](https://www.odoo.com/documentation/20.0/administration/on_premise/update.html) in the same version leaves your database as it is.
- **A new major version** needs a database upgrade first. Odoo sells that with Enterprise. For Community, see [OpenUpgrade](https://github.com/OCA/OpenUpgrade).
- **Update Postgres:** stay on 18. A new major version can't read the old files.
- **Lock the database page:** when your database is ready, add `ODOO_LIST_DB = "false"` under `[env]` in `fly.toml` (add an `[env]` section if there is none), then run `fly deploy`. Nobody can create, back up or delete a database there, also not with the master password. Remove the line when you need the page.
- **Add your own module:** copy its folder to the volume with `fly ssh sftp put -a <app> --container odoo -R <folder> /var/lib/postgresql/odoo/addons/20.0/<folder>`. In Odoo, turn on developer mode under **Settings**, choose **Apps > Update Apps List**, and activate the module. It must be made for Odoo 20.0.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`.

## Troubleshooting

- **Links in emails have the old address.** Sign in as the administrator at the new address. Odoo then uses that one.
- **`Database management function blocked, bad admin password`.** That page wants the master password, not your own.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 52 s |

The logo is [`odoo-icon-512x512.png`](https://github.com/odoo/odoo/blob/82e2066ae0e43729d125a81c6708d2d3bbbdf601/addons/web/static/img/odoo-icon-512x512.png) from the Odoo repository.
