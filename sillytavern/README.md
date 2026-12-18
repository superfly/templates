# SillyTavern

[SillyTavern](https://sillytavern.app) is a chat app for AI characters and role-play. You bring the model: OpenAI, Anthropic, OpenRouter, a local server you reach over the internet, and many others. It keeps characters, chats, world info and settings. This template runs the official image, version 1.19.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 1 GB at `/home/node/app/data`, for characters, chats, settings and API keys. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two inputs:** a username (`admin` unless you change it) and a password, generated unless you enter one. The browser asks for them before it shows anything.

## Monthly cost

About $6.85 in Ashburn (`iad`) if it runs all month: $6.70 for the Machine and $0.15 for the volume. While it is stopped, only the volume costs. Your model provider's charges are extra.

## First sign-in

1. Save the password from the deploy's steps. To read it later: `fly ssh console -a <app> -C "printenv SILLYTAVERN_BASICAUTHUSER_PASSWORD"`.
2. Open `https://<app>.fly.dev`, enter the username and password, then connect a model in **API Connections**.

The password protects the app from the first start, so there is no account for a stranger to take. To change it: `fly secrets set SILLYTAVERN_BASICAUTHUSER_PASSWORD=<new> -a <app>`.

## Known limits

- **1 GB, not 512 MB.** At each first start of a version, SillyTavern compiles its frontend, and at 512 MB that ran out of memory and the Machine restarted again and again. At 1 GB, under 10 page loads at a time for a minute, 234 MB stayed free with no failures.
- **Visitors share one address.** SillyTavern sees Fly.io's proxy in place of each visitor, so all visitors share its sign-in limit: after 5 wrong passwords in a minute from anyone, the right password also gets 429 for a minute. Its setting to read the address from headers trusts `X-Real-IP` or the first `X-Forwarded-For` entry, which a visitor can write, so it stays off.
- **Extensions installed for all users are lost at a deploy.** They go in the app's folder, not the volume. Extensions you install for yourself are kept.
- **The first visit after a stop takes about 15 s.**
- **One Machine only.** The data is in files on one volume.
- Not tested: chats with a real model, image generation, user accounts (`enableUserAccounts`) and an upgrade.

## Troubleshooting

- **The browser keeps asking for the password, or the page says 429.** Someone entered 5 wrong passwords in the last minute. Wait a minute.
- **The Machine restarts again and again after an upgrade.** It ran out of memory while it compiled the frontend. Keep it at 1 GB or more.
- **The characters are gone after a deploy.** The volume isn't mounted at `/home/node/app/data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 1 min 5 s |

Without a password and with a wrong one, SillyTavern answered 401; the right one opened it. A character survived a restart and a redeploy.

The logo is [`public/img/logo.svg`](https://github.com/SillyTavern/SillyTavern/blob/210c84f12f8e44d4df1fda517a4f4135da458093/public/img/logo.svg) from the SillyTavern repo.
