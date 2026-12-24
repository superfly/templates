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

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Add people:** under **Admin > Users**. Nobody can sign up.
- **Back up before an update:** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID) and wait until `fly mpg backup list <cluster id>` shows it finished. Umami updates its database when a new version starts.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Your own copy:** the Developer plan keeps its daily backup for one day. Run `fly mpg proxy <cluster id>`, then in a second terminal `pg_dump "postgresql://<user>:<password>@127.0.0.1:16380/<database>" -f umami.sql`. `fly ssh console -C "printenv DATABASE_URL"` shows all three. `pg_dump` can't be older than the database's Postgres.
- **Ad blockers:** EasyPrivacy blocks `script.js` on any address that starts with `umami.`, so pick another name for your domain. You can also set `TRACKER_SCRIPT_NAME` to a name such as `x.js` and `COLLECT_API_ENDPOINT` to a path such as `/api/x` under `[env]`, deploy, and copy the new tracking code.
- **MCP server:** set `MCP_ENABLED=1` under `[env]`, deploy, and make an API key.
- **Forgotten password:** Umami sends no reset email. Another admin can set a new password under **Admin > Users**, so make a second admin now. With no other admin, put a new bcrypt hash in the `user` table through `fly mpg connect <cluster id>`.
- **Own domain:** run `fly certs add <domain>`, point its DNS at the app, and open Umami there. It has no address setting. Copy the tracking code again and replace the old one on your sites.

## Troubleshooting

- **The Machine stops at start with `ERR_INVALID_URL` in the logs.** `DATABASE_URL` isn't set.
- **Every visitor shows the same country.** `CLIENT_IP_HEADER = "fly-client-ip"` is missing from `[env]`.
- **Requests time out under load.** The Machine needs at least 512 MB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36 | `iad` | 2 min 5 s |
| Dec 15, 2026 | v0.5.34 | `iad` | 2 min 53 s and 2 min 8 s (two runs) |

Sign-in, a page view and its stats worked. The data survived two redeploys. A page view with a faked address was recorded with the real one.

The logo is [`src/assets/logo.svg`](https://github.com/umami-software/umami/blob/49bcbfd7f9149eddf7ccb4384aa874ac2cd343a1/src/assets/logo.svg) from the Umami repo.
