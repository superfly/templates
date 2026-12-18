# Healthchecks

[Healthchecks](https://healthchecks.io) watches your cron jobs and scheduled tasks. Each job calls its own ping URL when it runs, and Healthchecks sends an alert when a ping doesn't come on time. This template runs the official image, version 5.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on, so it notices a missed ping.
- **One volume:** 1 GB at `/data`, for the SQLite database of checks and pings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET_KEY`, which keeps people signed in after a deploy.

It asks for nothing. You create the admin account after the deploy.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open a shell on the Machine: `fly ssh console -a <app>`.
2. In that shell, run `/opt/healthchecks/manage.py createsuperuser`, and give your email and a password. Healthchecks has no setting that creates the admin, and sign-up is closed.
3. Sign in at `https://<app>.fly.dev/accounts/login/` with that email and password.
4. Select **Add Check**, and make your job call the check's ping URL when it ends, such as `curl -fsS -m 10 --retry 5 https://<app>.fly.dev/ping/<uuid>`.
5. Under **Integrations**, add where alerts go, such as a webhook, Slack, Discord or ntfy.

## Known limits

- **No email until you add a mail server.** Email alerts, reports and sign-in links need SMTP: `fly secrets set -a <app> EMAIL_HOST=… EMAIL_HOST_USER=… EMAIL_HOST_PASSWORD=… DEFAULT_FROM_EMAIL=…`. Webhook and chat integrations work without it.
- **Sign-up is closed.** `REGISTRATION_OPEN = "False"` in `fly.toml`. Invite people to a project from its **Settings**, which needs email, or create their accounts the same way as the admin.
- **512 MB is the size.** It took 10 jobs pinging at once for a minute (1,479 pings) with no errors, with 155 MB free. At 256 MB the Machine never passed its health check.
- **One Machine only.** The data is in SQLite on one volume.
- **`fly ssh console --pty -C` gives no terminal,** so `createsuperuser` can't ask its questions that way. Open the shell first, as above.
- Not tested: typing the answers in the shell (the test passed them as options), an upgrade, email, and the integrations.

## Troubleshooting

- **`createsuperuser` says "Missing or invalid required argument: --email".** It ran without a terminal. Open the shell with `fly ssh console -a <app>`, then run it there.
- **Every page gives "Bad Request (400)".** `ALLOWED_HOSTS` doesn't hold the address in the browser. To add your own domain, add it after a comma in `[env]` in `fly.toml`, and deploy.
- **Ping URLs point to `localhost`.** `SITE_ROOT` is missing from `[env]`. Set it to the app's URL.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 31 s |

An admin made by `createsuperuser`, run with `--email` and `--password` over `fly ssh console -C`, signed in, and a wrong password was refused. A check and its ping survived a restart and a redeploy.

The logo is [`static/img/favicon.svg`](https://github.com/healthchecks/healthchecks/blob/484ecda4c6e0ff5779ee417811d58ccfb72c9803/static/img/favicon.svg) from the Healthchecks repo.
