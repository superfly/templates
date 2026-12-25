# AstrBot

[AstrBot](https://astrbot.app) is an AI chat bot that you run from a web dashboard. It connects a model (OpenAI, Anthropic, DeepSeek, Ollama and others) to chat platforms such as Telegram, Discord, Slack, QQ and WeChat, with plugins, MCP tools and a knowledge base. This template runs v4.30.5 on a Machine.

## What it creates

- One `shared-cpu-1x` Machine with 512 MB, from the official image. It stays on, so bots stay connected to their chat platforms.
- A 1 GB volume at `/AstrBot/data`. It holds the settings, the chat history, the plugins and their packages, and the knowledge base.

It asks for one value: the first dashboard password. Leave it empty to get a generated one. The model key and the chat platform tokens go in the dashboard, not in the launch form.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Model calls are billed by the model's provider.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL and sign in as `astrbot` with that password.
3. Set a new password when the dashboard asks. The first password stops working.
4. Add a model provider with its API key, then connect a chat platform with its bot token.

## Known limits

- **The launch password is used once.** AstrBot reads it only on the first start, when no password is saved yet. Changing the Fly.io secret later does nothing: change the password in the dashboard.
- Not tested: a model call, a chat platform connection, and an upgrade to a later version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The bots are offline for a moment while the Machine restarts.
- **Back up:** export a backup in the dashboard under **System Settings**, **Maintenance**, and download it. It doesn't include the files the agent makes in its workspace: copy those with `fly ssh sftp get -R /AstrBot/data/workspaces`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Platforms that use webhooks:** set the external callback address under **System Settings**, **General** to `https://<app>.fly.dev`. Telegram and Discord don't need it.

## Troubleshooting

- **Sign-in says "验证尝试过于频繁" (too many tries).** Wait a few seconds and try again.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 18, 2026 | v0.5.38 | `iad` | 46 s |

The first password signed in and the dashboard asked for a new one. After the change, the first password and a wrong one were refused, and requests without a sign-in got 401. The new password still worked after a restart and a redeploy. At 512 MB, 10 signed-in dashboard requests at a time for a minute left 233 MB free, with the health check passing.

The logo is [`dashboard/public/favicon.svg`](https://github.com/AstrBotDevs/AstrBot/blob/153d3f119fbb090e3967e372856e661e30c23bc0/dashboard/public/favicon.svg) from the AstrBot repo.
