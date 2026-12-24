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
- Not tested: email, and more than one person at once.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

`admin` and `admin` signed in, and after the password changed, `admin` was refused and the new password signed in. The session cookie was marked secure. A project, a task and an attached file survived a restart and a redeploy. An app on 1.2.59 upgraded to 1.2.60 with one deploy, and kept its password, project, task and file. With 10 visitors at once on the sign-in page, the Machine had 129 MB of memory free.

The logo is [`assets/img/adaptive-favicon.svg`](https://github.com/kanboard/kanboard/blob/e518e43787de3a9f82b9341f35660dc12b86b22f/assets/img/adaptive-favicon.svg) from the Kanboard repo.
