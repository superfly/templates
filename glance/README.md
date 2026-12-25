# Glance

[Glance](https://github.com/glanceapp/glance) is a start page for your browser: news and blog feeds, Hacker News, YouTube channels, the weather, a calendar and new releases of the projects you follow, on one page. This template runs the official image, version 0.8.8, with a password on the page.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume.** Glance keeps no data. Its page is all in `glance.yml`.
- **`glance.yml`,** copied into the Machine at `/app/config/glance.yml` at each deploy. It sets the password and the widgets.
- **Three secrets:** `GLANCE_ADMIN_PASSWORD` and `GLANCE_WEATHER_LOCATION` from the form, and a generated `GLANCE_SECRET_KEY` that signs the sign-in cookie.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. When nobody uses it, it stops, and costs only cents for its stored image. Outbound data is extra.

## First sign-in

1. Save the password that the launch shows.
2. Open the app and sign in as `admin`.
3. To change the page, edit `glance.yml` in your copy of this folder, then run `fly deploy -a <app>` in the folder. The [configuration guide](https://github.com/glanceapp/glance/blob/main/docs/configuration.md) lists every widget. Put an API token in a secret, such as `fly secrets set --stage -a <app> GITHUB_TOKEN=<token>`, and write it in `glance.yml` as `${GITHUB_TOKEN}`.

## Known limits

- **The first visit after a pause takes about 3 seconds,** while the Machine starts. The Machine stopped after about 7 minutes with no visits.
- **Each secret that `glance.yml` names must exist.** With one missing, Glance doesn't start.
- **5 wrong passwords lock out more than the one visitor.** Glance blocks an address for 5 minutes after 5 wrong passwords, and it takes the address from the last entry of `X-Forwarded-For`. Behind Fly.io that is the Fly.io edge server, not the visitor, so the block hits everyone who comes through the same edge. Glance has no setting to change this. `proxied: true` keeps the block to one edge: without it, Glance sees one internal address for every visitor.
- **256 MB is the size.** It served the page to 10 clients for 60 seconds with 148 MB free.
- **Some widgets need a key or are blocked from cloud servers,** such as Reddit and Twitch. The page in `glance.yml` uses only widgets that work without one.
- Not tested: an upgrade, and widgets other than the 8 on the page.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Change the page after a dashboard launch:** the layout is the `raw_value` under `[[files]]` in the saved `fly.toml`. Edit it there, or move its text into `glance.yml` and replace `raw_value` with `local_path = 'glance.yml'`. Then run `fly deploy`.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** Glance keeps no data. Keep `fly.toml` and `glance.yml` in Git.
- **Releases from GitHub:** GitHub allows 60 requests an hour without a token. Run `fly secrets set --stage GITHUB_TOKEN=<token>`, add `token: ${GITHUB_TOKEN}` to the releases widget, and run `fly deploy`.
- **Reddit:** it refuses servers that don't sign in. If you have an approved Reddit app, put its name, ID and secret under `app-auth`.
- **Add people:** list them under `auth.users` in `glance.yml`. Everyone sees the same pages.
- **Change the password:** `fly secrets set GLANCE_ADMIN_PASSWORD=<new password>`. Browsers that are signed in stay signed in for up to 14 days. To sign them out, run `fly secrets set GLANCE_SECRET_KEY="$(openssl rand -base64 64 | tr -d '\n')"`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Glance needs no change.

## Troubleshooting

- **The app doesn't start after a change to the page.** Run `fly logs -a <app>`. The mistake, with its line number or the missing secret, comes after `Config has errors`.
- **The deploy fails and the logs name an environment variable.** `glance.yml` names a secret that isn't set. Set it with `fly secrets set -a <app>`.
- **The logs say `secret-key must be exactly 64 bytes`.** `GLANCE_SECRET_KEY` changed. Make a new one with `docker run --rm glanceapp/glance secret:make` and set it.
- **Sign-in says there were too many attempts, with the right password.** Someone typed 5 wrong passwords through the same Fly.io edge. Wait 5 minutes.
- **A widget shows an error.** Its site refused the request. Check the widget's options in the configuration guide, or remove it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 31 s |

All 8 widgets loaded, the page asked for the password, the sign-in survived a restart and a redeploy, and the page answered in 2.5 s after the Machine stopped.

The logo is [`internal/glance/static/favicon.svg`](https://github.com/glanceapp/glance/blob/53aec7f392ca72143870dcb45526ec7c80a68f32/internal/glance/static/favicon.svg) from the Glance repo.
