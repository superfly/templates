# Hermes Agent

[Hermes Agent](https://hermesagent.com) is an AI agent from Nous Research. You talk to it in a browser, or from Telegram, Discord, Slack and other chat apps. This template runs the official image, v0.23.3, with no public address.

More about Hermes on Fly.io: [Run Hermes Agent on Fly.io](https://docs.fly.io/blueprints/hermes-agent-on-fly-io).

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/opt/data`, for the settings, API keys, chats and skills.
- **Two generated secrets:** the dashboard's password, and the key that signs its sessions.
- **No public address.** You reach the dashboard through a tunnel from your computer.

It asks for an OpenRouter API key.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. The model provider bills its own usage.

## First sign-in

You need [flyctl](https://docs.fly.io/flyctl/install) on your computer.

1. Open the tunnel: `fly proxy 9119 -a <app>`
2. Read the password: `fly ssh console -a <app> -C "printenv HERMES_DASHBOARD_BASIC_AUTH_PASSWORD"`
3. Open `http://localhost:9119` and sign in as `admin`. Hermes takes about two minutes to start.
4. To talk to Hermes from a chat app, connect one under **Channels**.

## Known limits

- **The dashboard is private on purpose.** Whoever signs in can change the API keys and use a terminal on the Machine. Hermes' own docs advise against a password alone on the public internet.
- **No health check.** `fly proxy` needs the dashboard on IPv6, and Fly.io's health checks use IPv4. So the deploy ends before Hermes is ready.
- **This size fits v0.23.3 only.** It uses about 650 MB at rest and 750 MB with one chat open. Hermes v1.0.4 didn't fit in 1 GB and needs 2 GB, about $12.85 a month.
- **One Machine only.** The data is in SQLite on one volume.
- **A chat bot can't sleep.** Hermes opens the connections to the chat apps itself, so a message can't wake a stopped Machine or a Sprite.
- Not tested: a real answer from a model, a connected chat app, and a Sprite. The tests used a placeholder key.

## Troubleshooting

- **The Machine never starts, and the logs are empty.** A secret listed in `containers.json` doesn't exist. Compare the list with `fly secrets list -a <app>`.
- **`localhost:9119` doesn't answer.** Wait two minutes after the deploy, and check that `fly proxy` still runs.
- **You can sign in, but Hermes doesn't answer.** The API key is wrong or has no credit.
- **The dashboard never starts after you change `containers.json`.** The image's first program must be process 1, so Hermes must stay a container.

## Last tested

| Date | flyctl | Region | Time |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36, `fly deploy` | `iad` | at most 1 min 45 s to the first answer |
| Dec 15, 2026 | none: deployed through the deployments API | not recorded | 92 s and 81 s to deployed (two runs) |

A wrong password was refused, the generated one worked, and the app had no public IP address.

The logo is [`assets/icon-master.svg`](https://github.com/NousResearch/hermes-agent/blob/c2b69de66d847318f05356c666f21e046d2e9468/assets/icon-master.svg) from the Hermes Agent repo.
