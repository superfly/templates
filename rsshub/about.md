RSSHub makes RSS feeds for sites that don't offer one. You put a path such as `/github/issue/<owner>/<repo>` after your app's address, and it reads the site and answers with a feed for your reader. The community maintains routes for thousands of pages, and the code is free and open source under the AGPL-3.0 license.

## What you can do with RSSHub

- Follow Hacker News, GitHub issues, Bilibili, V2EX, npm or Docker Hub in the feed reader you already use.
- Look for routes for YouTube, Telegram, Bluesky, Instagram and X accounts. Some need a key or cookie from you.
- Keep only what you want: add `filter_title=AI` or `limit=10` to a feed's address.
- Get the same feed as JSON for a script or an automation, with `format=json`.
- Find feeds as you browse with RSSHub Radar, the project's browser extension.

## Hosting RSSHub on Fly.io

RSSHub is one Node.js server on port 1200. It fetches a site when your reader asks for the feed, then keeps the answer in a cache, by default for 5 minutes. It has no accounts or database.

This template runs RSSHub on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. The cache is in memory, so it is empty after a restart. The launch generates an access key, and RSSHub refuses every feed request without it.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Copy the access key from the launch. To read it later, run `fly ssh console -C "printenv ACCESS_KEY"`.
2. Pick a route in the [route list](https://docs.rsshub.app/routes/). Add it to your reader with the key: `https://<app>.fly.dev/hackernews/best?key=<key>`. If the address has other options, join them with `&`.
3. For a route that needs an account, find its setting in the [configuration page](https://docs.rsshub.app/deploy/config) and save it as a secret. GitHub trending, for example, needs `fly secrets set GITHUB_ACCESS_TOKEN=<token>`.
4. The home page is open to anyone, and lists the kinds of routes you use, without account names or your key. To hide the list, set `DEBUG_INFO = "false"` under `[env]` in `fly.toml` and run `fly deploy`.
5. Sites change and routes break, so update when one stops working. Image tags are dates: change the date and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.
6. There is no data to back up. Keep `fly.toml`, the access key and any tokens you added.

## Why run RSSHub on Fly.io

- **Your reader can poll at any hour.** The Machine stays on, and hosted readers can reach its public HTTPS address.
- **You don't share a public instance.** Only people with your key use the server, and you choose the cache time.
- **Site tokens stay out of the config.** Cookies and API keys for routes go in Fly.io's encrypted secrets vault.

## Questions

### Is it safe to share a feed address?

Not with `key=` in it. The key opens every route, your reader stores it, and RSSHub also writes the full address inside the feed. To share one feed, replace `key=<key>` with `code=<code>`, where the code is the MD5 of the path plus the key: `printf '%s' '/hackernews/best<key>' | md5sum` (`md5 -q` on a Mac). It opens that path only.

### How do I change the access key?

Run `fly secrets set ACCESS_KEY=<new key>`. The old key and every code made from it stop working, so update the addresses in your reader.

### Why does a feed return an error?

403 means the key is missing or wrong. For 503, open the feed in a browser to read the reason: a missing setting, or a site that refuses requests from servers. For those sites, RSSHub can send requests through a proxy you set in `PROXY_URI`.

### What about routes that need a browser?

This image has none, so those routes fail. RSSHub also publishes `chromium-bundled-<date>` images that include Chromium. To use one, change the tag and digest, and raise `memory` under `[[vm]]` in `fly.toml`, because a browser needs more.

## Links

- [RSSHub docs](https://docs.rsshub.app)
- [RSSHub source on GitHub](https://github.com/DIYgod/RSSHub)
- [Feed options: filter, limit and format](https://docs.rsshub.app/guide/parameters)
- [RSSHub Radar](https://github.com/DIYgod/RSSHub-Radar)
- [Image tags](https://hub.docker.com/r/diygod/rsshub/tags)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
