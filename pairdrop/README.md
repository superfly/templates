# PairDrop

[PairDrop](https://pairdrop.net) sends files and text between devices from the browser, like AirDrop: open it on two devices and pick the one to send to. Files go straight from device to device; the server only introduces them. This template runs the official image, version 1.11.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server keeps no files.
- **One setting:** `WS_FALLBACK = "true"` relays a transfer through the server when two devices can't connect directly.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs nothing. Outbound data is extra: a transfer that falls back to the server counts twice, once in and once out.

## First sign-in

PairDrop has no accounts. Open `https://<app>.fly.dev` on two devices:

1. **On the same network,** they see each other at once. Select the other device and pick files.
2. **On different networks,** select **Pair device** on one, and enter its code on the other.

Anyone with the URL can use it too. Devices only see others on the same network, or ones they paired.

## Known limits

- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the first page took about 5 seconds while it started.
- **No TURN server.** Direct transfers use a public STUN server. When a network blocks them, the transfer goes through the server instead (`WS_FALLBACK`), which is slower and uses its outbound data.
- **256 MB holds it.** Ten clients at once for 60 seconds made 1,006 requests with no errors, with 20 more pairs of devices connecting, and 117 MB stayed free.
- Not tested: an upgrade, and a file transfer between two real browsers.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 21 s |

Two devices on the same address found each other through the server, before and after a restart and a redeploy.

The logo is [`public/images/logo_blue_512x512.png`](https://github.com/schlagmichdoch/PairDrop/blob/372814cf19d13dcc77300b23f4ff9f638458bb42/public/images/logo_blue_512x512.png) from the PairDrop repo.
