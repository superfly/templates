# PrivateBin

[PrivateBin](https://privatebin.info) is a pastebin where the server can't read the pastes: each one is encrypted in the browser, and the key is only in the link. Pastes can expire, burn after reading, and carry a password. This template runs the official image, version 2.1.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 1 GB at `/srv/data`, for the encrypted pastes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** PrivateBin makes its own salt on the volume at its first start.
- **One file:** `conf.php`, at `/srv/cfg/conf.php`. It sets where PrivateBin reads the visitor's address; every other setting keeps PrivateBin's default.

Destroying the app deletes the volume and every paste.

## Monthly cost

At most $2.34 in Ashburn (`iad`): $2.19 for the Machine if it never stops, and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.18 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)), and light use adds a few cents. Outbound data is extra.

## First sign-in

PrivateBin has no accounts. Open `https://<app>.fly.dev`, write a paste, pick when it expires, and send its link. Anyone with the URL can make pastes. Only people with a paste's full link, which holds its key, can read it.

## Known limits

- **Default settings:** no file uploads, discussions on, and pastes expire after a week unless the writer picks another time. To change them, add settings to `conf.php` in your copy of this folder and run `fly deploy`. The [sample configuration](https://github.com/PrivateBin/PrivateBin/blob/802b834509628a94a376112ea6561914741d649e/cfg/conf.sample.php) lists them.
- **One paste every 10 seconds from each address.** `conf.php` tells PrivateBin to read the visitor's address from the `Fly-Client-IP` header, so the limit applies to each visitor and not to Fly's proxy.
- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors. The next page took about 3 seconds while it started.
- **One Machine only.** The pastes are on one volume.
- **256 MB holds it.** Ten clients at once for 60 seconds made 1,373 requests with no errors, and 142 MB stayed free.
- Not tested: an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open the app so the Machine runs, then run `fly ssh sftp get -R /srv/data`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Change settings after a dashboard launch:** `conf.php` is the `raw_value` under `[[files]]` in the saved `fly.toml`. Edit it there, or move its text into `conf.php` and replace `raw_value` with `local_path = 'conf.php'`. Then deploy.
- **File uploads:** add `fileupload = true` under `[main]`. `sizelimit` there caps the encrypted paste and files: 10 MB by default, 15 MB at most.
- **Only your network can create pastes:** add `creators = "<your IPv4 address>,<your IPv6 prefix>::/64"` under `[traffic]` and deploy. Others can still read a paste by its link, but not comment.
- **Expired pastes:** nobody can open them. PrivateBin deletes one when someone opens its link, and up to 10 at a time as people create new ones. To delete all of them now, open the app, then run `fly ssh console -C "/srv/bin/administration --purge"`. A deleted paste can stay in a snapshot, encrypted, for up to 5 days.
- **What the server sees:** each paste's size, format and expiry time. Its access log holds visitors' addresses and paste IDs.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 20 s |
| Dec 17, 2026 | v0.5.37 | `iad` | 25 s |

A paste was stored and read back, and it survived a restart, a redeploy and a stop and start. With `conf.php` (the first row), pastes from two addresses within 10 seconds were both stored, and a second paste from one address was refused.

The logo is [`img/icon.svg`](https://github.com/PrivateBin/PrivateBin/blob/802b834509628a94a376112ea6561914741d649e/img/icon.svg) from the PrivateBin repo. It is by [rugk](https://github.com/rugk), under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.
