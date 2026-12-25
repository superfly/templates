# Beszel

[Beszel](https://beszel.dev) shows the CPU, memory, disk, network and container use of your servers, keeps the history, and alerts you when a value crosses a limit. This template runs the hub, the web app that stores the data, from the official image, version 0.21.2. You install the small Beszel agent on each server you want to watch.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/beszel_data`, for the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Secrets:** the admin's email and password, from the launch form. Beszel makes its own SSH key on its first start and keeps it on the volume.
- **`APP_URL`** in `[env]`, so the agent install commands show the app's address.

Destroying the app deletes the volume and its history. The agents on your servers keep running until you remove them.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Save the admin password that the launch shows.
2. Open the app and sign in with the admin email and password. Beszel creates this account on its first start, so there is no sign-up page to close.
3. Open `https://<app>.fly.dev/_/#/settings`, sign in with the same email and password, add `Fly-Client-IP` as a trusted proxy header, and save. Until you do, Beszel sees Fly.io's proxy as the address of every visitor, so its limit of 10 sign-ins a minute is shared by everyone, and a stranger's wrong passwords lock you out too.
4. Select **Add System**, enter a name and your server's address, and copy the install command for Docker or the binary. Select **Add System** in that window to save, or the hub refuses the agent. Then run the command on your server. The command sets `HUB_URL` and `TOKEN`, so the agent connects out to the hub over HTTPS and your server needs no open port.

## Known limits

- **One Machine only.** The data is in SQLite on one volume.
- **The admin password opens two accounts,** one in Beszel and one in its admin area at `/_/`. A new password on one doesn't change the other.
- **People who can see a system can read its container logs,** and its service logs if you used the Linux command. `CONTAINER_DETAILS = "false"` in `[env]` hides container logs and details, not service logs, and container health alerts still quote log lines.
- **Keep `HUB_URL` and `TOKEN` in the agent's settings.** Without them, the hub must connect to the agent over SSH on port 45876, which needs that port open on your server.
- **Fly.io sets `Fly-Client-IP` itself** and replaces any value a visitor sends, so the header can't be used to dodge the limit.
- **The admin email and password are read only on the first start.** Changing the secrets later does nothing. Change the password in the app.
- Not tested: alerts by email or chat, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Alerts:** none is on at first. Turn them on with the bell next to each system. For chat, add a [Shoutrrr URL](https://beszel.dev/guide/notifications/) under **Settings > Notifications**, such as `discord://<token>@<webhook id>`. A plain `https://` webhook URL fails. Email needs your own mail server, set in `/_/#/settings/mail`.
- **Add people:** there is no sign-up. Add each person in the admin area at `/_/`, under **Users**. They see their own systems and the ones shared with them.
- **Back up:** open `/_/#/settings/backups`, create a backup and download it. The zip holds the database and the hub's key. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Know when the hub is down:** set `HEARTBEAT_URL` in `[env]` to a check in Healthchecks, with its period set to a few minutes, or a Push monitor in Uptime Kuma. Beszel calls it every minute.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `APP_URL` in `fly.toml` and deploy. Alert links and new install commands use it.

## Troubleshooting

- **A system stays "pending".** The agent can't reach the hub. Check that the agent's `HUB_URL` is `https://<app>.fly.dev` and that its `TOKEN` and `KEY` match the hub's **Add System** dialog.
- **The sign-in page asks to create an account.** The `USER_EMAIL` and `USER_PASSWORD` secrets were not set before the first start. Create the account now, before anyone else does, then set the secrets for the next launch.
- **Everyone gets "Too Many Requests" at sign-in.** The trusted proxy header isn't set. Set it as First sign-in says.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 25 s |

The admin from the launch form signed in. An agent on a second Machine connected over HTTPS and sent metrics. The system and its history survived a restart and a redeploy. Under 15 requests a second for 60 seconds, all answered 200, the hub kept 142 MB of 210 MB free.

The trusted proxy step was added after a second test on Dec 17, 2026: before it, 10 wrong passwords from one address made a sign-in from another address get "Too Many Requests"; after it, only the first address was limited.

The logo is [`internal/site/public/static/icon.svg`](https://github.com/henrygd/beszel/blob/c97759f0ca4badc824ab0ff43f1571cc3c8f3a72/internal/site/public/static/icon.svg) from the Beszel repo.
