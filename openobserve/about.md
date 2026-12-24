Search every log, metric and trace from your apps in one place, without a bill that grows with each host. OpenObserve is an open source observability platform that you host yourself, and a self-hosted alternative to Datadog, Elasticsearch and Splunk for logs. It takes in logs, metrics and traces from OpenTelemetry, Fluent Bit, Vector, Prometheus or plain HTTP, lets you search them with SQL, and gives you dashboards and alerts on top. It is one program, so there is no cluster to build.

This template runs OpenObserve on Fly.io with a disk for your data, an HTTPS address and your admin account, ready to receive your first logs a few minutes after you choose Deploy.

## What you can do with OpenObserve

- **Find the error fast.** Search the logs of all your apps with SQL or full-text search, across services and time ranges.
- **See where a request slowed down.** Follow one request across services in a trace, and see which step took the time.
- **Chart what matters.** Build dashboards from logs and metrics with SQL or PromQL.
- **Hear about problems first.** Get a message in Slack, Discord, PagerDuty or a webhook when a query finds too many errors.
- **Collect your Fly.io logs.** Send the logs of every app in your organization to it with the Fly Log Shipper, a separate app.
- **Keep your current tools.** Send data from OpenTelemetry, Fluent Bit, Vector or Prometheus with no new agent.

## OpenObserve compared with other tools

### OpenObserve vs Datadog

Datadog is a hosted platform with agents and integrations for almost everything, billed per host and per product. Self-hosted OpenObserve has no charge per host, user or gigabyte: the cost is one server and its disk. Pick Datadog if you want a managed platform with every integration ready. Pick OpenObserve for logs, metrics and traces at a flat cost, with the data on your own server.

### OpenObserve vs Elasticsearch

Elasticsearch, with Kibana, is the classic way to search logs, and needs a cluster to run well. OpenObserve writes compressed files instead of a search index, and its makers say that costs far less storage than Elasticsearch. Pick Elasticsearch if you already run it and use its search features. Pick OpenObserve for a simpler setup that fits more logs on a small disk.

### OpenObserve vs Grafana with Loki and Prometheus

The Grafana stack splits the work across several programs: Loki for logs, Prometheus for metrics, Tempo for traces and Grafana to view them. OpenObserve does all three in one program with its own interface. Pick the Grafana stack if you already run Prometheus or want Grafana's plugins. Pick OpenObserve for one program to set up and look after.

## OpenObserve Cloud or self-hosting

The makers of OpenObserve run OpenObserve Cloud, billed by the data you send and query, with a free trial. See [OpenObserve's pricing page](https://openobserve.ai/pricing/) for its plans.

Self-hosting keeps your logs on your own disk, and logs often contain more than you meant to log: user IDs, email addresses, tokens. The cost is the server, however much you search. This template runs the open source edition.

## Hosting OpenObserve on Fly.io

OpenObserve writes your data as compressed Parquet files and keeps users, dashboards and settings in a SQLite database, so it needs no other service. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data files and the database. The launch asks for your admin email and password, sizes the memory for searches, and gives the app an HTTPS address that your apps and collectors send to.

## Why run OpenObserve on Fly.io

- **Logs arrive all day.** The Machine stays on to take them in and to run scheduled alerts.
- **Searches read a local disk.** The data files are on an NVMe drive in the same server as the Machine.
- **Your logs are protected.** The Volume that keeps them is encrypted at rest.
- **Room to grow.** Extend the Volume or give the Machine more memory as your data grows, with one command each.

## After you deploy

1. Sign in with the admin email and password from the launch.
2. Set how long to keep data before you send much, as the deploy notes show.
3. Open Data > Data sources and copy the setup for your app or collector.

The deploy notes below cover retention, people, alerts, backups, updates, a lost password and your own domain.

## Questions

### Is OpenObserve free?

Yes. The open source edition, which this template runs, is free under the AGPL. OpenObserve's Enterprise edition adds features under a commercial license, and is free to self-host up to 50 GB of data a day. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host OpenObserve?

The software costs nothing, so the cost is the server: here, one Machine with 1 GB of memory and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The disk grows with your data, so set how long each stream keeps it.

### What are the alternatives to OpenObserve?

OpenObserve Cloud, if you want it hosted. Datadog, for a managed platform with every integration. Elasticsearch or the Grafana stack, if you already run them.

### Can it collect the logs of my Fly.io apps?

Yes. Deploy the Fly Log Shipper, a separate app, and point it at OpenObserve. It sends the logs of the apps in your organization there.

### Does it work with OpenTelemetry?

Yes, over HTTP. Choose OTLP over HTTP in your collector or SDK, and send to the app's HTTPS address. The separate gRPC port isn't open on this template.

### How long does it keep my data?

As long as you set. The default is many years, so the disk can fill first: set a retention time for all data or for each stream before you send much.

### What does the open source edition leave out?

Single sign-on, roles with fewer rights, audit trails and redaction of sensitive data are in the Enterprise edition. In the open source edition, everyone you add is an admin.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change OpenObserve's address in `fly.toml`.

## Deploy OpenObserve on Fly.io

Choose Deploy, pick a name and a region, and enter your admin email and password. Fly.io creates the Machine, the Volume and the HTTPS address, and a few minutes later you can send your first logs.

## Links

- [OpenObserve website](https://openobserve.ai)
- [OpenObserve source on GitHub](https://github.com/openobserve/openobserve)
- [OpenObserve docs](https://openobserve.ai/docs/)
- [Send data to OpenObserve](https://openobserve.ai/docs/ingestion/)
- [Search API](https://openobserve.ai/docs/reference/api/search/search/)
- [Fly Log Shipper](https://docs.fly.io/monitoring/exporting-logs)
