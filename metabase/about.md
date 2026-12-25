Let everyone in the company answer their own questions about the data. Metabase is an open source business intelligence tool, and a self-hosted alternative to Looker, Tableau and Microsoft's Power BI. Connect your database, click together a question such as "new customers by month", and get a chart. Put the charts on a dashboard, and send it to the team every Monday. People who know SQL can write it, and nobody else has to.

This template runs Metabase on Fly.io with its own managed Postgres database, always on, so dashboards load and reports go out on time.

## What you can do with Metabase

- **Stop being the person who runs the reports.** Colleagues filter, group and drill into the numbers themselves.
- **Build a dashboard the whole team opens.** One filter at the top changes all the charts, and a click on a bar shows the rows behind it.
- **Hear about a problem first.** Get an alert by email, Slack or webhook when sales drop below a line or an error table gets a row.
- **Send the numbers to people who never sign in.** A dashboard can arrive by email or Slack each morning.
- **Ask in plain words.** Connect an AI provider and ask Metabot, or let Anthropic's Claude query Metabase through its MCP server.
- **Show charts to your customers.** Embed a chart in your own product or share it with a public link.

## Metabase compared with other tools

### Metabase vs Looker

Looker, from Google Cloud, is made for large companies. A data team defines every metric in its own modeling language, and everyone else works from that. It is strict and thorough, with a price to match. Metabase connects straight to your tables, and the first chart takes minutes. Pick Looker if many departments must share one definition of revenue. Pick Metabase if you want answers this week.

### Metabase vs Tableau and Power BI

Tableau and Power BI make richer charts, and analysts can do nearly anything with them. Both are sold per user, and authors need training. Metabase makes fewer kinds of charts and is far easier for the people who only have a question. Pick Tableau or Power BI for a team of analysts. Pick Metabase for everyone else.

### Metabase vs Apache Superset

Superset is the other big open source choice. It has more chart types and suits teams that write SQL, and it takes more services and more setup to run. Metabase is easier for people without SQL. Pick Superset for a data team. Pick Metabase for a whole company.

### Metabase vs Grafana

Grafana draws live metrics from servers and apps. Metabase asks questions of business data, such as orders and users. Many companies run both. Fly.io has a template for each.

## Metabase Cloud or self-hosting

Metabase Cloud is the hosted version, with a monthly base price and a charge per user after the first few. Backups, updates and email are done for you, and higher plans add single sign-on and row-level permissions. See the [Metabase pricing page](https://www.metabase.com/pricing/).

The Open Source edition has the query builder, dashboards, alerts and all the main database connections, with no charge per user. Metabase's docs say to give it a proper Postgres database in production, not the file it starts with, and that is where many home-made installs go wrong. This template starts with the right one.

## Hosting Metabase on Fly.io

The template runs Metabase from its official image on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. Everything Metabase knows, such as accounts, questions and dashboards, goes in Fly.io's Managed Postgres, which the launch creates and connects. The launch also generates the key that encrypts the database passwords you save. The Machine is sized so that Metabase's long first start succeeds, and the app gets an HTTPS address.

## Why run Metabase on Fly.io

- **Reports go out while you sleep.** The Machine stays on for scheduled dashboards, alerts and the hourly look at your tables.
- **Query private databases.** Apps in one Fly.io organization share a private network, so Metabase can read a production database that has no public address.
- **The important part is managed.** Your dashboards live in Managed Postgres with automatic backups, not in a file inside a container.
- **The same price for ten people or fifty.** You pay for the server and the database, not for seats.

## After you deploy

1. Open Metabase right away and create the admin account. Until you do, anyone who opens the URL can. The first start takes a few minutes.
2. Add your database, with a user that can only read.
3. Pick a table and let Metabase draw a first dashboard with X-ray.
4. Set up email or Slack, so alerts can go out.

The deploy notes below cover updates, backups, the encryption key and memory for larger teams.

## Questions

### Is Metabase free?

The Open Source edition is free under the AGPL license, with no charge per user or per dashboard. The paid plans add single sign-on, row-level permissions, support and embedding without the Metabase banner.

### How much does it cost to self-host Metabase?

The software costs nothing, so the cost is one Machine and a small Managed Postgres database. This page shows that monthly cost before you deploy, and it stays the same when you add people.

### What are the alternatives to Metabase?

Looker, for strict metrics in a large company. Tableau or Power BI, for analysts. Apache Superset, for an open source tool with more chart types. Grafana, for server metrics.

### Do I need to know SQL?

No. The query builder makes charts with clicks: pick a table, a filter and a way to group. SQL is there for the harder questions, and you can save the result for others to build on.

### Which databases can Metabase connect to?

Postgres, MySQL, MongoDB, Snowflake, BigQuery, Amazon Redshift, SQL Server, SQLite and more, and you can connect several at once. You can upload a CSV file too, once a database is set up to store it.

### Will Metabase slow my production database?

Heavy questions can. Give Metabase a read-only user, and point it at a read replica or a warehouse if you have one. Caching helps when many people open the same dashboard.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the site URL in Metabase's settings, so links in alerts use it.

## Deploy Metabase on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Postgres database, the keys and the HTTPS address. A few minutes later you create the admin account, connect your data and see your first chart.

## Links

- [Metabase website](https://www.metabase.com)
- [Metabase source on GitHub](https://github.com/metabase/metabase)
- [Metabase docs](https://www.metabase.com/docs/latest/)
- [Metabase pricing](https://www.metabase.com/pricing/)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
