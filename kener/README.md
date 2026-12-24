# Kener

[Kener](https://kener.ing) is a public status page. It checks your websites, APIs, DNS and servers on a schedule, shows their uptime, and lets you post incidents and maintenance. This template runs the official image, version 4.3.3, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database of monitors, results, incidents and accounts. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Upstash Redis database** on the Fixed 250MB plan, with eviction off. Kener runs its checks through a queue in Redis. It starts when Redis is down, but its checks stop.
- **One generated secret:** `KENER_SECRET_KEY`, which signs sessions and API keys.

Destroying the app leaves Redis, which keeps costing money until you destroy it too: `fly redis destroy <name>`.

## Monthly cost

About $13.84 in Ashburn (`iad`): $3.69 for the Machine, $0.15 for the volume and $10 for Redis. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/account/signin` right after the deploy and create your admin account. The first visitor becomes the admin, and sign-up closes after that. The password needs at least 8 characters, with an uppercase letter, a lowercase letter and a digit.
2. Under **Monitors**, select **New Monitor**, give it a name and save it. Then set its type and URL under **Configuration** and save that too. Until you do, it checks nothing.
3. A new monitor isn't on the status page yet. Select the **Home** page under **Page Visibility**.
4. Delete the two sample monitors, **Earth - Planet 3** and **Kener.ing**.

## Known limits

- **Pay-as-you-go Redis costs more here.** With only the two sample monitors, Kener sent about 24 Redis commands a second, which is about $120 a month at $0.20 per 100,000. With 30 monitors it sent more. The fixed plan is $10.
- **512 MB is the size.** With 30 monitors that check each minute, 10 visitors at once for 30 seconds got no errors, and 245 MB stayed free. At 256 MB the health check failed under the same load.
- **No email until you add a mail server.** Invitations, password resets and subscriber emails need SMTP or Resend: `fly secrets set -a <app> SMTP_HOST=… SMTP_PORT=… SMTP_USER=… SMTP_PASSWORD=… SMTP_SENDER=…`. For port 465, also set `SMTP_SECURE=1`.
- **Never change `KENER_SECRET_KEY`.** A new one signs everyone out and stops every API key.
- **For a custom domain,** run `fly certs add <domain>`, change `ORIGIN` in `fly.toml`, deploy, and change the site URL under **Site Configurations**. Forms work only at the address in `ORIGIN`.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: email, alerts, OpenID Connect, monitors other than HTTP, a Redis outage, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Alerts:** add a webhook, Slack or Discord under **Triggers**, then an alert that uses it under **Alerts**. Without both, Kener stays silent.
- **Keep a monitor private:** turn off its **Visible** switch under **Monitors**. Leaving it off every page isn't enough: its own page and badges stay public.
- **Fewer false outages:** a new monitor has a grace period of 1, so every failed check counts as downtime. Raise it to 3 in the monitor's general settings.
- **Back up:** open `fly ssh console` and run `sqlite3 /data/kener.sqlite.db ".backup /tmp/kener.db"`. Then run `fly ssh sftp get /tmp/kener.db` on your computer. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.

## Troubleshooting

- **"Cross-site POST form submissions are forbidden".** `ORIGIN` in `fly.toml` isn't the address in the browser. Set it to `https://<app>.fly.dev` or your domain, with no slash at the end, and deploy.
- **The sign-in page says "Set up not completed".** `KENER_SECRET_KEY`, `ORIGIN` or `REDIS_URL` is missing. Run `fly secrets list -a <app>`, and look for `ORIGIN` in `fly.toml`.
- **The health check fails.** Open `https://<app>.fly.dev/healthcheck`, or read `fly checks list -a <app>`. The answer says whether `db` or `redis` is down.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 41 s |

An admin created in the browser signed in, a second sign-up was refused, and 30 monitors survived a redeploy. In an earlier run of the same image, they also survived a restart.

The logo is [`static/kener.svg`](https://github.com/rajnandan1/kener/blob/6b9bd38d32ffc52f32d7b330784a6640ea2e22ea/static/kener.svg) from the Kener repo.
