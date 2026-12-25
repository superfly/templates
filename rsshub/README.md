# RSSHub

[RSSHub](https://docs.rsshub.app) makes RSS feeds for sites and accounts that have none: GitHub repos, Hacker News, Bilibili, V2EX and thousands more. Point your feed reader at it. This template runs the official image of December 24, 2026 (RSSHub tags each day's build with its date).

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. No volume: RSSHub keeps its cache in memory.
- **One generated secret:** `ACCESS_KEY`. RSSHub refuses each feed that doesn't carry it, so strangers can't use your Machine to fetch pages.

## Monthly cost

About $3.69 in Ashburn (`iad`), for the Machine. Outbound data is extra.

## First sign-in

RSSHub has no accounts.

1. Save the access key from the deploy. To read it later: `fly ssh console -a <app> -C "printenv ACCESS_KEY"`.
2. Pick a route in the [RSSHub docs](https://docs.rsshub.app/routes/), such as `/hackernews/best`, and add it to your feed reader with the key: `https://<app>.fly.dev/hackernews/best?key=<your key>`.

## Known limits

- **Some routes need more setup.** Routes for sites that need a sign-in or an API key, such as GitHub trending, answer 503 until you set their settings as secrets (`fly secrets set GITHUB_ACCESS_TOKEN=…`). The [configuration page](https://docs.rsshub.app/deploy/config) lists them.
- **Some sites refuse requests from servers,** and their routes fail. Product Hunt answered 403 in the test.
- **No browser.** This image has no Chromium, so routes that need one fail. RSSHub's `chromium-bundled` tags include it; they weren't tested.
- **The cache is lost at each restart,** so the first read of each feed after a deploy is slower.
- **512 MB is the size.** RSSHub used about 250 MB under the test's load, so 256 MB is too small.
- **The home page and `/robots.txt` stay open** without the key. The health check uses the home page, because `/healthz` needs the key too.
- Not tested: routes that need Chromium or an API key, and Redis as the cache.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update when a route breaks,** because sites change. Image tags are dates: change the date and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** there is no data. Keep `fly.toml`, the access key and any tokens you added.
- **Change the access key:** `fly secrets set ACCESS_KEY=<new key>`. The old key and every code made from it stop working, so update the addresses in your reader.
- **Share one feed:** never share an address with `key=` in it, because the key opens every route. Replace `key=<key>` with `code=<code>`, the MD5 of the path plus the key: `printf '%s' '/hackernews/best<key>' | md5sum` (`md5 -q` on a Mac). It opens that path only.
- **Add options to a feed's address,** joined with `&`: `filter_title=AI` keeps matching items, `limit=10` cuts the list, and `format=json` returns JSON.
- **Hide the route list:** the home page is open to anyone and lists the kinds of routes you use, without account names or your key. Set `DEBUG_INFO = "false"` under `[env]` in `fly.toml` and run `fly deploy`.
- **Cookies from Instagram or X:** both forbid scraping and can restrict the account that the cookie belongs to. Don't use an account that you can't lose.
- **Sites that refuse servers:** RSSHub can send requests through a proxy that you set in `PROXY_URI`.
- **Routes that need a browser:** change the tag and digest to a `chromium-bundled-<date>` image, and raise `memory` under `[[vm]]` in `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. RSSHub needs no change.

## Troubleshooting

- **A feed answers 403.** The `?key=` is missing or wrong.
- **A feed answers 503 with "relevant config" in the log.** The route needs a setting. Read `fly logs -a <app>` for its name.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 37 s |

Feeds from Hacker News, GitHub, Bilibili, V2EX, npm and Docker Hub worked with the key and got 403 without it, after a restart and a redeploy. Ten readers at once for a minute on one feed got 1,314 answers, none failed, with 210 MB free.

The logo is [`public/logo.svg`](https://github.com/DIYgod/RSSHub/blob/376cb8383c93854a0d5faf4215800136f58f2fb2/public/logo.svg) from the RSSHub repo.
