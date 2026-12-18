# Wakapi

[Wakapi](https://wakapi.dev) tracks the time you spend coding. Your editor sends its activity through the WakaTime plugin, and Wakapi shows it by project, language and day. This template runs the official image, version 2.19.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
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
- **One Machine only.** The data is in SQLite on one volume.
- **Wrong passwords count for every visitor together.** Wakapi sees Fly.io's proxy as the visitor, so after 10 failed sign-ins in a minute, from anyone, sign-in answers 429 for everyone until the minute ends. Wakapi's only setting for this, `WAKAPI_TRUST_REVERSE_PROXY_IPS`, takes the proxy's address ranges, not a count of proxies.
- **The image has no shell,** so `fly ssh console` can't run commands in it.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: an upgrade, email, sign-in with OIDC, and imports from WakaTime.

## Troubleshooting

- **The editor's plugin says 401.** The `api_url` must end in `/api`, and the `api_key` is the one in Wakapi's settings, not a WakaTime key.
- **Everyone is signed out after a restart.** `WAKAPI_COOKIE_KEY` is missing. Without it, Wakapi makes a new key at each start.
- **Sign-in says "Too Many Requests".** Someone tried wrong passwords. Wait a minute.
- **The log shows `failed to mark migration as run` on the first start.** It is harmless on a new database.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 25 s |

The admin signed up and signed in, a heartbeat sent with the API key was kept after a restart and a redeploy, and with sign-up turned off a stranger's sign-up got a 403.

The logo is [`static/assets/images/icon.svg`](https://github.com/muety/wakapi/blob/d7437571287ef0e54f4bd77ef876cf14192f8146/static/assets/images/icon.svg) from the Wakapi repo.
