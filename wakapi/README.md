# Wakapi

[Wakapi](https://wakapi.dev) tracks the time you spend coding. Your editor sends its activity through the WakaTime plugin, and Wakapi shows it by project, language and day. This template runs the official image, version 2.19.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `WAKAPI_PASSWORD_SALT`, which Wakapi mixes into each password, and `WAKAPI_COOKIE_KEY`, which keeps people signed in after a restart.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/signup` right after the deploy and create your account. The first account is the admin. Until you make it, anyone who opens the URL can.
2. Turn off sign-up: `fly secrets set WAKAPI_ALLOW_SIGNUP=false -a <app>`. The Machine restarts. To let someone in later, make an invite code in Wakapi's settings.
3. Copy your API key from **Settings**, then put these lines in `~/.wakatime.cfg` and install the WakaTime plugin in your editor:

   ```ini
   [settings]
   api_url = https://<app>.fly.dev/api
   api_key = <your API key>
   ```

## Known limits

- **512 MB is the size.** Ten clients that each asked for a summary without a pause got 1,362 answers in a minute, with none failed and at least 370 MB free. At 256 MB, the same load left 5 MB free and the Machine stopped answering for more than 5 minutes.
- **Keep the swap and `GOMEMLIMIT`.** Each sign-in uses 64 MB for a moment, and `GOMEMLIMIT` makes Wakapi free it sooner. Without both, ten sign-ins at the same moment ran the Machine out of memory, and most of them failed. With both, six at once took less than a second. Ten at once need 640 MB, more than the Machine's 512 MB of memory, so they use the swap and can take up to 30 seconds. For more people at once, set `memory` to `1gb` and `GOMEMLIMIT` to `800MiB`.
- **One Machine only.** The data is in SQLite on one volume.
- **Sign-in limits are per visitor address.** After 10 tries in a minute, that address gets a 429 until the minute ends. `WAKAPI_TRUST_REVERSE_PROXY_IPS` in `fly.toml` lists Fly.io's addresses, so that Wakapi finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **The image has no shell,** so `fly ssh console` can't run commands in it.
- Not tested: an upgrade, email, sign-in with OIDC, and imports from WakaTime.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** Fly.io's daily snapshots cover the whole database. They are kept 5 days, and `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. For one account's activity as a CSV file, get [`download_heartbeats.py`](https://github.com/muety/wakapi/blob/master/scripts/download_heartbeats.py), run `pip install requests tqdm`, then `python3 download_heartbeats.py --url https://<app>.fly.dev/api --api_key <key>`. Loading it back needs `upload_heartbeats.py` and a higher `WAKAPI_HEARTBEAT_MAX_AGE`.
- **Invite people:** make an invite link in Wakapi's settings. It works once, for one day. Anyone with an account can make one, unless you set `WAKAPI_INVITE_CODES=false`.
- **After a long trip offline:** Wakapi refuses activity more than 7 days old. Before you reconnect, set `WAKAPI_HEARTBEAT_MAX_AGE = "720h"` under `[env]` in `fly.toml` and deploy.
- **Hide file names:** set `hide_file_names = true` in `~/.wakatime.cfg`.
- **Email reports and password resets:** set up a mail server with the `WAKAPI_MAIL_*` settings. Without one, a forgotten password can't be reset.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `WAKAPI_PUBLIC_URL` in `fly.toml` to the new address and deploy, so invite links use it. Editors can keep the old `api_url`.

## Troubleshooting

- **The editor's plugin says 401.** The `api_url` must end in `/api`, and the `api_key` is the one in Wakapi's settings, not a WakaTime key.
- **Everyone is signed out after a restart.** `WAKAPI_COOKIE_KEY` is missing. Without it, Wakapi makes a new key at each start.
- **Sign-in says "Too Many Requests".** There were 10 tries from your address in the last minute. Wait a minute. If everyone gets it, the app was made from an older version of this template: add the `WAKAPI_TRUST_REVERSE_PROXY_IPS` line from this template's `fly.toml` and deploy.
- **The log shows `failed to mark migration as run` on the first start.** It is harmless on a new database.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 25 s |

The admin signed up and signed in, a heartbeat sent with the API key was kept after a restart and a redeploy, and with sign-up turned off a stranger's sign-up got a 403.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The swap and `GOMEMLIMIT` were added on Dec 29. With them, six sign-ins at the same moment took less than a second, and three rounds of ten at once all worked, but took 25 to 30 seconds each. With 1 GB and `800MiB`, none failed in three rounds of ten, but Wakapi's own limit refused some. Sign-up, turning sign-up off and a heartbeat with the API key worked again.

The logo is [`static/assets/images/icon.svg`](https://github.com/muety/wakapi/blob/d7437571287ef0e54f4bd77ef876cf14192f8146/static/assets/images/icon.svg) from the Wakapi repo.
