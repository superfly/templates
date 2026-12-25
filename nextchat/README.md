# NextChat

[NextChat](https://github.com/ChatGPTNextWeb/NextChat) is a fast, light chat site for OpenAI models. It keeps each person's chats in their own browser, and an access code keeps strangers off your API key. This template runs the official image, version 2.16.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next visit.
- **No volume.** Chats and settings stay in each browser.
- **Two secrets from the inputs:** `OPENAI_API_KEY`, and `CODE`, the access code. A code is generated when you leave it empty.

## Monthly cost

About $2.19 in Ashburn (`iad`) when it runs all the time, for the Machine. It costs less when the Machine stops. Outbound data and OpenAI's own bill are extra.

## First sign-in

1. Save the access code that the launch shows. Later, read it with `fly ssh console -a <app> -C "printenv CODE"`.
2. Open `https://<app>.fly.dev` and send a message. NextChat asks for the access code. Enter it, and the chat uses your API key.
3. To let others in, give them the code. To have more than one, set `CODE` to several codes with commas between them: `fly secrets set CODE=code1,code2 -a <app>`.

## Known limits

- **The access code shows in the app's logs.** NextChat logs each code it gets, as plain text. Anyone who can read the app's logs on Fly.io can read it.
- **A visitor with their own API key needs no code.** NextChat then sends their chats to OpenAI with their key, not yours. To stop that, set `HIDE_USER_API_KEY = "1"` in `[env]`.
- **Chats don't follow a person between browsers.** NextChat can sync them through a WebDAV server or Upstash, set in its settings.
- **256 MB is the size,** the smallest there is. With 10 clients on the home page for 60 seconds, then 10 on the settings API for 30 seconds, no request failed, and 98 MB of 210 MB stayed free.
- **The image's last release is from July 2025.** The repo has had commits since.
- Not tested: a real chat (the test used a placeholder key, which OpenAI refused, as expected), other providers, and sync.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Nothing to back up on the server.** Chats are in each person's browser. Export them in NextChat's settings, or set up sync there with a WebDAV server or Upstash.
- **Change the access code:** `fly secrets set CODE=<new> -a <app>`. The old code stops working after the restart.
- **Other providers and models:** set `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY` or `DEEPSEEK_API_KEY` with `fly secrets set`. Choose the models people see with `CUSTOM_MODELS` and `DEFAULT_MODEL` under `[env]` in `fly.toml`, then run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 28 s |

Without the access code and with a wrong one, NextChat refused to chat. With the right one, it sent the request to OpenAI with the app's key. The code still worked after a restart and a redeploy.

The logo is [`app/icons/logo.svg`](https://github.com/ChatGPTNextWeb/NextChat/blob/557a2cce357749c6fb3176d42e03ff6f7de4d355/app/icons/logo.svg) from the NextChat repo.
