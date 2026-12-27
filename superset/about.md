Your data already sits in a database. [Apache Superset](https://superset.apache.org) turns it into dashboards the whole team can open, with dozens of chart types, filters and a SQL editor in the browser. It is free, open source, and one of the most popular BI tools on GitHub. If the price of Tableau, Power BI or Looker grows with every new viewer, this is the self-hosted alternative that doesn't count them.

This template runs Superset on Fly.io with its own Managed Postgres database, a generated admin password and an HTTPS address, so the first chart is minutes away.

## What you can do with Apache Superset

- **Put the numbers on one page.** Sales, sign-ups and support load, with filters for date, region or product that change every chart at once.
- **Build a chart without SQL.** Pick a table, drag in a metric and a time range, and choose from bars, lines, maps, heatmaps and many more.
- **Ask anything in SQL Lab.** Write a query, see the result, and save it as a dataset or a chart for everyone else.
- **Define a metric once.** Decide what "active customer" means in the dataset, and every chart uses the same rule.
- **Show each team its own rows.** Row-level security lets one dashboard serve every region, and each sees only its data.
- **Leave the data where it is.** Superset asks your database when a chart opens, so there is no copy to load or keep fresh.

## Apache Superset compared with other tools

### Apache Superset vs Metabase

Metabase is the friendlier one. People without SQL get an answer sooner, and there is less to learn. Superset has more kinds of charts, a stronger SQL editor, and row-level security in the free version, which Metabase keeps for its paid plans. Pick Metabase if the whole company asks its own questions. Pick Superset if a data team builds the dashboards. Fly.io has a template for each.

### Apache Superset vs Tableau and Power BI

Tableau and Power BI are polished commercial tools with desktop apps, training and support, and analysts can do nearly anything with them. Both are sold per user. Superset runs in the browser only, and has no charge for a user or a viewer. Pick Tableau or Power BI for a large team of analysts with a budget. Pick Superset if you know SQL and want everyone to see the result.

### Apache Superset vs Looker

Looker starts from a model of your business that a data team writes in its own language, and every chart follows it. That is strict and thorough, and priced for large companies. Superset's datasets do a lighter version of the same job in the browser. Pick Looker if many departments must share hundreds of definitions. Pick Superset if you want the first dashboard this week.

### Apache Superset vs Grafana

Grafana watches servers and apps, with live metrics and alerts. Superset looks at business data, such as orders and customers. Many companies run both. Fly.io has a template for each.

## Preset or self-hosting

Preset is hosted Superset, from the company that Superset's creator started. It has a free plan for a small team and a price per user after that, and adds email reports, support and updates that somebody else does. See the [Preset pricing page](https://preset.io/pricing/).

Self-hosting has no price per user, and your database passwords stay on your own server. The hard part has always been the setup: a proper database, a secret key, the first account and HTTPS. This template does that part.

## Hosting Apache Superset on Fly.io

The template runs Superset's official image on one VM that stays on, which Fly.io calls a Machine. The launch creates a database on Fly.io's Managed Postgres for accounts and dashboards, prepares it, and connects Superset to it over your private network. It makes your admin account with a generated password, and the key that encrypts your saved database passwords.

## Why run Apache Superset on Fly.io

- **No open door.** There is no default password and no sign-up page. The only account at the start is yours, with a password made for you.
- **Next to your data.** If your database is on Fly.io, Superset reaches it over the private network, and it never needs a public address.
- **Dashboards that open at any hour.** The Machine stays on, so nobody waits for a server to wake up before the Monday meeting.
- **Your work is in a managed database.** Dashboards and accounts are in Managed Postgres with a backup every day, so the Machine can be replaced.
- **Room to grow.** Give it more memory or CPU with one setting when more people open it.

## After you deploy

1. Save the admin password that the launch shows, and sign in as `admin`.
2. Connect a database, with a database user that can only read.
3. Pick a table as a dataset and make your first chart.
4. Put it on a dashboard and add a filter.
5. Add your team, with the Gamma role for people who only look, and a role of your own for the data they may see.

The deploy notes below cover database drivers, updates, backups and settings.

## Questions

### Is Apache Superset free?

Yes. It is a project of the Apache Software Foundation under the Apache License 2.0, with no paid edition. You pay for the server it runs on. Apache, Apache Superset, Superset and the Superset logo are either registered trademarks or trademarks of the [Apache Software Foundation](https://www.apache.org) in the United States and/or other countries.

### How much does it cost to self-host Superset?

{cost} The price covers the Machine and the Postgres database for Superset's own data. It stays the same for five viewers or five hundred, until they need a larger Machine.

### Which databases can I connect?

PostgreSQL, MySQL, BigQuery, Trino, Druid and DuckDB work with this image. Superset supports many more, such as Snowflake and ClickHouse, with an extra driver in an image of your own.

### Do I need to know SQL?

Not to make a chart from a table or to use a dashboard. For joins and special questions, somebody on the team should. If nobody does, look at Metabase.

### Can I share a dashboard with someone who has no account?

Not at the start: everyone signs in. Two lines in the settings file change that, and then you choose which dashboards anyone with the link can open.

### Does Superset send reports by email?

It can, with a worker, Redis and a browser next to it. This template leaves them out to stay small. For scheduled reports with no setup, look at Preset.

### Is Superset hard to install?

It has that reputation, because it needs a database, its first setup and the right driver before it starts. The launch does all of that. What's left is a sign-in.

### What are the alternatives to Superset?

Metabase, for people who don't write SQL. Tableau or Power BI, for analysts who want a desktop tool. Looker, for strict metrics in a large company. Preset, for Superset without a server.

## Deploy Apache Superset on Fly.io

Choose Deploy, pick a name and a region close to your data, and Fly.io starts Superset with its database, its secrets and an HTTPS address. Sign in, and make the chart people keep asking you for.

## Links

- [Apache Superset website](https://superset.apache.org)
- [Superset user documentation](https://superset.apache.org/user-docs/)
- [Superset admin documentation](https://superset.apache.org/admin-docs/)
- [Apache Superset on GitHub](https://github.com/apache/superset)
- [Managed Postgres on Fly.io](https://docs.fly.io/mpg/overview)
