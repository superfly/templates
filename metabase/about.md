Metabase is an open source business intelligence tool. You connect it to Postgres, MySQL, BigQuery, Snowflake, MongoDB and other databases, ask questions with a point-and-click query builder or in SQL, and share the answers as charts and dashboards. It lets everyone in a company explore data, not only people who write SQL. This template runs the free Open Source edition, under the AGPL.

## What you can do with Metabase

- Answer a question with the query builder, no SQL needed, or write SQL in the editor.
- Build dashboards with filters, cross-filters and drill-through.
- Get an alert by email, Slack or webhook when a question returns rows or crosses a goal line.
- Send a dashboard by email or Slack on a schedule, even to people without an account.
- Ask Metabot questions in plain language with your own AI provider key, or let Anthropic's Claude or Cursor query Metabase through its MCP server.

## Hosting Metabase on Fly.io

Metabase is a Java app. It keeps every account, question and dashboard in an application database, and its docs say to use Postgres for that in production, not the built-in file database. Background jobs sync your databases' structure every hour and send alerts and subscriptions on their schedules, so Metabase must be running. An encryption key protects the saved connection details for your databases.

This template runs Metabase on one VM that stays on, which Fly.io calls a Machine, with Managed Postgres as its application database and no disk of its own. The first start runs a long series of database migrations and takes a few minutes. The launch generates the encryption key and the session key once, as secrets.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can.
2. Add a database under Admin > Databases, with a read-only database user, as Metabase recommends. Or X-ray a table in the Sample Database, and Metabase builds the charts for you.
3. Set up email under Admin > Settings > Email, and Slack or a webhook if you use them. Until you do, no alert or subscription goes out, an invite gives you a temporary password to pass on, and only an admin can reset a password.
4. Before an update, run `fly mpg backup create <cluster id>` and wait until `fly mpg backup list <cluster id>` shows it finished. Metabase changes its database when it starts, and the safe way back is that backup. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. For a major upgrade, go straight to the latest minor version of the major you want.
5. Save a copy of the encryption key with `fly ssh console -C "printenv MB_ENCRYPTION_SECRET_KEY"`. Without it, or with another key, Metabase won't start. On the plan the template starts with, Managed Postgres keeps its daily backup for one day, so keep a `pg_dump` of your own.

## Why run Metabase on Fly.io

- **All of Metabase lives in one managed database.** Accounts, questions and dashboards are in Managed Postgres, so the Machine holds nothing to lose.
- **Alerts go out with nobody signed in.** The Machine stays on for the hourly sync and the scheduled sends.
- **Your other Fly.io databases are close.** Apps in one organization reach each other over a private network, so Metabase can query a database there without a public address.

## Questions

### How much memory does it need?

Metabase asks for 1 GB to start, plus 2 GB and one CPU for every 20 people using it at once.

### What does the Open Source edition leave out?

SAML, JWT and OIDC sign-in, two-factor sign-in, row- and column-level permissions, usage analytics, and full-app embedding. Public links and guest embeds are included, and guest embeds show a "Powered by Metabase" banner.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change the site URL under Admin > Settings > General, because links in alerts keep the old address until you do.

## Links

- [Metabase website](https://www.metabase.com)
- [Metabase source on GitHub](https://github.com/metabase/metabase)
- [Metabase docs](https://www.metabase.com/docs/latest/)
- [Back up Metabase](https://www.metabase.com/docs/latest/installation-and-operation/backing-up-metabase-application-data)
- [Upgrade Metabase](https://www.metabase.com/docs/latest/installation-and-operation/upgrading-metabase)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
