# LangBot

[LangBot](https://langbot.app) runs AI chat bots on Telegram, Discord, Slack, LINE, WeChat, QQ and other platforms, with models, knowledge bases and plugins managed from one web dashboard. This template runs the official image, version 4.12.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 1 GB at `/app/data`, for the SQLite database, plugins and settings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **`DOCKER_ENV = "false"`:** in Docker, LangBot expects its plugin runtime and its Box sandbox in other containers. With this setting it starts them inside this Machine.

## Monthly cost

About $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume. Model usage is billed by each provider.

## First sign-in

1. **Create your admin account now.** The first person to open the app creates the admin. Do it before you share the address.
2. Under **Models**, add a provider and its API key.
3. Under **Bots**, connect a platform, such as Telegram with the token from BotFather, and choose a pipeline.

## Known limits

- **Box runs commands inside this Machine,** not in a separate sandbox container. Treat plugins and agent tools as trusted code.
- **One Machine only.** The database is SQLite on one volume.
- Not tested: a real bot on a chat platform, a model call, plugins from the marketplace, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The bots are offline for a moment while the Machine restarts.
- **Back up:** copy `/app/data` off with `fly ssh sftp get -R /app/data` when nobody is using the app. It holds the database, the plugins and the settings, with your keys and bot tokens in it, so keep the copy private. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Platforms that use webhooks,** such as LINE: copy the webhook address that LangBot shows for the bot. If it starts with `http://127.0.0.1:5300`, the app is from an older version of this template: add `API__WEBHOOK_PREFIX = "https://<app>.fly.dev"` under `[env]` in `fly.toml` and run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, and use the new address in `API__WEBHOOK_PREFIX`.

## Troubleshooting

- **Someone else created the admin.** Destroy the app and launch again, then create the admin first.
- **Plugins don't load.** Check `fly logs -a <app>` for `Connected to instance-scoped plugin runtime`. If it says `use websocket`, `DOCKER_ENV` is not `false`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 55 s |

The first account became the admin; a second attempt got "System already initialized". The API answered 401 without a token. With `DOCKER_ENV = "false"`, the plugin runtime and Box connected over stdio. The admin survived a restart and a redeploy. With `API__WEBHOOK_PREFIX` set to the app's URL, a LINE bot showed its webhook address at that URL. 25 API requests a second for 60 seconds, all 200, left 295 MB of 965 MB free.

The logo is [`res/logo-blue.png`](https://github.com/langbot-app/LangBot/blob/df40f3d9e209f8bd3f2ad08bc26d296103fa6da8/res/logo-blue.png) from the LangBot repo.
