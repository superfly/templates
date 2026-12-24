# CTFd

[CTFd](https://ctfd.io) runs a capture the flag contest: you add challenges and flags, players sign up and submit answers, and a scoreboard ranks them live. This template runs the official image, version 3.8.9.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/var/data`, for the SQLite database and uploaded files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET_KEY` signs the sessions.

## Monthly cost

About $3.84 in Ashburn (`iad`) when it runs all the time: $3.69 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/setup` right after the deploy. Name the contest, choose the settings, and create the admin account on the last page. Until you do, anyone who opens the URL can, and becomes the admin. CTFd has no setting that skips this page.
2. Go to **Admin Panel**, then **Challenges**, and add your first challenge.

## Known limits

- **Per-address limits need the right address.** CTFd limits sign-in attempts and records addresses by visitor. `REVERSE_PROXY = "2,1,1,1,0"` makes it read the visitor's address. With `true`, every visitor looks like Fly Proxy, and they share one sign-in limit.
- **A deploy or a stop signs everyone out.** So does a restart. Without Redis, CTFd keeps sessions in a cache inside the Machine, which starts empty each time. The data stays.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate contest.
- **512 MB is the size.** With 10 clients on the scoreboard for 60 seconds, 256 MB also held, with no failed requests, but only 55 MB of memory stayed free. A contest's first minutes bring the most players at once.
- **The first visit after a quiet time waits** a few seconds while the Machine starts. For a contest, set `auto_stop_machines = "off"` and `min_machines_running = 1` in `fly.toml` before it starts.
- **No email.** Password resets and email confirmation need a mail server, set under **Admin Panel**, **Config**, **Email**.
- Not tested: an upgrade, teams mode, and email.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 29 s |

The setup page made the admin and then closed to other visitors. A challenge and an uploaded file survived a restart and a redeploy. A second launch, after `REVERSE_PROXY` changed to `2,1,1,1,0`, showed the visitor's own address in the admin pages, where `true` had shown Fly Proxy's.

The logo is [`CTFd/themes/core/assets/img/ctfd.svg`](https://github.com/CTFd/CTFd/blob/5f345fbaa424e6a22b51addf7f27430927879ae2/CTFd/themes/core/assets/img/ctfd.svg) from the CTFd repo.
