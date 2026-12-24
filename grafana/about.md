Grafana turns metrics, logs and database queries into dashboards, and sends an alert when a number crosses a limit you set. This template runs the open source edition, under the AGPL.

## What you can do with Grafana

- Chart metrics from Prometheus, logs from Loki and rows from Postgres or MySQL next to each other on one dashboard.
- Get a message in Slack, Discord, Telegram, Microsoft Teams or PagerDuty when a query crosses a limit.
- Import a ready-made dashboard from Grafana's public library.
- Share one dashboard through a link that needs no sign-in.
- Add data sources and panels from the plugin catalog inside Grafana.

## Hosting Grafana on Fly.io

Grafana stores none of your metrics or logs. It asks each data source for them when a dashboard loads or an alert rule runs, so bring a database or metrics store. Its own database holds the users, dashboards, alert rules and data source settings.

This template runs Grafana on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that database and the plugins. The database is SQLite. Grafana's docs call that, and 512 MB of memory, enough for a trial. For production they recommend Postgres or MySQL (`GF_DATABASE_URL`) and at least 2 GB (`memory` under `[[vm]]` in `fly.toml`). Switch the database before you build much: moving the data later is up to you.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. Select Connections > Add new connection and add a data source.
2. Add people under Administration > Users and access > Users, on the Organization users tab. Sign-up and anonymous access are off. With no mail server, turn off "Send invite email" and copy the link from Pending Invites.
3. For alerts, open Alerting > Notification configuration, add a contact point and test it.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. A new version changes the database when it starts. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For your own copy, run `apk add sqlite`, then `sqlite3 /var/lib/grafana/grafana.db ".backup /tmp/grafana.db"` in `fly ssh console`. Copy it off with `fly ssh sftp get /tmp/grafana.db`.
6. Save the key that encrypts your data source passwords: `fly ssh console -C "printenv GF_SECURITY_SECRET_KEY"`. Without it, a restored database can't read them.

## Why run Grafana on Fly.io

- **It can chart the apps you already run here.** Fly.io collects metrics for your apps in a managed Prometheus. Add it as a data source with a Fly.io token, and you can alert on them too.
- **Databases can stay private.** Apps in one organization reach each other over a private network, so Grafana can query a Postgres there that has no public address.
- **Alert rules always run.** The Machine stays on to evaluate them.

## Questions

### Why don't my alerts arrive?

The contact point Grafana starts with is named "empty" and sends nothing. Add your own, then choose it in the alert rule or the default notification policy. Email also needs a mail server: set `GF_SMTP_ENABLED=true`, `GF_SMTP_HOST`, `GF_SMTP_USER`, `GF_SMTP_PASSWORD` and `GF_SMTP_FROM_ADDRESS`.

### Can a viewer change my database?

Yes, if the data source's database user can. Any signed-in user can query any data source, and Grafana doesn't check that the SQL is safe. Connect with a database user that has only `SELECT` rights.

### How do I reset the admin password?

In `fly ssh console`, run `grafana cli --homepath /usr/share/grafana admin reset-admin-password <new password>`. The password secret from the launch counts only on the first start.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `GF_SERVER_ROOT_URL` in `fly.toml` to the new address and run `fly deploy`. Until you do, links in alerts and invites use the old address.

## Links

- [Grafana website](https://grafana.com/oss/grafana/)
- [Grafana source on GitHub](https://github.com/grafana/grafana)
- [Grafana docs](https://grafana.com/docs/grafana/latest/)
- [Data sources](https://grafana.com/docs/grafana/latest/datasources/)
- [Dashboard library](https://grafana.com/grafana/dashboards/)
- [Metrics on Fly.io](https://docs.fly.io/monitoring/metrics)
