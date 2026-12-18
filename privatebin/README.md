# PrivateBin

[PrivateBin](https://privatebin.info) is a pastebin where the server can't read the pastes: each one is encrypted in the browser, and the key is only in the link. Pastes can expire, burn after reading, and carry a password. This template runs the official image, version 2.1.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 1 GB at `/srv/data`, for the encrypted pastes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** PrivateBin makes its own salt on the volume at its first start.
- **One file:** `conf.php`, at `/srv/cfg/conf.php`. It sets where PrivateBin reads the visitor's address; every other setting keeps PrivateBin's default.

Destroying the app deletes the volume and every paste.

## Monthly cost

At most $2.34 in Ashburn (`iad`): $2.19 for the Machine if it never stops, and $0.15 for the volume. A stopped Machine costs nothing, so light use costs about $0.15. Outbound data is extra.

## First sign-in

PrivateBin has no accounts. Open `https://<app>.fly.dev`, write a paste, pick when it expires, and send its link. Anyone with the URL can make pastes. Only people with a paste's full link, which holds its key, can read it.

## Known limits

- **Default settings:** no file uploads, discussions on, and pastes expire after a week unless the writer picks another time. To change them, add settings to `conf.php` in your copy of this folder and run `fly deploy`. The [sample configuration](https://github.com/PrivateBin/PrivateBin/blob/802b834509628a94a376112ea6561914741d649e/cfg/conf.sample.php) lists them.
- **One paste every 10 seconds from each address.** `conf.php` tells PrivateBin to read the visitor's address from the `Fly-Client-IP` header, so the limit applies to each visitor and not to Fly's proxy.
- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors. The next page took about 3 seconds while it started.
- **One Machine only.** The pastes are on one volume.
- **256 MB holds it.** Ten clients at once for 60 seconds made 1,373 requests with no errors, and 142 MB stayed free.
- Not tested: an upgrade.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 20 s |
| Dec 17, 2026 | v0.5.37 | `iad` | 25 s |

A paste was stored and read back, and it survived a restart, a redeploy and a stop and start. With `conf.php` (the first row), pastes from two addresses within 10 seconds were both stored, and a second paste from one address was refused.

The logo is [`img/icon.svg`](https://github.com/PrivateBin/PrivateBin/blob/802b834509628a94a376112ea6561914741d649e/img/icon.svg) from the PrivateBin repo.
