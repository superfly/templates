# Firefly III

[Firefly III](https://www.firefly-iii.org) is a personal finance manager: accounts, transactions, budgets, bills, piggy banks, rules and reports. This template runs the official image, version 6.7.23.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next visit. The image runs as a container, because its process manager (s6-overlay) must be process 1.
- **One volume:** 1 GB at `/var/www/html/storage`, for the SQLite database, uploads and logs. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `APP_KEY`, which encrypts data and signs sign-ins. If it changes, Firefly III can't read what it encrypted. Keep it.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it runs all month: $3.69 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.28 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

Open `https://<app>.fly.dev/register` right after the deploy and create your account. Until you do, anyone who opens the URL can. After the first account, Firefly III closes sign-up; you can open it again in **Administration**.

## Known limits

- **Recurring transactions and bill reminders need a daily call.** Firefly III runs them when something calls its cron URL; this template doesn't. Copy the token under **Command line token** in your profile, and call `https://<app>.fly.dev/api/v1/cron/<token>` once a day from a scheduler you already use. Use the first account's token: it runs the jobs for every user.
- **Sign-in limits are per visitor address.** A few wrong passwords for an account block that address for up to a minute. `TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that Firefly III finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit. The limit slows guessing but doesn't stop it, so use a long password.
- **The first visit after a stop takes about 15 s.**
- **512 MB.** Under 10 page loads at a time for a minute, 295 MB stayed free with all answers 2xx. At 256 MB, 63 MB stayed free and a few answers failed.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: email, the data importer, and the API with personal access tokens.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** a full backup is the folders `/var/www/html/storage/database` and `/var/www/html/storage/upload`, plus `APP_KEY`. Firefly III's own export isn't a backup. Fly.io's daily snapshots of the Volume are kept 5 days, and `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. A restored copy needs the same `APP_KEY`, so don't change that secret or delete the app.
- **Missed recurring transactions:** Firefly III doesn't go back for the days when nothing called the cron URL. Add those by hand.
- **Invite someone:** at `https://<app>.fly.dev/settings/users`, invite their email address, then send them the link from the list. It works for two days.
- **Forgotten password:** under `[env]` in `fly.toml`, set `APP_LOG_LEVEL = "debug"` and run `fly deploy`. Ask for a reset on the sign-in page and open the link in `fly logs`. Then remove the line and deploy, so reset links stay out of the logs.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `APP_URL` in `fly.toml` to the new address and deploy. Password resets fail if the two don't match.

## Troubleshooting

- **Pages or forms point to `http://`.** `TRUSTED_PROXIES` is missing, so Firefly III doesn't trust Fly.io's proxy and builds links from its plain HTTP request. Keep the `TRUSTED_PROXIES` line in `fly.toml`.
- **Sign-in fails with the right password.** Someone at your address entered wrong passwords in the last minute. Wait a minute. If it happens to everyone, the app was made from an older version of this template: copy the `TRUSTED_PROXIES` line from this template's `fly.toml` and deploy.
- **The app restarts again and again with `s6-overlay-suexec: fatal: can only run as pid 1`.** It isn't running as a container. Keep `machine_config = "containers.json"` in `fly.toml`.
- **The accounts are gone after a deploy.** The volume isn't mounted at `/var/www/html/storage`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 40 s |

The first account registered, and a stranger then got "Registration is currently not available". An asset account and its balance survived a restart, a redeploy and an upgrade from 6.7.21.

On Dec 24, one address entered wrong passwords until it was refused, and the right password still worked from another address.

Changed after these tests: `COOKIE_SECURE` is on, so the session cookie is only sent over HTTPS. Checked on Dec 25 in a local container.

The logo is [`public/images/logo.png`](https://github.com/firefly-iii/firefly-iii/blob/b9a5f2f5393328d05eec154b2fcbc0754443a9ac/public/images/logo.png) from the Firefly III repo.
