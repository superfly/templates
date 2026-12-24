# changedetection.io

[changedetection.io](https://github.com/dgtlmoon/changedetection.io) checks web pages on a schedule and tells you when they change, with the differences highlighted. It can send alerts by email, Discord, Slack, Telegram and many more. This template runs the official image, version 0.71.4.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stays on, so checks run on time.
- **A 1 GB volume** at `/datastore` for the watches, their history and the settings.
- **No secrets.** `BASE_URL` is set to the app's URL, for the links in alerts.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. **Do this now:** set a password. Until you do, anyone who opens the URL can see and change your watches. Open `https://<app>.fly.dev/settings`, enter a password in the General tab and save. From then on the app asks for it.
2. On the home page, paste a URL and choose **Watch**. The first check runs at once. Two example watches are there to start; delete them if you don't need them.
3. To get alerts, open **Settings**, then **Notifications**, and add a notification URL.

There is no user name and only one password. To remove it, use **Remove password** in Settings.

## Known limits

- **Pages that need JavaScript don't render.** The template fetches pages as plain HTML. For JavaScript pages, changedetection.io needs a browser service, such as [sockpuppetbrowser](https://github.com/dgtlmoon/sockpuppetbrowser), which this template doesn't include.
- **Wrong passwords cost a short wait.** After 3 in a row from one address, that address must wait 10 seconds before each new try. `USE_X_SETTINGS_PROXY_COUNT = "2"` in `fly.toml` makes the app count each visitor's own address.
- **512 MB is the size.** At 256 MB, 15 watches (Wikipedia articles, Hacker News, Lobsters) checked at once left 50 MB free, which leaves little room for more. At 512 MB, 10 clients on the sign-in page for 30 seconds had no failures, with 322 MB free.
- Not tested: alerts, an upgrade, and hundreds of watches.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 37 s |

Before a password, the home page opened for anyone. After it, the app sent visitors to the sign-in page, and a wrong password was refused. Watches were added and checked. The password and the watches survived a restart and a redeploy.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`android-chrome-256x256.png`](https://github.com/dgtlmoon/changedetection.io/blob/9c3ed979f69d02b4e4d89135a995f0135175a28a/changedetectionio/static/favicons/android-chrome-256x256.png) from the changedetection.io repo.
