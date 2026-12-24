Healthchecks watches cron jobs and other scheduled tasks. Each job calls its own ping URL when it runs, and Healthchecks alerts you when a call doesn't come on time. People use it for backups, reports and certificate renewals. It is open source under the BSD 3-clause license.

## What you can do with Healthchecks

- Get an alert when the nightly database backup didn't run.
- Learn that a job failed: add the script's exit status to the ping URL.
- Send a start ping too, and see how long a run took or that it never finished.
- Send up to 10 kB of a script's output with its ping, so the error is there to read.
- Give a schedule as a cron expression, with a grace time for jobs that run late.

## Hosting Healthchecks on Fly.io

Healthchecks is a Python web app on port 8000 with a database. A second process, `sendalerts`, looks for late jobs and sends the alerts.

This template runs Healthchecks on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database. Both processes run on it, and sign-up is closed.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open a shell with `fly ssh console` and run `/opt/healthchecks/manage.py createsuperuser`. Give your email and a password, then sign in.
2. Select Add Check and set its schedule. Then add its ping URL to the end of your job, such as `curl -fsS -m 10 --retry 5 https://<app>.fly.dev/ping/<uuid>`.
3. Under Integrations, remove your email address, then add Slack, Microsoft Teams, PagerDuty, ntfy or a webhook. Without a mail server, alerts to your email fail.
4. For mail, set your own server with `fly secrets set`: `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` and `DEFAULT_FROM_EMAIL`. It uses port 587. Then add your address again.
5. To back up, run `python3 -c "import sqlite3; sqlite3.connect('/data/hc.sqlite').backup(sqlite3.connect('/tmp/hc.sqlite'))"` in `fly ssh console`. Then run `fly ssh sftp get /tmp/hc.sqlite` on your computer. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Healthchecks on Fly.io

- **It isn't on the server that runs the jobs.** When that server dies, Healthchecks is still up to tell you.
- **Any job can reach it.** A laptop or a server behind a firewall can call the public ping URL.
- **Script logs are encrypted at rest.** The output your jobs send goes to a Volume that Fly.io encrypts.

## Questions

### What doesn't work without a mail server?

Email alerts, reports and sign-in links. The sign-in page's email link never comes: use your password. Turn off Email Reports in each account's settings, because a due report stops Healthchecks. Two-factor setup and Set Password in Account Settings fail too: each first emails you a code. An invited teammate joins but gets no email, so set their password under Site Administration.

### How do I reset a lost password without email?

Run `createsuperuser` again with a second email address and sign in with it. Then open Site Administration in the Account menu, find your first account under Users and set a new password.

### Why isn't Discord under Integrations?

It needs a Discord app of your own, with `https://<app>.fly.dev/integrations/add_discord/` as its redirect address. Set its `DISCORD_CLIENT_ID` and `DISCORD_CLIENT_SECRET` with `fly secrets set`.

### Can it check that my website is up?

No, it only waits for pings. Use an uptime monitor such as Uptime Kuma or Gatus.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. In `fly.toml`, set `SITE_ROOT` to the new address, add the domain to `ALLOWED_HOSTS` after a comma, with no space, and deploy. Keep the old host there, so old ping URLs work.

## Links

- [Healthchecks website](https://healthchecks.io)
- [Healthchecks source on GitHub](https://github.com/healthchecks/healthchecks)
- [Monitoring cron jobs](https://healthchecks.io/docs/monitoring_cron_jobs/)
- [Settings for self-hosting](https://healthchecks.io/docs/self_hosted_configuration/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
