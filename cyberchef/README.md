# CyberChef

[CyberChef](https://gchq.github.io/CyberChef/) is a web app for encoding, decoding, encryption, compression and data analysis: chain operations into a recipe and run it on your input. It runs in your browser, so your data never reaches the server. This template runs the official image, version 11.7.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server only hands out the web app. Recipes and input stay in each visitor's browser.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs nothing, so light use costs a few cents. Outbound data is extra.

## First sign-in

CyberChef has no accounts. Open `https://<app>.fly.dev` and start a recipe. Anyone with the URL can use it too, but each visitor sees only their own data.

## Known limits

- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors. The next page took about 4 seconds while it started.
- **256 MB holds it.** Ten clients at once for 60 seconds made 1,129 requests with no errors, and 155 MB stayed free.
- **Three operations call outside services** from the browser: "Show on map", "DNS over HTTPS" and "HTTP request".
- Not tested: an upgrade.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 19 s |

The page loaded, and the health check passed after a restart, a redeploy and a stop and start.

The logo is [`src/web/static/images/logo/cyberchef.svg`](https://github.com/gchq/CyberChef/blob/2380912b8dc8bff57db7bee5826f03ce1ea9cbba/src/web/static/images/logo/cyberchef.svg) from the CyberChef repo.
