# Campfire

[Campfire](https://once.com/campfire) is group chat for a team: rooms, direct messages, file sharing, search and bots. This template runs the official image, version 1.10.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. The image runs the web app, its background jobs and a small Redis for live updates, all in the one Machine.
- **One volume:** 1 GB at `/rails/storage`, for the SQLite database and the uploaded files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET_KEY_BASE`, which signs sign-in sessions. Changing it signs everyone out.
- **One added file:** `fly_client_ip.rb`, copied into `/rails/config/initializers`. Fly Proxy adds the app's own address as the last hop of `X-Forwarded-For`, so without it Campfire sees one address for every visitor: the sign-in limit is shared, and banning one user bans everyone. The file makes Campfire use `Fly-Client-IP`, which Fly Proxy sets to the visitor's real address and overwrites when a visitor sends it.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Open the account settings to copy the join link, and send it to your team.

## Known limits

- **Push notifications are off.** They need a VAPID key pair, which the launch can't make. See Campfire's [configuration reference](https://github.com/basecamp/once-campfire/blob/v1.10.0/docs/configuration.md).
- **Email is off.** Without SMTP, people can't reset their own passwords. Set the `SMTP_` settings from Campfire's [configuration reference](https://github.com/basecamp/once-campfire/blob/v1.10.0/docs/configuration.md) to turn it on.
- **512 MB is the smallest size.** At 256 MB the health check never passed. At 512 MB it served 10 signed-in users at once for a minute with no errors and 168 MB free.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Campfire.
- **An upgrade changes the database.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: push notifications, email, video uploads, bots, an upgrade, and a custom domain.

## Troubleshooting

- **The Machine stops at once with `listen tcp :80: bind: permission denied`.** The image runs as a user that can't use port 80 on a Fly Machine. `HTTP_PORT = "8080"` in `fly.toml` and `internal_port = 8080` fix it.
- **The Machine tries to get a certificate and fails.** `DISABLE_SSL = "true"` is missing from `[env]`. Fly.io handles HTTPS.
- **Everyone gets "Too many requests", or a ban blocks everyone.** `fly_client_ip.rb` is missing from `/rails/config/initializers`. Check the `[[files]]` entry in `fly.toml`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 43 s |

The admin account and a message survived a restart and a redeploy, and the first-run page sent a second visitor away. Campfire logged each request with the visitor's real address, also when the request carried a made-up `Fly-Client-IP` and `X-Forwarded-For`, and also after a redeploy.

The logo is [`app/assets/images/logos/app-icon.png`](https://github.com/basecamp/once-campfire/blob/b48ff195ad4d7d50774db9ae563df07315cd1208/app/assets/images/logos/app-icon.png) from the Campfire repo.
