# Grafana

[Grafana](https://grafana.com/oss/grafana/) shows your metrics, logs and database queries as dashboards, and sends alerts when a value crosses a line. It reads from Prometheus, Loki, Postgres, MySQL and many other data sources. This template runs the official image, version 13.4.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/var/lib/grafana`, for the SQLite database with the users, dashboards and data sources. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `GF_SECURITY_SECRET_KEY`, which encrypts the passwords of your data sources.

It asks for the password of the `admin` user.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/login` and sign in as `admin` with the password from the deploy.
2. Select **Connections**, then **Add new connection**, and add a data source.
3. Sign-up is off. To add people, invite them from **Administration**, then **Users**.

## Known limits

- **The admin password from the launch counts on the first start only.** After that, change it in Grafana, under your profile. `fly secrets set` has no effect on it.
- **Keep `GF_SECURITY_SECRET_KEY`.** With a new one, Grafana can't read the saved passwords of your data sources.
- **512 MB is the size.** It answered 10 users at once for a minute with no errors and about 160 MB free. At 256 MB the health check failed and Grafana didn't answer.
- **One Machine only.** The data is in SQLite on one volume.
- **No email.** Invites and alerts by email need SMTP settings (`GF_SMTP_*`). Alerts to Slack and other chat apps work without them.
- Not tested: alerts.

## Troubleshooting

- **The dashboards are gone after a deploy.** The volume isn't mounted at `/var/lib/grafana`. Check `[[mounts]]` and `fly volumes list`.
- **A data source says it can't decrypt its password.** `GF_SECURITY_SECRET_KEY` changed. Set the old value again, or enter each data source's password again.
- **Links in alerts point to `localhost:3000`.** `GF_SERVER_ROOT_URL` is missing from `[env]`. Set it to the app's URL.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 58 s |

The admin signed in with the password from the launch, a wrong password and a stranger's sign-up were refused, and a dashboard and a data source's saved password survived a restart, a redeploy and an upgrade from 13.4.0.

The logo is [`public/img/grafana_icon.svg`](https://github.com/grafana/grafana/blob/4382f47d9e675888cc1d547a3c6dd559b255a358/public/img/grafana_icon.svg) from the Grafana repo, at v13.4.0.
