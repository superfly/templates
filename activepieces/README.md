# Activepieces

[Activepieces](https://www.activepieces.com) connects apps with flows: something happens in one place, and the steps you drew run in others, with AI steps where you want them. This template runs the official image, `0.95.0`.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, for the editor, the API and the runs. It has no volume.
- **One Managed Postgres cluster** on the Basic plan, with the `vector` extension for the knowledge bases of AI agents.
- **One Upstash Redis database** on the 250 MB fixed plan, for the run queue. It doesn't evict keys.
- **One Tigris bucket** for run logs and files, which keeps them out of the database.
- **Two generated secrets:** `AP_ENCRYPTION_KEY`, which protects your saved connections, and `AP_JWT_SECRET`, which signs sessions.

This is the setup that Activepieces' docs recommend for production. Its single-container setup, with a built-in database and an in-memory queue, is for personal use.

Destroying the app leaves the Postgres cluster, the Redis database and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $61.39 in Ashburn (`iad`): $13.39 for the Machine, $38 for Postgres and $10 for Redis. Activepieces copies its whole catalog of app connections, more than a gigabyte, into Postgres. The $4 Developer plan is too small for that: sign-in and webhooks took up to a minute with it. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/sign-up` as soon as it's up, and create your account. The first account is the admin, and after it, sign-up is by invitation only.
2. Save the encryption key: `fly ssh console -a <app> -C "printenv AP_ENCRYPTION_KEY"`
3. Choose **Build a Flow > Start from scratch**.

For a first test, use the **Webhook** trigger with a **Return Response** step, publish the flow and call its URL.

## Known limits

- **Sign up right after the launch.** Until you do, anyone who finds the address can become the admin.
- **Code steps can read the app's settings.** Flows run without a sandbox, which is Activepieces' default for a server with one team. A Code step can read the app's secrets, so invite only people you trust with them.
- **The catalog takes about half an hour to fill** after the first launch. The app works meanwhile, and an app connection you can't find yet appears later.
- **One run at a time.** Others wait in the queue. Raise `AP_WORKER_CONCURRENCY` in `[env]`, with more memory.
- **A run can take up to 10 minutes.** `AP_FLOW_TIMEOUT_SECONDS` changes it.
- **Paid features are off.** The free edition has no SSO, SCIM, custom roles, audit logs, branding, Git sync or secret managers. They need a license from Activepieces.
- **No email yet.** Invitations and password resets need SMTP: `AP_SMTP_HOST`, `AP_SMTP_PORT`, `AP_SMTP_USERNAME`, `AP_SMTP_PASSWORD`, `AP_SMTP_SENDER_EMAIL` and `AP_SMTP_SENDER_NAME`, with `fly secrets set`.
- **Redis needs `?family=0`** at the end of `AP_REDIS_URL`: its private address is IPv6 only. The template adds it.
- Not tested: connections to other apps, AI steps, invitations, SMTP and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Keep the encryption key.** `fly ssh console -a <app> -C "printenv AP_ENCRYPTION_KEY"` prints it. Without it, a restored backup can't read your connections. Never change it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read [the breaking changes](https://www.activepieces.com/docs/about/breaking-changes) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `AP_FRONTEND_URL` in `fly.toml` to the new address and deploy. Webhook URLs change with it.

## Troubleshooting

- **`ENOTFOUND` in the logs.** `AP_REDIS_URL` lost its `?family=0`. Set it again with that ending.
- **Runs stay queued.** A long run is holding the only slot. Raise `AP_WORKER_CONCURRENCY`.
- **The Machine runs out of memory.** Run `fly scale memory 4096 -a <app>`.
- **A deploy takes a few minutes to replace the Machine.** It waits up to 5 minutes for running flows to finish.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 1 s |

The first account became the admin, and a second sign-up was refused. A published webhook flow answered in about half a second. The flow and its past runs were still there after a restart.

The logo is [`packages/web/public/logo.svg`](https://github.com/activepieces/activepieces/blob/a352bbd3e042b65c1aaca740f6a630447f9faa24/packages/web/public/logo.svg) from the Activepieces repo.
