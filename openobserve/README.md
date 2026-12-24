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
- Not tested: alerts and traces.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 36 s |

The admin signed in with the email and password from the launch, and a wrong password got 401. Sent logs could be searched, and they survived a restart, a redeploy and an upgrade from 1.2.0.

The logo is [`web/src/assets/images/pipeline/openobserve.svg`](https://github.com/openobserve/openobserve/blob/511456cd4a3169fc131b18ff3d8f59206df0ec5a/web/src/assets/images/pipeline/openobserve.svg) from the OpenObserve repo, at v1.2.0.
