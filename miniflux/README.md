# Miniflux

[Miniflux](https://miniflux.app) is a fast, minimalist feed reader for RSS and Atom, with an API that phone apps can use. This template runs the official image, version 2.3.7.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on, because it checks your feeds in the background. It has no volume.
- **One Managed Postgres cluster** on the Developer plan. It keeps your feeds, articles and settings.
- **One generated secret:** `ADMIN_PASSWORD`, for the user `admin`.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $6.19 in Ashburn (`iad`): $2.19 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the password that the launch shows. You can read it again with `fly ssh console -a <app> -C "printenv ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`.
3. Add a feed, or import an OPML file from your old reader, both on the **Feeds** page.
4. For a phone app, use whichever sign-in it asks for: an API key from **Settings > API Keys**, or Google Reader or Fever under **Settings > Integrations**, each with its own username and password.

There is no sign-up page. The admin adds people under **Settings > Users**.

## Known limits

- **`ADMIN_PASSWORD` only sets the first password.** After that, change it in Miniflux: a new value for the secret does nothing.
- **Postgres can fill up.** The Developer plan holds up to 5 GB. Miniflux removes read articles after 60 days and unread ones after 180 days, and keeps the ones you star.
- **One Machine only.** A second one needs Miniflux's feed scheduler turned off, which this template doesn't set up.
- Not tested: a custom domain, sign-in with Google or OpenID Connect, and the phone apps.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so also export your feeds as OPML now and then.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Miniflux changes its database when the new version starts, and the old image doesn't undo that.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `BASE_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **Nobody can sign in.** Run `fly ssh console -a <app> --pty -C "miniflux -reset-password"`. It asks for the username and a new password.
- **A feed stopped updating.** The **Feeds** page shows the error for that feed. Miniflux stops checking a feed after 3 errors in a row. Open the feed and refresh it by hand to start again.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 56 s |

`admin` signed in with the password from the launch, and a wrong password was refused. Three feeds, their articles and a star survived a restart and a redeploy. 10 callers at once on the article list for 45 seconds gave no errors, with about 135 MB free. On Dec 25, a new launch marked its session cookie Secure, and sign-in worked after a restart and a redeploy. On Dec 29, the one-line `--pty` reset set a new admin password, and the old one was refused.

The logo is [`internal/ui/static/bin/icon.svg`](https://github.com/miniflux/v2/blob/61f750bf457f20be6b70cf63183a68f6ebbf97b7/internal/ui/static/bin/icon.svg) from the Miniflux repo.
