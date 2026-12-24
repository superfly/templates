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
| Google Workspace | An OAuth client in Google Cloud | `https://<app>.fly.dev/auth/google.callback` | `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` |
| Slack | A Slack app | `https://<app>.fly.dev/auth/slack.callback` | `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET` |
| OpenID Connect | A client at your provider | `https://<app>.fly.dev/auth/oidc.callback` | `OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET`, `OIDC_ISSUER_URL` |
| Email link | An account at a mail service | none | `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM_EMAIL` |

Only Google was tried, with placeholder values. The other rows come from Outline's source. A personal Google account can't sign in, because Outline needs a Google Workspace domain.

**Before you share the address,** open **Settings > Security** and set the allowed domains or require invites. Without them, anyone who can sign in at your provider can join.

## Known limits

- **Pay-as-you-go Redis costs more here.** Idle, Outline sent about 11 Redis commands a second: about $60 a month at $0.20 per 100,000. The fixed plan is $10.
- **Never change or lose `SECRET_KEY`.** Outline encrypts data with it. Save a copy: `fly ssh console -a <app> -C "printenv SECRET_KEY"`.
- **512 MB is the smallest size.** About 180 MB stays free. With 256 MB, Outline wasn't healthy in 4 minutes.
- **One Machine only** in this template.
- **For a custom domain,** run `fly certs add <domain>`, change `URL` in `fly.toml`, deploy, and change the redirect URL at the provider. A passkey belongs to one domain, so set up a sign-in provider or email links first, or you can't get in at the new address.
- **An upgrade changes the database.** Back up first: run `fly mpg backup create <cluster id>`, and wait until `fly mpg backup list <cluster id>` shows it finished.
- **A full backup has three parts:** the database, `SECRET_KEY` and the files in the bucket. The Developer plan keeps each daily database backup for one day, so keep a copy of your own.
- **Each address gets 1,000 requests a minute.** After that, Outline answers 429 until the minute ends.
- Not tested: a real sign-in through a provider, email, and more than one user at a time.

## Troubleshooting

- **The app doesn't start after you add a provider, and `fly secrets set` waits for minutes.** A value is wrong, often `OIDC_ISSUER_URL`. The reason is in `fly logs -a <app>`.
- **Uploads fail above 1 MB.** `FILE_STORAGE_UPLOAD_MAX_SIZE` is missing from `[env]`. This template sets 25 MB.
- **Old data is never cleaned up.** `cron` is missing from `SERVICES` in `[env]`. Outline's default leaves it out.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 41 s |
| Dec 17, 2026 | v0.5.36 | `iad` | 1 min 40 s |
| Dec 15, 2026 | v0.5.34 | `iad` | 2 min 28 s |

An image uploaded in a browser went to the bucket and loaded again. A document, its image and a passkey sign-in from a new browser survived a restart, a redeploy and an upgrade from 1.13.0.

The logo is [`public/images/icon-512.png`](https://github.com/outline/outline/blob/643188b2f3297b4bcd4d73e045f4d7ed29b67ec5/public/images/icon-512.png) from the Outline repo.
