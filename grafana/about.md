See all your metrics, logs and databases on one dashboard, and get an alert before your users notice a problem. [Grafana®](https://grafana.com/oss/grafana/) is the open source dashboard and alerting tool that teams use for monitoring and observability, and a self-hosted alternative to Datadog dashboards and Kibana. It reads from Prometheus, Loki, Postgres, MySQL, Elasticsearch and many other data sources, charts them side by side, and sends alerts to Slack, Discord, PagerDuty or email when a number crosses a limit you set.

This template runs Grafana on Fly.io with a disk for its dashboards, an HTTPS address and your admin password, ready to connect your first data source a few minutes after you choose Deploy.

## What you can do with Grafana

- **Watch everything in one place.** Put metrics from Prometheus, logs from Loki and rows from Postgres or MySQL side by side on one dashboard.
- **Hear about trouble first.** Get a message in Slack, Discord, Telegram, Microsoft Teams or PagerDuty when a query crosses a limit.
- **Start from a finished dashboard.** Import a ready-made dashboard for Postgres, Node.js, Kubernetes and more from Grafana's public library.
- **Chart your Fly.io apps.** Connect the metrics Fly.io already collects for your apps, and watch requests, memory and response times.
- **Share a view.** Send a dashboard link that needs no sign-in to a teammate or a client.
- **Add what you need.** Install data sources and panels from the plugin catalog inside Grafana.

## Grafana compared with other tools

### Grafana vs Datadog

Datadog collects, stores and charts metrics, logs and traces in one hosted product, billed per host and per product. Grafana stores none of your data: it reads it from the sources you already have, so you bring Prometheus, Loki or a database. Pick Datadog if you want collection, storage and dashboards in one bill. Pick Grafana if your data already lives somewhere, and you want dashboards and alerts on a server small enough to fit in Fly.io's Free plan.

### Grafana vs Kibana

Kibana is the dashboard for Elasticsearch, with strong search over logs stored there. Grafana can read Elasticsearch too, and puts it on the same dashboard as your other sources. Pick Kibana if all your data is in Elasticsearch. Pick Grafana to see many sources together.

### Grafana vs Metabase

Metabase answers business questions over SQL databases, with a query builder for people who don't write SQL. Grafana is built for numbers over time: live dashboards, short time ranges and alerts. Pick Metabase for reports on sales and users. Pick Grafana for monitoring your systems.

## Grafana Cloud or self-hosting

Grafana Labs, the makers of Grafana, run Grafana Cloud: Grafana with hosted storage for metrics, logs and traces, and a free tier with short data retention. See [Grafana's pricing page](https://grafana.com/pricing/) for its plans.

Self-hosting keeps your dashboards, alert rules and the passwords of your data sources on your own server. Grafana on Fly.io can also reach databases on your private network that a hosted service can't. This template runs Grafana itself, so you connect the data sources you already have.

## Hosting Grafana on Fly.io

Grafana asks each data source for data when a dashboard loads or an alert rule runs. Its own database holds the users, dashboards, alert rules and data source settings. This template runs Grafana on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that database and its plugins. The launch asks for your admin password, generates the key that encrypts your data source passwords, turns off public sign-up, and sets the app's address, so links in alerts open the right page.

## Why run Grafana on Fly.io

- **It can chart the apps you already run here.** Fly.io collects metrics for your apps in a managed Prometheus. Add it as a data source with a Fly.io token, and alert on it too.
- **Databases can stay private.** Apps in one organization reach each other over a private network, so Grafana can query a Postgres there that has no public address.
- **Alert rules always run.** The Machine stays on to check them, day and night.
- **Pick the region near your data.** Run Grafana in the same region as your databases, so dashboards load fast.

## After you deploy

1. Sign in as `admin` with the password from the launch.
2. Select Connections > Add new connection, and add a data source, such as Fly.io's Prometheus or your Postgres.
3. Import a dashboard from the library or build your own, then add a contact point for alerts.

The deploy notes below cover people, alerts, backups, updates, a lost password and your own domain.

## Questions

### Is Grafana free?

Yes. Grafana is open source under the AGPL, and this template runs that edition. On Fly.io you pay only for the Machine and its Volume. Grafana is a trademark of Grafana Labs. This template is not affiliated with, endorsed or sponsored by Grafana Labs or its affiliates.

### How much does it cost to self-host Grafana?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Grafana?

Grafana Cloud, if you want Grafana with hosted storage. Datadog, if you want one hosted product that also collects your data. Kibana, for data in Elasticsearch. Metabase, for business reports.

### Does Grafana store my metrics?

No. It reads them from your data sources each time a dashboard loads, so you need a place where they live, such as Prometheus, Loki or a database. Grafana stores only its own settings, dashboards and alert rules.

### Can I monitor my Fly.io apps with it?

Yes. Fly.io keeps metrics for every app in a managed Prometheus. Add it as a Prometheus data source with a Fly.io token, then import a dashboard or build your own.

### Can alerts go to Slack or Discord?

Yes, with no mail server needed. Add a contact point for Slack, Discord, Telegram, Microsoft Teams, PagerDuty or a webhook, and pick it in your alert rule. Email alerts need your own mail server.

### Can a viewer change my database?

Only if the data source's database user can, so connect Grafana with a user that can only read. The deploy notes say more.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Grafana's address in `fly.toml`, so links in alerts and invites use it.

## Deploy Grafana on Fly.io

Choose Deploy, pick a name and a region, and set your admin password. Fly.io creates the Machine, the Volume and the HTTPS address, and a few minutes later your first dashboard is a data source away.

## Links

- [Grafana website](https://grafana.com/oss/grafana/)
- [Grafana source on GitHub](https://github.com/grafana/grafana)
- [Grafana docs](https://grafana.com/docs/grafana/latest/)
- [Data sources](https://grafana.com/docs/grafana/latest/datasources/)
- [Dashboard library](https://grafana.com/grafana/dashboards/)
- [Metrics on Fly.io](https://docs.fly.io/monitoring/metrics)
