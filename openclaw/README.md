# OpenClaw

[OpenClaw](https://openclaw.ai) is a personal AI agent. You talk to it in a browser, or from WhatsApp, Telegram, Discord, Slack and other chat apps. This template runs the official image, version 2026.12.20, with no public address.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with two containers:
  - `openclaw`: the agent and its web page, listening only inside the Machine.
  - `forward`: [socat](https://hub.docker.com/r/alpine/socat), a small program that passes connections from Fly.io's private network to OpenClaw. Fly.io's private network uses IPv6, and OpenClaw listens on IPv4 only.
- **One volume:** 1 GB at `/data`, for the settings, API keys, chats and the agent's files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `OPENCLAW_GATEWAY_TOKEN`, which you sign in with.
- **No public address.** You reach the page through a tunnel from your computer.

It asks for nothing. You connect an AI provider in the page.

## Monthly cost

About $13.54 in Ashburn (`iad`): $13.39 for the Machine and $0.15 for the volume. The AI provider bills its own usage.

## First sign-in

You need [flyctl](https://docs.fly.io/flyctl/install) on your computer.

1. Open the tunnel, and leave it running: `fly proxy 3000 -a <app>`
2. Read the token: `fly ssh console -a <app> -C "printenv OPENCLAW_GATEWAY_TOKEN"`
3. Open `http://localhost:3000`, paste the token as the **Gateway secret** and choose **Connect**.
4. Under **Models**, connect an AI provider.
5. To talk to OpenClaw from a chat app, set one up under **Channels**.

## Known limits

- **Never give this app a public address.** The forwarder makes every visitor look local to OpenClaw, and OpenClaw approves local browsers by itself. The token is the only lock, and whoever has it can run commands on the Machine.
- **Your organization's private network can reach it.** Other apps and people on that network still need the token.
- **Chat apps that send webhooks don't work,** because they need a public address. Apps that OpenClaw connects out to, such as Telegram in its default mode, don't need one.
- **2 GB is the size.** OpenClaw used about 1.2 GB with one browser open. At 1 GB it started, but had 25 MB free and froze for seconds at a time.
- **Only `/data` is kept.** Programs that the agent installs elsewhere on the Machine are gone after a restart.
- **To update,** change the image's version and digest in `fly.toml` and deploy. `openclaw update` doesn't work inside the image.
- **One Machine only.** The data is on one volume.
- Not tested: a real answer from a model, a connected chat app, the agent's browser, and an upgrade. The tests used a placeholder key.

## Troubleshooting

- **`localhost:3000` doesn't answer.** Check that `fly proxy` still runs, and that `fly checks list -a <app>` shows the check passing.
- **"This Gateway expects its token".** The token is wrong or missing. Read it again with the command above.
- **The Machine never starts, and the logs are empty.** A secret listed in `containers.json` doesn't exist. Compare the list with `fly secrets list -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.34 | `iad` | 2 min 12 s |

A wrong token was refused. The generated one signed in through `fly proxy`, and the browser was paired without a further step. A provider key saved in the page survived a restart and a redeploy. The app had no public IP address.

The logo is [`ui/public/favicon.svg`](https://github.com/openclaw/openclaw/blob/23b5b23cd946fc0ee2bdef0a5aed6b47a86b4ddd/ui/public/favicon.svg) from the OpenClaw repo.
