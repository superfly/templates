# Kutt

[Kutt](https://kutt.to) is a link shortener: it makes short links on your own address and counts how often each one is opened. This template runs the official image, version 3.2.7.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/var/lib/kutt`, for the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `JWT_SECRET`, which signs sign-in sessions.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/create-admin` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Paste a long URL on the home page to make a short link.

Sign-up is closed, and only signed-in users can make links. To add people, open **Admin** and create their accounts.

## Known limits

- **512 MB is the smallest size.** At 256 MB, Kutt runs out of memory as it starts. At 512 MB it served 10 visitors at once for a minute with no errors and 240 MB free.
- **Visits from bots and scripts aren't counted.** Kutt skips any visitor whose user agent looks like a bot, such as `curl`.
- **Email is off.** Without SMTP, password reset and email change don't work. Set the `MAIL_` settings from Kutt's [`.example.env`](https://github.com/thedevs-network/kutt/blob/v3.2.7/.example.env) to turn it on.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Kutt.
- **A custom domain for links** needs `fly certs add <domain>` and `DEFAULT_DOMAIN` in `fly.toml` changed to it.
- Not tested: email and a custom domain.

## Troubleshooting

- **The Machine restarts in a loop with "Out of memory" in the logs.** It has 256 MB. Kutt needs 512 MB.
- **Short links show the wrong address.** `DEFAULT_DOMAIN` in `fly.toml` must be the app's host, such as `<app>.fly.dev`, with no `https://`.
- **A link's visit count stays at 0.** The visits came from a script or a bot. Open the link in a browser.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 35 s |

The admin account and a short link survived a restart, a redeploy and an upgrade from 3.2.6, a second admin and a stranger's sign-up were refused, and visits from a browser were counted.

The logo is [`static/images/logo-github.png`](https://github.com/thedevs-network/kutt/blob/9d1c873897c3f5b9a1bd0c74dc5d23f2ed01f2ec/static/images/logo-github.png) from the Kutt repo.
