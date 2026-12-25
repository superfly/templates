# Kanboard

[Kanboard](https://kanboard.org) is a simple kanban board. Each project has columns and swimlanes of tasks, with subtasks, comments, attached files, due dates and a calendar. It keeps its data in SQLite. This template runs version 1.2.60.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/var/www/app/data`, for the database and attached files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** The first account, admin, is in the database.

`fly.toml` also adds a short text file to `/etc/nginx/ssl`. The image writes a certificate for port 443 there at start and expects the folder to exist, and nginx doesn't start without that certificate. Fly Proxy serves HTTPS, so port 443 isn't used.

## Monthly cost

About $2.34 in Ashburn (`iad`) when it runs all the time: $2.19 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Open the app's address right after the launch.
2. Sign in as `admin` with the password `admin`.
3. Change the password now: open the admin's menu, then **My profile**, then **Change password**. Until you do, anyone who opens the address can sign in as admin.

## Known limits

- **Plugins don't last.** Kanboard keeps plugins outside the volume, so a deploy or a restart removes them. Its plugin installer is off by default.
- **The sign-in history shows a Fly Proxy address,** not the visitor's. Kanboard reads only `X-Real-IP` and `X-Forwarded-For` from proxies it trusts, and Fly Proxy's own addresses aren't a fixed list. Kanboard's lock after failed sign-ins counts by user name, so it still works.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Kanboard.
- **No rate limit in front.** Kanboard's docs advise against exposing it directly, and suggest a reverse proxy or a VPN, with rate limiting. Fly Proxy is a reverse proxy, but this template adds no rate limit. Use long passwords and two-factor sign-in. Kanboard also locks an account for 15 minutes after repeated failed sign-ins.
- Not tested: email, and more than one person at once.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read Kanboard's changelog first.
- **Back up:** choose **Settings**, then **Download the database**. While the Machine is still running, copy the attached files with `fly ssh sftp get -R /var/www/app/data/files`. **Upload the database**, on the same page, restores it. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Turn on the daily job:** at 8:00 UTC it sends overdue notices, updates the reports and runs scheduled actions, but not while the Machine is stopped. Set `auto_stop_machines` to `"off"` and `min_machines_running` to `1` in `fly.toml`, run `fly deploy`, and open the app once.
- **Turn on email:** use `fly secrets set` to set `MAIL_TRANSPORT` to `smtp`, `MAIL_FROM` and the `MAIL_SMTP_*` settings. Enter the app's URL under **Settings**, **Application settings**, so links in emails work. Each person then turns on notifications in their profile.
- **Lost password or two-factor device:** open the app so the Machine starts, then run `cd /var/www/app && ./cli user:reset-password admin` in `fly ssh console`. For two-factor sign-in, run `./cli user:reset-2fa admin` there.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change **Application URL** under **Settings**, **Application settings**, or links in emails keep the old address.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

`admin` and `admin` signed in, and after the password changed, `admin` was refused and the new password signed in. The session cookie was marked secure. A project, a task and an attached file survived a restart and a redeploy. An app on 1.2.59 upgraded to 1.2.60 with one deploy, and kept its password, project, task and file. With 10 visitors at once on the sign-in page, the Machine had 129 MB of memory free.

The logo is [`assets/img/adaptive-favicon.svg`](https://github.com/kanboard/kanboard/blob/e518e43787de3a9f82b9341f35660dc12b86b22f/assets/img/adaptive-favicon.svg) from the Kanboard repo.
