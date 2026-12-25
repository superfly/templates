# LibreSpeed

[LibreSpeed](https://librespeed.org) is a speed test you run yourself: it measures download, upload, ping and jitter between your browser and your server, with no Flash, Java or WebSockets. This template runs the official image, version 6.3.3, in standalone mode.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** Results aren't kept: telemetry is off.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. While it is stopped, you pay only for the Machine's own disk, about $0.09 a month ([Fly.io prices](https://docs.fly.io/about/pricing)). Outbound data is extra, and a speed test is mostly outbound data: each test downloads 100 MB or more, so 100 tests cost about $0.20 in North America.

## First sign-in

LibreSpeed has no accounts. Open `https://<app>.fly.dev` and select **Start**. Anyone with the URL can run a test too.

## Known limits

- **It measures the path to Fly.io's nearest edge,** then to the Machine's region. A visitor far from the region sees the longer path.
- **The first test after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the first page took about 5 seconds while it started.
- **256 MB holds it.** Ten clients at once each downloading 4 MB chunks for 30 seconds moved about 42 MB a second with no errors, and 129 MB stayed free.
- **Results aren't saved.** Telemetry needs a database, which this template doesn't set up. The app's Privacy link says that telemetry is on, but it's off until you turn it on.
- Not tested: an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Unless you keep results, there is nothing to back up.
- **Change the look:** add settings such as `TITLE = "Office speed test"` or `USE_NEW_DESIGN = "true"` under `[env]` in `fly.toml`, then run `fly deploy`.
- **Test how stable a connection is:** open `/stability.html`. It runs for up to 5 minutes and exports a CSV.
- **Test another region:** launch one more app there.
- **Keep results,** in this order:
  1. Run `fly secrets set PASSWORD=<password> OBFUSCATION_SALT=0x$(openssl rand -hex 4)`. Use only letters and numbers in the password. Do this first, because the image's default password is `password`.
  2. Under `[env]` in `fly.toml`, set `TELEMETRY = "true"`, `ENABLE_ID_OBFUSCATION = "true"` so nobody can open results by counting up from 1, `REDACT_IP_ADDRESSES = "true"` to leave out visitors' addresses, and `GDPR_EMAIL` to the contact for the privacy notice.
  3. Create a volume with `fly volumes create speedtest_data -r <region>`, in the region that `fly status` shows. Add `[[mounts]]` with `source = "speedtest_data"` and `destination = "/database"`, then run `fly deploy`.
  4. Open `/results/stats.php` and enter the password.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. LibreSpeed needs no change.

## Troubleshooting

- **Every page answers 503 after the deploy.** The health check fails, so Fly's proxy sends no traffic. In standalone mode the backend is under `/backend/`: the check path is `/backend/empty.php`, not `/empty.php`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 31 s |

The download, upload and IP endpoints answered, the server saw the visitor's public address, and the health check passed after a restart, a redeploy and a stop and start.

The logo is [`frontend/images/favicon.svg`](https://github.com/librespeed/speedtest/blob/3ecb3210ef9b07854f573f5647a615750898e8cd/frontend/images/favicon.svg) from the LibreSpeed repo.
