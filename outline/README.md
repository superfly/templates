# Outline

[Outline](https://www.getoutline.com) is a wiki where a team writes together, with live editing. This template runs the official image, version 1.14.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan.
- **One Upstash Redis database** on the Fixed 250MB plan, with eviction off.
- **One private Tigris bucket** for images and files.
- **Two generated secrets:** `SECRET_KEY`, which encrypts data, and `UTILS_SECRET`.

Destroying the app leaves Postgres, Redis and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $17.69 in Ashburn (`iad`): $3.69 for the Machine, $4 for Postgres and $10 for Redis. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create your workspace. The first visitor becomes the admin.
2. Add a passkey at `https://<app>.fly.dev/settings/passkeys`. Outline has no passwords: without a passkey or a sign-in provider, you can't get back in after you sign out.

## Let other people sign in

Other people need a sign-in provider. Create it with the provider, then save its values with `fly secrets set`.

| Sign-in | Create | Redirect URL | Secrets |
|---|---|---|---|
| Google | An OAuth client in Google Cloud | `https://<app>.fly.dev/auth/google.callback` | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` |
| Slack | A Slack app | `https://<app>.fly.dev/auth/slack.callback` | `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET` |
| OpenID Connect | A client at your provider | `https://<app>.fly.dev/auth/oidc.callback` | `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET`, `OIDC_ISSUER_URL` |
| Email link | An account at a mail service | none | `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM_EMAIL` |

Only Google was tried, with placeholder values. The other rows come from Outline's source.

## Known limits

- **Pay-as-you-go Redis costs more here.** Idle, Outline sent about 11 Redis commands a second: about $60 a month at $0.20 per 100,000. The fixed plan is $10.
- **One background job at a time** for each queue, set by `WORKER_CONCURRENCY_EVENTS` and `WORKER_CONCURRENCY_TASKS` in `fly.toml`. With Outline's default of 10, jobs waited up to 12 seconds: the worker keeps 10 reads open on one connection, and Upstash can hold an answer until the others time out. A long export or import holds up other tasks, but not notifications. Raise both only with a Redis server of your own.
- **Never change `SECRET_KEY`.** Outline encrypts data with it.
- **512 MB is the smallest size.** About 180 MB stays free. With 256 MB, Outline wasn't healthy in 4 minutes.
- **One Machine only** in this template.
- **For a custom domain,** run `fly certs add <domain>`, change `URL` in `fly.toml`, deploy, and change the redirect URL at the provider. A passkey belongs to one domain, so add a new one.
- **An upgrade changes the database.** Back up first: `fly mpg backup create <cluster id>`.
- **Each address gets 1,000 requests a minute.** After that, Outline answers 429 until the minute ends.
- Not tested: a real sign-in through a provider, email, and more than one user at a time.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Outline changes its database when it starts.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep copies of your own:** on the plan this template starts with, Managed Postgres keeps its daily backup for one day. Export Markdown, HTML or JSON from Outline's settings.
- **Save the secret key:** run `fly ssh console -C "printenv SECRET_KEY"`. It encrypts tokens and integration settings, not your documents.
- **Limit who can join:** set Allowed domains or Require invites under Settings > Security before you add a sign-in provider. With GitLab.com, or a Google app that isn't limited to your organization, strangers can sign in. Google sign-in works with Google Workspace accounts only.
- **Before you switch to your own domain,** set up a sign-in provider or email links. A passkey from the old address doesn't work on the new one.
- **Notion import** needs a Notion app that you create and connect first.
- **AI assistants** connect to the MCP server at `/mcp`. An admin can turn it off.

## Troubleshooting

- **The app doesn't start after you add a provider, and `fly secrets set` waits for minutes.** A value is wrong, often `OIDC_ISSUER_URL`. The reason is in `fly logs -a <app>`.
- **Uploads fail above 1 MB.** `FILE_STORAGE_UPLOAD_MAX_SIZE` is missing from `[env]`. This template sets 25 MB.
- **Old data is never cleaned up.** `cron` is missing from `SERVICES` in `[env]`. Outline's default leaves it out.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 16 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 41 s |
| Dec 17, 2026 | v0.5.36 | `iad` | 1 min 40 s |
| Dec 15, 2026 | v0.5.34 | `iad` | 2 min 28 s |

An image uploaded in a browser went to the bucket and loaded again. A document, its image and a passkey sign-in from a new browser survived a restart, a redeploy and an upgrade from 1.13.0.

The logo is [`public/images/icon-512.png`](https://github.com/outline/outline/blob/643188b2f3297b4bcd4d73e045f4d7ed29b67ec5/public/images/icon-512.png) from the Outline repo.
