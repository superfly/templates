# Chatwoot

[Chatwoot](https://www.chatwoot.com) is a customer support inbox, with live chat for your website and email. This template runs the official community image, `v4.20.3-ce`, as two processes: the web app and a background worker.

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
2. Keep a copy of the three `ACTIVE_RECORD_ENCRYPTION_*` values. Chatwoot can't read what it encrypted without them.
3. For email, set the `SMTP_*` settings from Chatwoot's docs.

## Known limits

- **Pay-as-you-go Redis costs more here.** The worker polls Redis all the time: 2,628 commands in 5 idle minutes, about $45 a month. The fixed plan is $10.
- **1 GB per Machine.** With 512 MB both ran out of memory. With 512 MB and 512 MB of swap they passed a light test, for $21.38 a month in all.
- **A worker can fail while the deploy is green.** The worker has no port, so it has no health check. Check `fly logs` after a deploy.
- **One web and one worker.** The Developer plan allows 20 Postgres connections, and the two Machines can open 15. A second worker would reach 25.
- **Keep the app, Postgres and Redis in one region.** Apart, the deploy took twice as long.
- Not tested: the Fixed 250MB Redis plan (the test used pay-as-you-go), email, a custom domain, an upgrade, and the chat widget in a browser.

## Troubleshooting

- **`permission denied to create extension "vector"` in the release command.** The extensions aren't on. Turn them on with `fly mpg databases extensions enable`, then deploy again. The app's own database user can't.
- **The release command hangs until it times out.** It needs 1 GB. Keep `[deploy.release_command_vm]` in `fly.toml`.
- **Uploads fail.** `S3_BUCKET_NAME` in `[env]` must name the bucket. `fly storage create` sets `BUCKET_NAME`, which Chatwoot doesn't read.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 15, 2026 | v0.5.34 | `iad` | 3 min 41 s |

An incoming message with an image ran 14 jobs on the worker, and none failed. The admin's sign-in, the message and the image survived a restart of both Machines.

**Changed since that test:** the test made the admin with a script in the release command, from a typed email and a generated password. This template has no script and no input: `notes` tells the user to create the admin. The release command is otherwise the same.

The logo is [`public/brand-assets/logo_thumbnail.svg`](https://github.com/chatwoot/chatwoot/blob/098a6263a9702337dd344823908f41842f82aa8c/public/brand-assets/logo_thumbnail.svg) from the Chatwoot repo.
