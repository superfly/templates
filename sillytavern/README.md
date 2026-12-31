# SillyTavern

[SillyTavern](https://sillytavern.app) is a chat app for AI characters and role-play. You bring the model: OpenAI, Anthropic, OpenRouter, a local server you reach over the internet, and many others. It keeps characters, chats, world info and settings. This template runs the official image, version 1.20.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 1 GB at `/home/node/app/data`, for characters, chats, settings and API keys. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two inputs:** a username (`admin` unless you change it) and a password, generated unless you enter one. The browser asks for them before it shows anything.

## Monthly cost

About $6.85 in Ashburn (`iad`) if it runs all month: $6.70 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.24 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Your model provider's charges are extra.

## First sign-in

1. Save the password from the deploy's steps. To read it later: `fly ssh console -a <app> -C "printenv SILLYTAVERN_BASICAUTHUSER_PASSWORD"`.
2. Open `https://<app>.fly.dev`, enter the username and password, then connect a model in **API Connections**.

The password protects the app from the first start, so there is no account for a stranger to take. To change it: `fly secrets set SILLYTAVERN_BASICAUTHUSER_PASSWORD=<new> -a <app>`.

## Known limits

- **1 GB, not 512 MB.** At each first start of a version, SillyTavern compiles its frontend, and at 512 MB that ran out of memory and the Machine restarted again and again. At 1 GB, under 10 page loads at a time for a minute, about 620 MB stayed free with no failures.
- **Sign-in limits are per visitor address.** After 5 wrong passwords in a minute, that address gets a 429 for a minute, also for the right password. `SILLYTAVERN_FORWARDEDHEADERS_TRUSTEDPROXIES` in `fly.toml` lists Fly.io's addresses, so that SillyTavern finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **Extensions installed for all users are lost at a deploy.** They go in the app's folder, not the volume. Extensions you install for yourself are kept.
- **The first visit after a stop takes about 15 s.** The first one after an upgrade takes about a minute, because SillyTavern compiles its frontend, and the page can time out once.
- **A model server on Fly.io's private network is blocked at first.** SillyTavern refuses private addresses, such as another app's `.internal` name. To allow them, add this line to `[env]` and deploy: `SILLYTAVERN_PRIVATEADDRESSWHITELIST_ALLOWEDRANGES = '["127.0.0.0/8", "::1/128", "fdaa::/16"]'`.
- **One Machine only.** The data is in files on one volume.
- Not tested: chats with a real model, image generation, and user accounts (`enableUserAccounts`).

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The first visit after an update takes about a minute.
- **Back up:** copy `/home/node/app/data` off with `fly ssh sftp get -R /home/node/app/data` when nobody is using the app. It holds your characters, chats, lorebooks, settings and API keys, so keep the copy private. The Machine must be running, so open the app first. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Move in from another computer:** import your character cards and lorebooks in the app. To bring a chat, select its character and import the chat file under **Manage chat files**.
- **Extensions:** install them for yourself, not for all users. The ones for all users are lost at a deploy.

## Troubleshooting

- **The browser keeps asking for the password, or the page says 429.** Someone at your address entered 5 wrong passwords in the last minute. Wait a minute. If everyone gets it, the app was made from an older version of this template: add the two `SILLYTAVERN_FORWARDEDHEADERS` lines and the `SILLYTAVERN_RATELIMITING` line from this template's `fly.toml` and deploy.
- **The Machine restarts again and again after an upgrade.** It ran out of memory while it compiled the frontend. Keep it at 1 GB or more.
- **The characters are gone after a deploy.** The volume isn't mounted at `/home/node/app/data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 9 s |

Without a password and with a wrong one, SillyTavern answered 401; the right one opened it. A character, a chat, a lorebook and a saved API key survived a restart, a redeploy and an upgrade from 1.19.1.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`public/img/logo.svg`](https://github.com/SillyTavern/SillyTavern/blob/210c84f12f8e44d4df1fda517a4f4135da458093/public/img/logo.svg) from the SillyTavern repo.
