# Presenton

[Presenton](https://presenton.ai) makes slide decks from a prompt or a document with the AI model you choose, and exports them as PowerPoint or PDF. You bring the model: OpenAI, Gemini, Anthropic, a ChatGPT sign-in, Presenton Cloud or others. This template runs the official image, version v0.9.13-beta.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 1 GB at `/app_data`, for the SQLite database, your settings and keys, uploads and exports. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One input:** the admin password, generated unless you enter one. The admin account is `admin`, made at the first start.

## Monthly cost

About $13.54 in Ashburn (`iad`) if it runs all month: $13.39 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.70 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Your model provider's charges are extra.

## First sign-in

1. Save the admin password from the deploy's steps. To read it later: `fly ssh console -a <app> -C "printenv AUTH_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`. Presenton then asks for your text and image providers and their keys.

The admin account exists before anyone opens the URL, so a stranger can't take it. The admin adds other people in **Admin**, **Users**.

## Known limits

- **2 GB, one export at a time.** Each export runs Chromium. One at a time, exports took about 7 s (the first about 60 s) and at least 800 MB stayed free. At 1 GB, the first export didn't finish. Three exports at the same time filled 2 GB, left Chromium processes behind and failed the health check until a restart.
- **The first visit after a stop takes about 25 s.**
- **The password input only counts at the first start.** Changing `AUTH_PASSWORD` later does nothing unless you also set `AUTH_OVERRIDE_FROM_ENV=true`, as in Troubleshooting.
- **Usage tracking is off.** By default, Presenton records what you do in the browser, with the text of your slides, and sends it to its makers through Mixpanel. This template sets `DISABLE_ANONYMOUS_TRACKING = "true"`, which stops that.
- **A beta.** Only `-beta` tags exist so far.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: generation with a real model, image providers, web search and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** copy `/app_data` off with `fly ssh sftp get -R /app_data` when nobody is using the app. It holds the database, your settings and keys, uploads and exports. The Machine must be running, so open the app first. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **A lost admin password:** see Troubleshooting.

## Troubleshooting

- **The app stops answering after several exports.** Chromium filled the memory. Restart the Machine: `fly machine restart <machine id> -a <app>`.
- **You lost the admin password.** Set a new one with `fly secrets set AUTH_PASSWORD=<new> RESET_AUTH=true -a <app>`, sign in, then run `fly secrets unset RESET_AUTH -a <app>`. This also deletes every API key made in Presenton.
- **The decks are gone after a deploy.** The volume isn't mounted at `/app_data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 1 min 33 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 37 s |

The generated password signed in as `admin`, a wrong one got 401, and a stranger's account setup got 409. An API key survived a restart and a redeploy, a deck survived a restart, and a blank deck exported to PDF. On Dec 24, a browser that signed in and opened the settings sent nothing to Mixpanel.

The logo is [`electron/build/icon.iconset/icon_512x512.png`](https://github.com/presenton/presenton/blob/259ee3ad22195eb51f95b8ccb72d783457c14a4a/electron/build/icon.iconset/icon_512x512.png) from the Presenton repo.
