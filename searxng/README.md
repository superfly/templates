# SearXNG

[SearXNG](https://docs.searxng.org) is a search engine you run yourself: it sends your query to other search engines, merges their results, and keeps no record of who searched for what. This template runs the official image, version 2026.12.16.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next search.
- **One secret,** `SEARXNG_SECRET`, generated at launch. SearXNG signs its image proxy links with it.
- **No volume.** SearXNG keeps nothing between restarts, and each visitor's preferences stay in a cookie.

## Monthly cost

At most $3.69 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs nothing.

## First sign-in

SearXNG has no accounts. Open `https://<app>.fly.dev` and search. Anyone with the URL can search too.

## Known limits

- **Search engines block heavy use.** SearXNG asks Google and DuckDuckGo from the Machine's address. After about 300 searches in 30 seconds, both refused it ("unusual traffic", HTTP 403) and searches showed no results for at least 15 minutes. A new launch got results again. A few people searching by hand is fine; a public instance that bots find is not.
- **The bot limiter is off.** It needs Valkey, which this template doesn't set up.
- **Wikipedia, Wikidata and OpenStreetMap are off until you give a contact address.** Wikimedia and OpenStreetMap ask every client for one. Run `fly secrets set SEARXNG_CONTACT_URL=mailto:you@example.com -a <app>`. The address shows on the instance's About page. The test turned them on this way, and Wikipedia answered while Google and DuckDuckGo still refused.
- **The first search after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the first page took about 5.5 seconds while it started.
- **512 MB is the size.** At 256 MB, 10 clients at once left 60 MB free. At 512 MB, 300 MB stayed free.
- Not tested: an upgrade.

## Troubleshooting

- **Searches show no results.** Run `fly logs -a <app>` and look for `suspended_time` or `unusual traffic`: an engine refused the Machine's address. Wait, or add the contact address above so Wikipedia answers too.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 20 s |

Three searches returned 20 results each, the OpenSearch links used the app's URL, and the health check passed after a restart, a redeploy and a stop and start.

The logo is [`client/simple/src/brand/searxng.svg`](https://github.com/searxng/searxng/blob/2396f9f9c5cc870e03c83d8c7f9c668c08f6458b/client/simple/src/brand/searxng.svg) from the SearXNG repo.
