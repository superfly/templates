# Firefly III

[Firefly III](https://www.firefly-iii.org) is a personal finance manager: accounts, transactions, budgets, bills, piggy banks, rules and reports. This template runs the official image, version 6.7.23.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next visit. The image runs as a container, because its process manager (s6-overlay) must be process 1.
- **One volume:** 1 GB at `/var/www/html/storage`, for the SQLite database, uploads and logs. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `APP_KEY`, which encrypts data and signs sign-ins. If it changes, Firefly III can't read what it encrypted. Keep it.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it runs all month: $3.69 for the Machine and $0.15 for the volume. While it is stopped, only the volume costs.

## First sign-in

Open `https://<app>.fly.dev/register` right after the deploy and create your account. Until you do, anyone who opens the URL can. After the first account, Firefly III closes sign-up; you can open it again in **Administration**.

## Known limits

- **Recurring transactions and bill reminders need a daily call.** Firefly III runs them when something calls its cron URL; this template doesn't. Set `STATIC_CRON_TOKEN` to 32 characters with `fly secrets set`, add it to `secrets` in `containers.json`, and call `https://<app>.fly.dev/api/v1/cron/<token>` once a day from a scheduler you already use.
- **Visitors share one address.** Firefly III sees Fly.io's edge address in place of each visitor's and counts failed sign-ins per address, so after a few wrong passwords from anyone, sign-in fails for everyone for up to a minute.
- **The first visit after a stop takes about 15 s.**
- **512 MB.** Under 10 page loads at a time for a minute, 295 MB stayed free with all answers 2xx. At 256 MB, 63 MB stayed free and a few answers failed.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: email, the data importer, and the API with personal access tokens.

## Troubleshooting

- **Pages or forms point to `http://`.** `TRUSTED_PROXIES` is missing, so Firefly III doesn't trust Fly.io's proxy and builds links from its plain HTTP request. Keep `TRUSTED_PROXIES = "172.16.0.0/12"` in `fly.toml`.
- **Sign-in fails for everyone with the right password.** Someone entered wrong passwords in the last minute. Wait a minute.
- **The app restarts again and again with `s6-overlay-suexec: fatal: can only run as pid 1`.** It isn't running as a container. Keep `machine_config = "containers.json"` in `fly.toml`.
- **The accounts are gone after a deploy.** The volume isn't mounted at `/var/www/html/storage`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 40 s |

The first account registered, and a stranger then got "Registration is currently not available". An asset account and its balance survived a restart, a redeploy and an upgrade from 6.7.21.

The logo is [`public/images/logo.png`](https://github.com/firefly-iii/firefly-iii/blob/b9a5f2f5393328d05eec154b2fcbc0754443a9ac/public/images/logo.png) from the Firefly III repo.
