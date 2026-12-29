# Homebox

[Homebox](https://homebox.software) is a home inventory: what you own, where it is, what it cost, its warranty and its receipts and photos. This template runs the official image, version 0.27.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and attachments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `HBOX_AUTH_API_KEY_PEPPER`, which Homebox needs to start. Changing it later makes every API key you issued stop working.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. Until you do, anyone who opens the URL can make one. Homebox has no setting that creates the first account.
2. Turn off sign-up: `fly secrets set HBOX_OPTIONS_ALLOW_REGISTRATION=false -a <app>`. Until you do, anyone can make an account and fill your volume. People you invite from Homebox can still join.

## Known limits

- **512 MB, not 256 MB.** Each sign-in and sign-up hashes the password with 64 MB of memory. At 256 MB, a few failed sign-ins in a row used all the memory and the Machine stopped answering until a restart. At 512 MB, under 10 searches at a time for a minute, 380 MB stayed free with no failures.
- **Visitors share one address.** Homebox sees Fly.io's proxy in place of each visitor, so all visitors share its sign-in limit: after 5 failed sign-ins in a minute from anyone, sign-in fails for everyone for 10 seconds to 5 minutes. Homebox's `trust_proxy` setting would read `X-Real-IP` or the first address in `X-Forwarded-For`, which a visitor can write, so it stays off.
- **No email.** Password resets and notices by email need SMTP settings (`HBOX_MAILER_*`).
- **Keep the swap and `GOMEMLIMIT`.** `GOMEMLIMIT` makes Homebox free the memory of each sign-in sooner. Without both, ten sign-ins at the same moment ran the Machine out of memory. With both, six at once worked every time. Ten at once need 640 MB, more than the Machine's 512 MB of memory, so they use the swap and are slow. Homebox drops an answer that takes more than 10 seconds, so some or most of them can fail. The Machine stayed up in all six rounds of ten. For more people at once, set `memory` to `1gb` and `GOMEMLIMIT` to `800MiB`.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: email, sign-in through an identity provider, label printing, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open **Collection**, then **Tools**, and choose **Start Backup**. The ZIP holds the items, photos and documents, and restores into an empty collection. Download it, because Homebox deletes it after a week. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Invite someone:** open **Collection**, then **Invites**, and create a link. It works with sign-up closed.
- **Reminders:** add a notifier under **Collection**, then **Notifiers**. Homebox sends maintenance reminders between 8 and 9 in the morning UTC, and a `TZ` setting doesn't move the hour.
- **Forgotten password:** `fly ssh console -C "/app/api reset-password --email=<your email>"` prints a path. Add it to the end of your app's address and open it within an hour.
- **Files over 10 MB:** set `HBOX_WEB_MAX_UPLOAD_SIZE = "50"` under `[env]` in `fly.toml` and run `fly deploy`. The number is in megabytes.
- **Move from the original Homebox (hay-kot):** on the old server, replace the image with `ghcr.io/sysadminsmedia/homebox` and set `HBOX_AUTH_API_KEY_PEPPER` to a long random value. It upgrades the data when it starts. Make a backup there, and restore it here into a collection with no items.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Do it before you print labels, because each QR code holds the address you printed it from.

## Troubleshooting

- **Strangers have accounts.** Sign-up is open until you set `HBOX_OPTIONS_ALLOW_REGISTRATION=false`. Each stranger gets their own empty inventory and can't see yours.
- **Sign-in fails with "too many authentication attempts".** Someone entered wrong passwords in the last few minutes. Wait up to 5 minutes, or restart the Machine to clear the count: `fly apps restart <app>`.
- **The app stops answering.** The Machine is out of memory. Restart it, and keep it at 512 MB or more.
- **The items are gone after a deploy.** The volume isn't mounted at `/data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 25 s |

The first account signed up, and an item with an attachment survived a restart and a redeploy. A stranger's sign-up worked before `HBOX_OPTIONS_ALLOW_REGISTRATION=false` and got a 403 after it.

The swap and `GOMEMLIMIT` were added on Dec 29. With them, six sign-ins at the same moment worked every time. In six rounds of ten at once, 1, 5, 9, 10 and 10 worked in five of them, and in the other none got an answer in 25 seconds. With 1 GB and `800MiB`, three rounds of ten all worked.

The logo is [`frontend/public/favicon.svg`](https://github.com/sysadminsmedia/homebox/blob/1c4bda3d116527049f8a478139c9379dc757d11e/frontend/public/favicon.svg) from the Homebox repo.
