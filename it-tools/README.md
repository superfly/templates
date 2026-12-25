# IT-Tools

[IT-Tools](https://it-tools.tech) is one page with more than 80 small tools for developers: encoders, converters, generators, formatters, parsers and calculators. This template runs the official image, version 2024.10.22, the newest one its maker has released.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server only hands out the web app. The tools run in each visitor's browser.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs only $0.15 per GB of its disk, so light use costs a few cents. Outbound data is extra.

## First sign-in

IT-Tools has no accounts. Open `https://<app>.fly.dev` and pick a tool. Anyone with the URL can use it too, but nobody sees what another visitor types.

## Known limits

- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the next page took about 3 seconds.
- **256 MB holds it.** Ten clients at once for 60 seconds, each loading the app's 0.9 MB main script, made 776 requests with no errors, and 159 MB stayed free.
- **Favorites stay in the browser** that marked them, and don't follow you to another computer.
- **The ASCII Art Text Generator shows only an error.** It loads its font from an address on unpkg.com that gives a 404. The makers' own site, it-tools.tech, fails the same way.
- **Releases are rare.** The newest version is from October 2024. The `nightly` tag is newer, but it is a development build.
- Not tested: an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. There is nothing on the server to back up.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. A browser keeps favorites for each address, so mark them again at the new one.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

The Base64 converter and the UUID generator gave correct results in a browser, which contacted no host but the app. The page answered after a restart, a redeploy and a stop and start.

The logo is [`public/android-chrome-512x512.png`](https://github.com/CorentinTh/it-tools/blob/d505845f918e946ec300af7b36efc107e2f66e9e/public/android-chrome-512x512.png) from the IT-Tools repo.
