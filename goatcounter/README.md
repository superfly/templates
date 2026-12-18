# GoatCounter

[GoatCounter](https://www.goatcounter.com) counts the visits to your websites without cookies and without tracking people across sites. This template runs v2.7.0 on one Machine, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on, from the official image.
- **One 1 GB volume** at `/home/goatcounter/goatcounter-data`, which holds the database.

It asks for nothing. You make the account on the first visit.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume.

## First sign-in

1. Open the app's URL **at once** and create your site and account. Until you do, anyone who opens the URL can make the account. After that, the form is gone.
2. Add the counting script to each page of your site, with your app's address:

   ```html
   <script data-goatcounter="https://<app>.fly.dev/count" async src="//<app>.fly.dev/count.js"></script>
   ```

3. Open the dashboard to see the visits.

## Known limits

- **One Machine only.** The data is in SQLite on one volume.
- **Each visitor can count 4 hits a second.** GoatCounter answers more with 429. It reads the visitor's real address from Fly.io's proxy, so the limit is per visitor, not for the whole site.
- **The health check is on `/status`.** The other pages redirect to the sign-in or the first-run form, which Fly.io counts as a failure.
- **`GOATCOUNTER_LISTEN` is set to `0.0.0.0:8080`.** By default the image listens on IPv6 only, and Fly.io's proxy and checks connect over IPv4.
- Not tested: email (password reset and reports), and an upgrade.

## Troubleshooting

- **Somebody else made the account first.** Destroy the app and deploy again, then create the account at once.
- **The site shows no visits.** Check that the script's address is your app's.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 26 s |

The first-run form made the account, and a stranger then got the sign-in page. A wrong password was refused. Three visits showed on the dashboard, and stayed after a restart and a redeploy. Under a minute of 10 parallel count requests, the check stayed passing and at least 120 MB of memory stayed free.

The logo is [`public/logo.png`](https://github.com/arp242/goatcounter/blob/7e91d8a9bdbb0dd48496e498c5680f8f3477a1b4/public/logo.png) from the GoatCounter repo.
