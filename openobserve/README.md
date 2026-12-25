# OpenObserve

[OpenObserve](https://openobserve.ai) stores your apps' logs, metrics and traces, and searches them with SQL. It has dashboards and alerts, and takes data from OpenTelemetry, Fluent Bit, Vector and its own HTTP API. This template runs the official image, version 1.3.0, with its data and settings on one volume.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 3 GB at `/data`, for the stored data and the settings database. Fly.io takes a snapshot each day and keeps it for 5 days.

It asks for the admin's email and password.

## Monthly cost

About $7.15 in Ashburn (`iad`): $6.70 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open the app's URL and sign in with the admin email and password from the deploy.
2. Select **Data sources** for the commands that send logs, metrics and traces. Your apps send data to `https://<app>.fly.dev` with the same email and password, or with a token from **Data sources**.
3. To add people, select **Settings**, then **IAM**, then **Users**. Nobody can sign up on their own.

## Known limits

- **The password needs a lowercase and an uppercase letter, a digit and a symbol,** and 8 to 128 characters. With a weaker one, OpenObserve stops at start. The default starts with `Oo1-` for that reason.
- **The admin from the launch is made on the first start only.** After that, change the password in OpenObserve.
- **The volume fills with your data.** Extend it with `fly volumes extend`, and set how long each stream keeps data in its settings.
- **1 GB is the smallest size.** It took 10 senders of 100 log lines each for a minute (about 144,000 lines) and 10 searches at once, with no errors and at least 340 MB free. More data or wide searches need more memory.
- **Keep `ZO_MEMORY_BUDGET_PERCENT = "90"` at 1 GB.** OpenObserve needs 256 MB for searches at start, and its default share of 1 GB is a little less, so without the setting it stops at start.
- **An upgrade from 1.2.0 can't be undone.** It changes the settings database, and 1.2.0 doesn't start on it after that. Take a snapshot first: `fly volumes snapshots create <volume id>`.
- **One Machine only.** The data is on one volume.
- **OpenTelemetry over gRPC (port 5081) isn't open.** Send over HTTP to port 443.
- **In the open source edition everyone you add is an admin.** Single sign-on, roles with fewer rights, audit trails and redaction of sensitive data are in the Enterprise edition, under a commercial license that is free up to 50 GB of data a day.
- **You can't delete one log line.** You can delete a whole stream under **Data > Streams**, or whole hours of a stream with the API. Everything else stays until the stream's retention time ends, so keep passwords out of your logs.
- Not tested: alerts and traces.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Set the retention first:** the default is 10 years, and the disk can fill first. Set `ZO_COMPACT_DATA_RETENTION_DAYS` under `[env]` in `fly.toml` and run `fly deploy`, or set the days for one stream under **Data > Streams**. `fly volumes extend <volume id> -s <size in GB>` makes the disk larger.
- **Add people:** open **Settings > IAM > Users** and give each person a password. Nobody can sign up.
- **Alerts:** add chat and webhook destinations under **Reliability > Notification Destinations**. Email needs your own mail server: set `ZO_SMTP_ENABLED=true`, `ZO_SMTP_HOST`, `ZO_SMTP_PORT`, `ZO_SMTP_USER_NAME`, `ZO_SMTP_PASSWORD` and `ZO_SMTP_FROM_EMAIL`.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the settings database, and the old one may then not start.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** export each dashboard as JSON, and read logs out with the [search API](https://openobserve.ai/docs/reference/api/search/search/). Fly.io's daily snapshots, kept 5 days, are a copy of the whole Volume.
- **Forgotten password:** run `fly secrets set ZO_ROOT_USER_PASSWORD='<password>'` with a new one that has a lowercase and an uppercase letter, a digit and a symbol. Then run `fly machine exec <machine id> "/openobserve reset -c root"` (`fly machine list` shows the ID) and `fly apps restart <app>`.
- **Own domain:** run `fly certs add <domain>`, point its DNS at the app, set `ZO_WEB_URL` in `fly.toml` to the new address and run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 36 s |

The admin signed in with the email and password from the launch, and a wrong password got 401. Sent logs could be searched, and they survived a restart, a redeploy and an upgrade from 1.2.0.

The logo is [`web/src/assets/images/pipeline/openobserve.svg`](https://github.com/openobserve/openobserve/blob/511456cd4a3169fc131b18ff3d8f59206df0ec5a/web/src/assets/images/pipeline/openobserve.svg) from the OpenObserve repo, at v1.2.0.
