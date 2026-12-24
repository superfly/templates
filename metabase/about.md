Metabase is an open source business intelligence tool. You connect it to Postgres, MySQL, BigQuery, Snowflake, MongoDB and other databases, ask questions with a point-and-click query builder or in SQL, and share the answers as charts and dashboards. It is made so that everyone in a company can explore data, not only the people who write SQL. This template runs the free Open Source edition, under the AGPL.

## What you can do with Metabase

- Answer a question about your data with the query builder, with no SQL, or write SQL in the editor.
- Build dashboards with filters, cross-filters and drill-through.
- Get an alert by email, Slack or webhook when a question returns rows or crosses a goal line.
- Send a dashboard by email or Slack on a schedule, even to people without an account.
- Ask Metabot questions in plain language with your own AI provider key, or let Claude or Cursor query Metabase through its MCP server.

## Hosting Metabase on Fly.io

Metabase is a Java app. It keeps every account, question and dashboard in an application database, and its docs say to use Postgres for that in production, not the built-in file database. Background jobs sync your databases' structure every hour and send alerts and subscriptions on their schedules, so Metabase must be running. An encryption key protects the saved connection details for your databases.

This template runs Metabase on one Machine that stays on, with Managed Postgres as its application database and no Volume. The Machine has two CPUs, because the first start runs a long series of database migrations. The launch generates the encryption key and the session key once, as secrets.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can.
2. Add a database under Admin > Databases, with a read-only database user, as Metabase recommends. Or X-ray a table in the Sample Database, and Metabase builds the charts for you.
3. Set up email under Admin > Settings > Email. Without it, an invite gives you a temporary password to pass on, and only an admin can reset a password.
4. To update, run `fly mpg backup create <cluster id>`, then change the image tag in `fly.toml` and run `fly deploy`. Metabase changes its database when it starts, and going back needs that backup. Across major versions, step through the latest minor version of each.
5. A full backup is the application database plus the encryption key. Never change or lose the key: without it, Metabase can't read your saved database passwords.

## Why run Metabase on Fly.io

- **All of Metabase lives in one managed database.** Accounts, questions and dashboards are in Managed Postgres, which has automatic backups and failover, so the Machine holds nothing to lose.
- **Alerts and subscriptions go out on time.** The Machine stays on, so the hourly sync and the scheduled sends run with nobody signed in.
- **The key to your database passwords stays in a vault.** The encryption key is a Fly.io secret, encrypted and passed to Metabase as an environment variable.
- **Your other Fly.io databases are close.** Apps in one organization reach each other over a private network, so Metabase can query a database there without a public address.

## Questions

### Is self-hosted Metabase free?

The Open Source edition is free under the AGPL, and that's the image this template runs. The Pro and Enterprise plans need a different image and a license.

### What does the Open Source edition leave out?

SAML, JWT and OIDC sign-in, two-factor sign-in, row- and column-level permissions, usage analytics, and embedding beyond guest embeds, which carry a "Powered by Metabase" badge. Google sign-in and basic LDAP are included.

### Why Postgres and not the built-in database?

The built-in file database is for trying Metabase out, and its docs warn that it can become corrupted. This template has no Volume, so Postgres is also what keeps your work across deploys.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, then change the site URL under Admin > Settings > General.

## Links

- [Metabase website](https://www.metabase.com)
- [Metabase source on GitHub](https://github.com/metabase/metabase)
- [Metabase docs](https://www.metabase.com/docs/latest/)
- [Back up Metabase](https://www.metabase.com/docs/latest/installation-and-operation/backing-up-metabase-application-data)
- [Upgrade Metabase](https://www.metabase.com/docs/latest/installation-and-operation/upgrading-metabase)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
