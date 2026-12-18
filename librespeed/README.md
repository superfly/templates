# LibreSpeed

[LibreSpeed](https://librespeed.org) is a speed test you run yourself: it measures download, upload, ping and jitter between your browser and your server, with no Flash, Java or WebSockets. This template runs the official image, version 6.3.3, in standalone mode.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** Results aren't kept: telemetry is off.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs nothing. Outbound data is extra, and a speed test is mostly outbound data: each test downloads 100 MB or more, so 100 tests cost about $0.20 in North America.

## First sign-in

LibreSpeed has no accounts. Open `https://<app>.fly.dev` and select **Start**. Anyone with the URL can run a test too.

## Known limits

- **It measures the path to Fly.io's nearest edge,** then to the Machine's region. A visitor far from the region sees the longer path.
- **The first test after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the first page took about 5 seconds while it started.
- **256 MB holds it.** Ten clients at once each downloading 4 MB chunks for 30 seconds moved about 42 MB a second with no errors, and 129 MB stayed free.
- **Results aren't saved.** Telemetry needs a database, which this template doesn't set up.
- Not tested: an upgrade.

## Troubleshooting

- **Every page answers 503 after the deploy.** The health check fails, so Fly's proxy sends no traffic. In standalone mode the backend is under `/backend/`: the check path is `/backend/empty.php`, not `/empty.php`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 31 s |

The download, upload and IP endpoints answered, the server saw the visitor's public address, and the health check passed after a restart, a redeploy and a stop and start.

The logo is [`frontend/images/favicon.svg`](https://github.com/librespeed/speedtest/blob/3ecb3210ef9b07854f573f5647a615750898e8cd/frontend/images/favicon.svg) from the LibreSpeed repo.
