# Twenty

[Twenty](https://twenty.com) is an open source CRM: companies, people and deals in tables and boards that you can reshape, with workflows, an API and AI agents. This template runs the official image, `v2.75.0`.

## What it creates

- **One Machine:** `shared-cpu-4x` with 3 GB, always on. It runs two containers from the same image: `web` for the app and `worker` for background jobs such as workflows and email sync. It has no volume.
- **One Managed Postgres cluster** on the Developer plan.
- **One Upstash Redis database** on the 250 MB fixed plan, for the job queue and the cache. It doesn't evict keys.
- **One Tigris bucket** for attachments and avatars.
- **One generated secret:** `ENCRYPTION_KEY`, which signs sessions and protects the tokens of connected accounts.

Destroying the app leaves the Postgres cluster, the Redis database and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $34.78 in Ashburn (`iad`): $20.78 for the Machine, $4 for Postgres and $10 for Redis. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` as soon as it's up, and choose **Continue with Email**.
2. Enter your email address and a password, then name your workspace. You are its admin, and after it nobody can make a second workspace.
3. Fill in your profile and skip the invitations for now.

Twenty opens on a workspace with example companies and people. Delete them, or import your own from **Settings** as a CSV file.

## Known limits

- **Create the workspace right after the launch.** Until you do, anyone who finds the address can.
- **The first start takes about 5 minutes.** Twenty builds its database before it answers.
- **No email yet.** Password resets and invitations by email need your SMTP server. In **Settings > Admin Panel > Config**, search for `EMAIL_` and fill in `EMAIL_FROM_ADDRESS`, `EMAIL_FROM_NAME`, `EMAIL_SMTP_HOST`, `EMAIL_SMTP_PORT`, `EMAIL_SMTP_USER` and `EMAIL_SMTP_PASSWORD`, then set `EMAIL_DRIVER` to `SMTP`. It works within 15 seconds, with no deploy. Until then, invite people with the link in **Settings > Members**.
- **Gmail, Outlook and calendar sync need your own OAuth app** at Google or Microsoft, and AI features need a provider's key. Both go on the same page. Twenty's [setup guide](https://docs.twenty.com/developers/self-host/capabilities/setup) lists the settings.
- **Paid features are off.** SSO, custom roles with rules for each field and record, SCIM, audit logs and IP allowlists need a paid plan from Twenty.
- **Few database connections.** The Developer plan has few to share, so `PG_POOL_MAX_CONNECTIONS` is 4 for each container. Raise it with a larger Postgres plan.
- **Redis needs `?family=0`** at the end of `REDIS_URL`: its private address is IPv6 only. The template adds it.
- Not tested: a real mail provider, email and calendar sync, AI features and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it. The containers are in its `machine_config` line.
- **Keep the encryption key.** `fly ssh console -a <app> --container web -C "printenv ENCRYPTION_KEY"` prints it. Without it, a restored backup loses its connected accounts. Never change it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Twenty updates its own database when it starts, so read its [upgrade guide](https://docs.twenty.com/developers/self-host/capabilities/upgrade-guide) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `SERVER_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **The deploy ends unhealthy, or the page says "Unable to load Twenty".** The first database setup didn't finish, and Twenty doesn't resume it. `fly logs -a <app>` shows the step that failed. On a new app with no data, destroy the app and its Postgres cluster, Redis and bucket, then launch again.
- **The app is slow to answer after a launch.** The first start builds the database. `fly logs -a <app>` shows its progress.
- **Workflows or imports don't move.** The `worker` container runs them, and it starts only when `web` is healthy. `fly logs -a <app>` shows both.
- **`ENOTFOUND` in the logs.** `REDIS_URL` lost its `?family=0`. Set it again with that ending.
- **The Machine runs out of memory.** Run `fly scale memory 4096 -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 4 min 45 s |
| Dec 25, 2026 | v0.5.41 | `iad` | 3 min 58 s |
| Dec 24, 2026 | v0.5.41 | `iad` | 4 min 46 s |

The first visitor made the workspace and its admin account. A new company and a picture uploaded to the profile, which is stored in Tigris, were still there after a restart. After the mail settings were filled in on the Config page, a password reset email reached a test mail server, with no deploy.

The logo is [`packages/twenty-agent-skills/assets/twenty-logo.svg`](https://github.com/twentyhq/twenty/blob/b116290f5646cfee0f38f46d0655760982186440/packages/twenty-agent-skills/assets/twenty-logo.svg) from the Twenty repo.
