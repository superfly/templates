# PairDrop

[PairDrop](https://pairdrop.net) sends files and text between devices from the browser, like AirDrop: open it on two devices and pick the one to send to. Files go straight from device to device; the server only introduces them. This template runs the official image, version 1.11.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server keeps no files.
- **One setting:** `WS_FALLBACK = "true"` relays a transfer through the server when a browser has no WebRTC.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. While it is stopped, you pay only for the Machine's own disk, about $0.02 a month ([Fly.io prices](https://docs.fly.io/about/pricing)). Outbound data is extra. Direct transfers don't use it, and a transfer that a browser without WebRTC sends through the server does.

## First sign-in

PairDrop has no accounts. Open `https://<app>.fly.dev` on two devices:

1. **On the same network,** they see each other at once. Select the other device and pick files.
2. **On different networks,** select **Pair device** on one, and enter its code on the other.

Anyone with the URL can use it too. Devices only see others on the same network, or ones they paired.

## Known limits

- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the first page took about 5 seconds while it started.
- **No TURN server.** Direct transfers use a public STUN server. When a network blocks them, the devices can't connect. The fallback (`WS_FALLBACK`) doesn't help there, because it is only for browsers without WebRTC.
- **256 MB holds it.** Ten clients at once for 60 seconds made 1,006 requests with no errors, with 20 more pairs of devices connecting, and 117 MB stayed free.
- Not tested: an upgrade, and a file transfer between two real browsers.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Nothing to back up.** The server keeps no files, and the browsers save the pairings. An open PairDrop tab keeps the Machine running and billed.
- **Devices on one network don't see each other:** they may use IPv6, where each device has an address of its own. Add `IPV6_LOCALIZE = "4"` to `[env]` in `fly.toml` and deploy, or pair them.
- **Auto-accept:** under **Edit paired devices**, turn it on only for devices you own.
- **The fallback:** the server can read what goes through it. To turn it off, set `WS_FALLBACK` to `"false"` in `fly.toml` and deploy. Browsers without WebRTC then can't use the app.
- **Networks that block direct connections** need a TURN server, which passes the encrypted data on. Run or rent one, add its details as a JSON file with `[[files]]` in `fly.toml`, and set `RTC_CONFIG` to the file's path. Everyone who opens the app can read those details.
- **What goes to another company:** by default, each browser asks a Google STUN server for its own public address. It gets no files.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 21 s |

Two devices on the same address found each other through the server, before and after a restart and a redeploy.

The logo is [`public/images/logo_blue_512x512.png`](https://github.com/schlagmichdoch/PairDrop/blob/372814cf19d13dcc77300b23f4ff9f638458bb42/public/images/logo_blue_512x512.png) from the PairDrop repo.
