# Chatwoot

[Chatwoot](https://www.chatwoot.com) is a customer support inbox, with live chat for your website and email. This template runs the official community image, `v4.21.0-ce`, as two processes: the web app and a background worker.

## What it creates

- **Two Machines:** one `web` and one `worker`, each `shared-cpu-1x` with 1 GB, always on.
- **One Managed Postgres cluster** on the Developer plan, with the `vector` and `pg_stat_statements` extensions on.
- **One Upstash Redis database** on the Fixed 250MB plan, with eviction off.
- **One private Tigris bucket** for uploads. The web process saves a file and the worker reads it, and two Machines can't share a volume.
- **Four generated secrets:** `SECRET_KEY_BASE` and three `ACTIVE_RECORD_ENCRYPTION_*` keys.

The release command loads the database schema on the first deploy, and migrates it on later ones. Destroying the app leaves Postgres, Redis and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $27.40 in Ashburn (`iad`): $6.70 for each Machine, $4 for Postgres and $10 for Redis. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create your admin account. Until you do, anyone who opens the URL can. Chatwoot has no setting that creates it.
2. Keep a copy of the three `ACTIVE_RECORD_ENCRYPTION_*` values. Chatwoot can't read what it encrypted without them. Read each one with `fly ssh console -a <app> -C "printenv ACTIVE_RECORD_ENCRYPTION_PRIMARY_KEY"`, and the same for the other two.
3. For email, set the `SMTP_*` settings from Chatwoot's docs.

## Known limits

- **Pay-as-you-go Redis costs more here.** The worker polls Redis all the time: 2,628 commands in 5 idle minutes, about $45 a month. The fixed plan is $10.
- **1 GB per Machine.** With 512 MB both ran out of memory. With 512 MB and 512 MB of swap they passed a light test, for $21.38 a month in all.
- **A worker can fail while the deploy is green.** The worker has no port, so it has no health check. Check `fly logs` after a deploy.
- **One web and one worker.** The Developer plan allows 20 Postgres connections, and the two Machines can open 15. A second worker would reach 25.
- **Keep the app, Postgres and Redis in one region.** Apart, the deploy took twice as long.
- **One conversation takes 200 messages a minute.** Chatwoot refuses the rest until the minute ends.
- Not tested: email, a custom domain, and the chat widget in a browser.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Then check `fly logs`: the worker has no health check.
- **Your own copy:** run `pg_dump "$DATABASE_URL" -Fc -f /tmp/chatwoot.dump` in `fly ssh console -g web`, then `fly ssh sftp get -g web /tmp/chatwoot.dump`. Attachments stay in the Tigris bucket, not in this copy. Keep it with the three `ACTIVE_RECORD_ENCRYPTION_*` values: without them, Chatwoot can't read saved mailbox passwords or two-factor secrets.
- **Turn on email:** set `SMTP_ADDRESS`, `SMTP_USERNAME`, `SMTP_PASSWORD` and `MAILER_SENDER_EMAIL` with `fly secrets set`. An invited agent must open an emailed link before they can sign in.
- **Add an agent without email:** invite them under **Settings > Agents**. Then open **Users** in `/super_admin`, edit the person, and fill in **Password** and **Confirmed at**. The first account opens `/super_admin`.
- **Facebook and Instagram:** save the keys of your own Meta app in `/super_admin`.
- **More traffic:** raise `memory` in `fly.toml` and deploy. Chatwoot's docs ask for 4 GB for up to 10,000 conversations a day.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `FRONTEND_URL` in `fly.toml` to the new address and deploy. Paste the chat script into your website again, because it holds the address.

## Troubleshooting

- **`permission denied to create extension "vector"` in the release command.** The extensions aren't on. Turn them on with `fly mpg databases extensions enable`, then deploy again. The app's own database user can't.
- **The release command hangs until it times out.** It needs 1 GB. Keep `[deploy.release_command_vm]` in `fly.toml`.
- **Uploads fail.** `S3_BUCKET_NAME` in `[env]` must name the bucket. `fly storage create` sets `BUCKET_NAME`, which Chatwoot doesn't read.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 3 min 37 s |
| Dec 17, 2026 | v0.5.36 | `iad` | 3 min 43 s |
| Dec 15, 2026 | v0.5.34 | `iad` | 3 min 41 s |

An incoming message with an image ran 14 jobs on the worker, and none failed. The admin's sign-in, the message and the image survived a restart of both Machines.

Changed after these tests: `release_command_timeout` is now 10 minutes.

The logo is [`public/brand-assets/logo_thumbnail.svg`](https://github.com/chatwoot/chatwoot/blob/098a6263a9702337dd344823908f41842f82aa8c/public/brand-assets/logo_thumbnail.svg) from the Chatwoot repo.
