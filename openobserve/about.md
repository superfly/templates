OpenObserve collects the logs, metrics and traces of your apps in one place, and lets you search and chart them and set alerts. Teams run it as a self-hosted alternative to Datadog or Elasticsearch. This template runs the open source edition, under the AGPL.

## What you can do with OpenObserve

- Search the logs of all your apps with SQL, and chart metrics with SQL or PromQL.
- Follow one request across services in a trace, and see which step was slow.
- Send data from OpenTelemetry, Fluent Bit, Vector, Prometheus or plain HTTP.
- Get a message in Slack, Discord or PagerDuty when a query finds too many errors.
- Collect the logs of your Fly.io apps with the Fly Log Shipper, a separate app.

## Hosting OpenObserve on Fly.io

OpenObserve is one program. It writes the data as compressed Parquet files and keeps users, dashboards and settings in a SQLite database, so it needs no other service.

This template runs OpenObserve on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data files and the database. The separate gRPC port for OpenTelemetry isn't open, so choose OTLP over HTTP in your collector.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in with the admin email and password from the launch.
2. Set how long to keep data before you send much. The default is 10 years, and the disk can fill first. Set `ZO_COMPACT_DATA_RETENTION_DAYS` under `[env]` in `fly.toml` and run `fly deploy`, or set the days for one stream under Data > Streams. `fly volumes extend <volume id> -s <size in GB>` makes the disk larger.
3. Open Data > Data sources and copy the setup for your app or collector.
4. Add people under Settings > IAM > Users and give each a password. Nobody can sign up. In this edition everyone you add is an admin.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the settings database, and the old one may then not start. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For copies elsewhere, export each dashboard as JSON, and read logs out with the search API.

## Why run OpenObserve on Fly.io

- **Logs arrive all day.** The Machine stays on to take them in and to run scheduled alerts.
- **Searches read a local disk.** The Parquet files are on an NVMe drive in the same server as the Machine.
- **Logs often contain more than you meant to log.** The Volume that keeps them is encrypted at rest.

## Questions

### How do I reset a lost admin password?

Run `fly secrets set ZO_ROOT_USER_PASSWORD='<password>'` with a new one that has a lowercase and an uppercase letter, a digit and a symbol. Then run `fly machine exec <machine id> "/openobserve reset -c root"` (`fly machine list` shows the ID) and `fly apps restart <app>`.

### Can I delete one log line?

Not one line. You can delete a whole stream under Data > Streams, or whole hours of a stream with the API. Everything else stays until the stream's retention time ends, so keep passwords out of your logs.

### What does the open source edition leave out?

Single sign-on, roles with fewer rights, audit trails and redaction of sensitive data are in the Enterprise edition, under a commercial license that is free up to 50 GB of data a day.

### Can alerts go out by email?

Yes, with your own mail server. Set `ZO_SMTP_ENABLED=true`, `ZO_SMTP_HOST`, `ZO_SMTP_PORT`, `ZO_SMTP_USER_NAME`, `ZO_SMTP_PASSWORD` and `ZO_SMTP_FROM_EMAIL`. Chat and webhook alerts need no mail server: add them under Reliability > Notification Destinations.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `ZO_WEB_URL` in `fly.toml` to the new address and run `fly deploy`.

## Links

- [OpenObserve website](https://openobserve.ai)
- [OpenObserve source on GitHub](https://github.com/openobserve/openobserve)
- [OpenObserve docs](https://openobserve.ai/docs/)
- [Send data to OpenObserve](https://openobserve.ai/docs/ingestion/)
- [Search API](https://openobserve.ai/docs/reference/api/search/search/)
- [Fly Log Shipper](https://docs.fly.io/monitoring/exporting-logs)
