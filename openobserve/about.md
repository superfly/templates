OpenObserve collects the logs, metrics and traces of your apps in one place, and lets you search and chart them and set alerts. Teams run it as a self-hosted alternative to Datadog or Elasticsearch. This template runs the open source edition, under the AGPL.

## What you can do with OpenObserve

- Search the logs of all your apps with SQL, and chart metrics with SQL or PromQL.
- Follow one request across services in a trace, and see which step was slow.
- Send data from OpenTelemetry, Fluent Bit, Vector, Prometheus or a plain HTTP request.
- Get a message in Slack, Microsoft Teams, Discord or PagerDuty when a query finds too many errors.
- Collect the logs of your Fly.io apps with the Fly Log Shipper, a separate app that can send to OpenObserve.

## Hosting OpenObserve on Fly.io

OpenObserve is one program that takes in data, stores it and serves the web page. It writes the data as compressed Parquet files and keeps users, dashboards and settings in a SQLite database, so it needs no other service.

This template runs OpenObserve on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data files and the database. It accepts data over HTTPS. The separate gRPC port for OpenTelemetry isn't open, so choose OTLP over HTTP in your collector.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in with the admin email and password from the launch.
2. Set how long to keep data before you send much. The default is 10 years, and the disk can fill long before that. Set `ZO_COMPACT_DATA_RETENTION_DAYS` under `[env]` in `fly.toml` and run `fly deploy`, or set the days for one stream under Data > Streams.
3. Open Data > Data sources and copy the setup for your app or collector.
4. Add people under IAM > Users and give each a password. Nobody can sign up. In this edition everyone you add is an admin.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the settings database, and the old one may then not start. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For copies elsewhere, export each dashboard as JSON, and read log records out as JSON with the search API.

## Why run OpenObserve on Fly.io

- **Logs arrive all day.** The Machine stays on to take them in and to run scheduled alerts.
- **Searches read a local disk.** The Parquet files are on an NVMe drive in the same server as the Machine.
- **Logs often contain more than you meant to log.** Emails, tokens and addresses end up in them. The Volume that keeps them is encrypted at rest.

## Questions

### How do I keep the disk from filling up?

Keep data for fewer days, or make the disk larger with `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.

### Can I delete one log line?

No. OpenObserve doesn't edit or delete single records after it stores them. They go when the stream's retention time ends, so keep passwords out of your logs.

### What does the open source edition leave out?

Single sign-on, roles with fewer rights, audit trails and redaction of sensitive data are in the Enterprise edition, which has a commercial license.

### Can alerts go out by email?

Yes, with your own mail server. Set `ZO_SMTP_ENABLED=true`, `ZO_SMTP_HOST`, `ZO_SMTP_PORT`, `ZO_SMTP_USER_NAME`, `ZO_SMTP_PASSWORD`, `ZO_SMTP_FROM_EMAIL` and `ZO_SMTP_ENCRYPTION`. Chat and webhook alerts need no mail server: add them under Reliability > Notification Destinations.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `ZO_WEB_URL` in `fly.toml` to the new address and run `fly deploy`. Links in alerts keep the old address until you do.

## Links

- [OpenObserve website](https://openobserve.ai)
- [OpenObserve source on GitHub](https://github.com/openobserve/openobserve)
- [OpenObserve docs](https://openobserve.ai/docs/)
- [Send data to OpenObserve](https://openobserve.ai/docs/ingestion/)
- [Search API](https://openobserve.ai/docs/reference/api/search/search/)
- [Fly Log Shipper](https://docs.fly.io/monitoring/exporting-logs)
