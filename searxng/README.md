# SearXNG

[SearXNG](https://docs.searxng.org) is a search engine you run yourself: it sends your query to other search engines, merges their results, and keeps no record of who searched for what. This template runs the official image, version 2026.12.23.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on, with **no public address**. You open it through `fly proxy` from your computer.
- **One secret,** `SEARXNG_SECRET`, generated at launch. SearXNG signs its image proxy links with it.
- **No volume.** SearXNG keeps nothing between restarts, and each visitor's preferences stay in a cookie.

## Monthly cost

About $3.69 in Ashburn (`iad`) for the Machine.

## First sign-in

1. Run `fly proxy 8080 -a <app>` and leave it running. If port 8080 is busy on your computer, use another, such as `fly proxy 18080:8080 -a <app>`, and open that port.
2. Open `http://localhost:8080` and search.

SearXNG has no accounts. Anyone in your Fly.io organization can open it the same way.

## Known limits

- **No public address, on purpose.** SearXNG has no login, and its bot limiter needs Valkey, which this template doesn't set up. On a public address, anyone could search through it, and bots would get its address blocked by the search engines.
- **Search engines block heavy use.** SearXNG asks Google and DuckDuckGo from the Machine's address. After about 300 searches in 30 seconds, both refused it ("unusual traffic", HTTP 403) and searches showed no results for at least 15 minutes. A new launch got results again. Searching by hand is fine.
- **Wikipedia, Wikidata and OpenStreetMap are off until you give a contact address.** Wikimedia and OpenStreetMap ask every client for one. Run `fly secrets set SEARXNG_CONTACT_URL=mailto:you@example.com -a <app>`. The address shows on the instance's About page. The test turned them on this way, and Wikipedia answered while Google and DuckDuckGo still refused.
- **512 MB is the size.** 10 clients at once on the home page for a minute had no errors and left 306 MB free. At 256 MB the same load left 60 MB free.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. There is no data to back up: keep `fly.toml` and `settings.yml`, if you made one.
- **Search from the address bar:** in your browser's settings, add a search engine with the URL `http://localhost:8080/search?q=%s`. It works while `fly proxy` runs.
- **Change settings:** make a `settings.yml` next to `fly.toml` that starts with the lines `use_default_settings: true` and `server: {image_proxy: true}`, and add your own below. In `fly.toml`, add a `[[files]]` section with `guest_path = "/etc/searxng/settings.yml"` and `local_path = "settings.yml"`, then run `fly deploy`.
- **Open WebUI and other apps:** add the line `search: {formats: [html, json]}` to `settings.yml` and deploy. Without it, SearXNG answers 403. In Open WebUI's web search settings, choose `searxng` and enter `http://<app>.internal:8080/search`. Open WebUI must run in the same Fly.io organization.
- **On a phone:** run `fly wireguard create <org> <region> <name> <file>` and import the file into the WireGuard app. While it is connected, open `http://<app>.internal:8080`.
- **Suggestions as you type** come from DuckDuckGo. Turn them off in Preferences, or for everyone by setting `autocomplete` to `""` under `search` in `settings.yml`.

## Troubleshooting

- **`fly proxy` says the port is in use.** Another program has port 8080. Use `fly proxy 18080:8080 -a <app>` and open `http://localhost:18080`.
- **Searches show no results.** Run `fly logs -a <app>` and look for `suspended_time` or `unusual traffic`: an engine refused the Machine's address. Wait, or add the contact address above so Wikipedia answers too.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

Searches through `fly proxy` returned 20 results each, and still did after a restart, a redeploy and an upgrade from 2026.12.16. The app's `.fly.dev` name had no address.

The logo is [`client/simple/src/brand/searxng.svg`](https://github.com/searxng/searxng/blob/2396f9f9c5cc870e03c83d8c7f9c668c08f6458b/client/simple/src/brand/searxng.svg) from the SearXNG repo.
