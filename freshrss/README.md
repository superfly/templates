# FreshRSS

[FreshRSS](https://freshrss.org) is a feed reader that you run yourself. It follows websites, blogs, podcasts and YouTube channels by RSS or Atom, and fetches new articles on a schedule. Mobile apps connect to it through its API. This template runs the official image, version 1.31.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on, so it fetches the feeds every 20 minutes.
- **One volume:** 1 GB at `/var/www/FreshRSS/data`, for the settings and the SQLite database of feeds and articles. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No generated secrets.** FreshRSS makes its own salt at the install.

It asks for the password of the user `admin`. FreshRSS installs itself and creates that user at the first start, through `FRESHRSS_INSTALL` and `FRESHRSS_USER`.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open the app's URL and sign in as `admin` with the password from the deploy.
2. Select **Subscription management** > **Add a feed or category**, and paste the address of a site or its feed.
3. For a mobile app, set an API password in **Profile** and turn on the API in **Administration** > **Authentication**.

## Known limits

- **The install settings count on the first start only.** After that, FreshRSS skips the install and the user. Change the password in **Profile**. `fly secrets set` has no effect on it.
- **The password can't hold spaces.** The image's start script splits `FRESHRSS_USER` at spaces. Letters and digits are safe, and the password has a limit of 72 bytes.
- **Feeds refresh every 20 minutes.** `CRON_MIN` in `[env]` sets the minutes of each hour, as in cron, such as `"*/30"` or `"5,35"`.
- **256 MB is the size.** It held 10 people at once loading the article list for a minute (840 pages) with no errors, with 115 MB free. It is the smallest size.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: the API with a mobile app, and email.

## Troubleshooting

- **The first deploy fails with "FreshRSS error during the creation of a user".** The password held a space or a character that the shell reads. Destroy the app and deploy again with a password of letters and digits.
- **No new articles.** `CRON_MIN` is missing from `[env]`, or the Machine stopped. Keep `auto_stop_machines = "off"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 23 s |

`admin` signed in with the password from the launch, and a wrong password was refused. A feed and its articles survived a restart, a redeploy and an upgrade from 1.31.0, and the redeploy left the user and its password as they were.

The logo is [`p/themes/icons/icon.svg`](https://github.com/FreshRSS/FreshRSS/blob/09f4b078c8b93117f284072f345d56379250f51e/p/themes/icons/icon.svg) from the FreshRSS repo.
