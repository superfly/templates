# Umami

[Umami](https://umami.is) is web analytics without cookies: page views, visitors and events for your websites. This template runs the official image, version 3.5.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan.
- **Two generated secrets:** `APP_SECRET` signs the sessions. `TWO_FACTOR_ENCRYPTION_KEY` turns on two-factor sign-in, and must be exactly 64 hex characters.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Sign in right after the deploy at `https://<app>.fly.dev/login` with `admin` and `umami`, and change the password. Until you do, anyone who knows Umami's default login can sign in. Umami has no setting for the first password.
2. Add your website under **Websites**.
3. Copy its tracking code into your site's `<head>`.

## Known limits

- **The default login works through the API until you change it.** The browser asks for a new password at the first sign-in, but the API doesn't.
- **The first page view after a quiet time waits.** The Developer plan pauses Postgres after 15 minutes with no connections. The first request that reads the database then took 6 to 8 seconds. None failed.
- **512 MB is the smallest size.** With 256 MB, 20 of 21 requests from 10 clients timed out.
- **Keep both generated secrets.** A new `APP_SECRET` signs everyone out. A new `TWO_FACTOR_ENCRYPTION_KEY` locks out users who set up two-factor sign-in.
- **For a busy site,** move the database to the Basic plan, $38 a month.
- Not tested: an upgrade, and Umami's optional Redis.

## Troubleshooting

- **The Machine stops at start with `ERR_INVALID_URL` in the logs.** `DATABASE_URL` isn't set.
- **Every visitor shows the same country.** `CLIENT_IP_HEADER = "fly-client-ip"` is missing from `[env]`.
- **Requests time out under load.** The Machine needs at least 512 MB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 15, 2026 | v0.5.34 | `iad` | 2 min 53 s and 2 min 8 s (two runs) |

Sign-in, a page view and its stats worked. The data survived two redeploys. A page view with a faked address was recorded with the real one.

**Changed since that test:** the test deployed with a launch manifest and a one-line Dockerfile, and its last run changed the default password with a script before the app was public. This template deploys the image as it is, with no script, and `notes` tells the user to change the password.

The logo is [`src/assets/logo.svg`](https://github.com/umami-software/umami/blob/49bcbfd7f9149eddf7ccb4384aa874ac2cd343a1/src/assets/logo.svg) from the Umami repo.
