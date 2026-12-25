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
- **Keep the domain in the first-run form.** It is GoatCounter's own address, not your website's.
- **Unique visits use memory, not cookies.** GoatCounter keeps each visitor's address and browser in memory until 8 hours after their last visit. At a restart it saves them in its database, and deletes them once it is up again.
- Not tested: email (password reset and reports), and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Add people:** under **Settings > Users**.
- **Email:** to send password resets and reports, set `GOATCOUNTER_EMAIL_FROM` under `[env]`, then run `fly secrets set GOATCOUNTER_SMTP=smtp://<user>:<password>@<host>:587` and `fly deploy`.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. GoatCounter updates its database when a new version starts, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** in `fly ssh console`, run `goatcounter db query -db sqlite+/home/goatcounter/goatcounter-data/db.sqlite3 -format=exec "vacuum into '/tmp/stats.sqlite3'"`, then run `fly ssh sftp get /tmp/stats.sqlite3` on your computer. Delete the old copy before you make the next one. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Forgotten password without a mail server:** ask for a reset on the sign-in page. GoatCounter prints the email in its log, and `fly logs` shows the link.
- **More sites:** add a site under **Settings > Sites**. Each site needs its own domain: run `fly certs add <domain>` and point its DNS at the app. If two websites share one GoatCounter site, their pages mix, because it stores the path and not the domain.
- **Own domain:** run `fly certs add <domain>`, point its DNS at the app, and set the domain under **Settings > Domain settings**. Then update the script on your pages, so they send visits to the new address.

## Troubleshooting

- **Somebody else made the account first.** Destroy the app and deploy again, then create the account at once.
- **The site shows no visits.** Check that the script's address is your app's.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 26 s |

The first-run form made the account, and a stranger then got the sign-in page. A wrong password was refused. Three visits showed on the dashboard, and stayed after a restart and a redeploy. Under a minute of 10 parallel count requests, the check stayed passing and at least 120 MB of memory stayed free.

The logo is [`public/logo.png`](https://github.com/arp242/goatcounter/blob/7e91d8a9bdbb0dd48496e498c5680f8f3477a1b4/public/logo.png) from the GoatCounter repo.
