# Campfire

[Campfire](https://once.com/campfire) is group chat for a team: rooms, direct messages, file sharing, search and bots. This template runs the official image, version 1.10.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. The image runs the web app, its background jobs and a small Redis for live updates, all in the one Machine.
- **One volume:** 1 GB at `/rails/storage`, for the SQLite database and the uploaded files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `SECRET_KEY_BASE`, which signs sign-in sessions, and `VAPID_PRIVATE_KEY` with `VAPID_PUBLIC_KEY`, the key pair for push notifications. A new `SECRET_KEY_BASE` signs everyone out. Changing the key pair stops push notifications in every browser that turned them on.
- **One added file:** `fly_client_ip.rb`, copied into `/rails/config/initializers`. Fly Proxy adds the app's own address as the last hop of `X-Forwarded-For`, so without it Campfire sees one address for every visitor: the sign-in limit is shared, and banning one user bans everyone. The file makes Campfire use `Fly-Client-IP`, which Fly Proxy sets to the visitor's real address and overwrites when a visitor sends it.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Open the account settings to copy the join link, and send it to your team.
3. Choose the bell at the top of a room to turn on push notifications in that browser. On an iPhone, add Campfire to the Home Screen first.

## Known limits

- **Email is off.** Without SMTP, people can't reset their own passwords. Set the `SMTP_` settings from Campfire's [configuration reference](https://github.com/basecamp/once-campfire/blob/v1.10.0/docs/configuration.md) to turn it on.
- **512 MB is the smallest size.** At 256 MB the health check never passed. At 512 MB it served 10 signed-in users at once for a minute with no errors and 168 MB free.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Campfire.
- Not tested: email, video uploads, bots, an upgrade, a custom domain, the bell in a browser, and an iPhone.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `/rails/script/admin/prepare-backup` in `fly ssh console`. Then run `fly ssh sftp get /rails/storage/backups/production.sqlite3` and `fly ssh sftp get -R /rails/storage/files`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Turn on email:** set `SMTP_ADDRESS`, `SMTP_USERNAME`, `SMTP_PASSWORD` and `MAILER_FROM_ADDRESS` with `fly secrets set`. People can then reset their own passwords.
- **Forgotten password, without email:** an admin copies a sign-in link from the person's profile. It works for 4 hours. To set a new password, also for a locked-out admin, run `/rails/script/admin/reset-password <email> "<new password>"` in `fly ssh console`.
- **Ban with care:** a ban deletes the person's messages and blocks everyone on their network.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `BASE_URL` in `fly.toml` to the new address and deploy, so links in emails use it.

## Troubleshooting

- **The Machine stops at once with `listen tcp :80: bind: permission denied`.** The image runs as a user that can't use port 80 on a Fly Machine. `HTTP_PORT = "8080"` in `fly.toml` and `internal_port = 8080` fix it.
- **The Machine tries to get a certificate and fails.** `DISABLE_SSL = "true"` is missing from `[env]`. Fly.io handles HTTPS.
- **Everyone gets "Too many requests", or a ban blocks everyone.** `fly_client_ip.rb` is missing from `/rails/config/initializers`. Check the `[[files]]` entry in `fly.toml`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.43 | `iad` | 45 s |

With the generated keys, a test client got a test notification and a new direct message through Firefox's push service. The push service refused both for a client registered with another key.

Tested on Dec 17, 2026: the admin account and a message survived a restart and a redeploy, and the first-run page sent a second visitor away. Campfire logged each request with the visitor's real address, also when the request carried a made-up `Fly-Client-IP` and `X-Forwarded-For`, and also after a redeploy.

The logo is [`app/assets/images/logos/app-icon.png`](https://github.com/basecamp/once-campfire/blob/b48ff195ad4d7d50774db9ae563df07315cd1208/app/assets/images/logos/app-icon.png) from the Campfire repo.
