# Libredesk

[Libredesk](https://libredesk.io) is a help desk for customer email and live chat, in one small program. This template runs the official image, v2.10.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan.
- **One Upstash Redis database** on the pay-as-you-go plan, with eviction off.
- **One private Tigris bucket** for attachments.
- **Two generated secrets:** `LIBREDESK_APP__ENCRYPTION_KEY`, which encrypts the stored passwords of inboxes and sign-in providers, and the password of the first admin.

The release command creates the tables and the admin on the first deploy, and runs migrations on later ones. Destroying the app leaves Postgres, Redis and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $6.19 in Ashburn (`iad`): $2.19 for the Machine and $4 for Postgres, plus Redis use. Idle, Libredesk sends Redis no commands, and 100,000 signed-in requests cost about $0.60. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Sign in at `https://<app>.fly.dev` with the email `System` and the generated password, which the deploy shows once. By hand, read it with `fly ssh console -a <app> -C "printenv LIBREDESK_SYSTEM_USER_PASSWORD"`.
2. Set **Root URL** to `https://<app>.fly.dev` at `https://<app>.fly.dev/admin/general`. Until you do, links in emails, the help center and sign-in providers point to `localhost`.

## Known limits

- **Always set the encryption key.** Without it, Libredesk falls back to the public sample key in its built-in config and only prints a warning.
- **`LIBREDESK_APP__SERVER__CLIENT_IP_HEADER = "Fly-Client-IP"` must stay.** Libredesk's default header comes from the visitor, so a visitor could fake the address in the activity log and get past the sign-in rate limit.
- **The admin password needs an uppercase letter, a lowercase letter, a digit and a symbol,** or the install stops. That is why the generated one starts with `Ld1-`.
- **Postgres connections.** The Developer plan allows 20, and Libredesk's default is 30. `fly.toml` sets 15.
- **256 MB held a light load:** 1,000 signed-in requests, 10 at a time, with 100 MB free. Email polling, websockets and live chat weren't part of it.
- Not tested: email inboxes, the live chat widget, a WhatsApp inbox, an upgrade, a custom domain, and a Postgres plan above Developer.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Your own copy:** run `fly mpg proxy <cluster id>`, then `pg_dump` on your computer. Attachments stay in Tigris. Save the encryption key too, with `fly ssh console -C "printenv LIBREDESK_APP__ENCRYPTION_KEY"`: with another key, Libredesk can't read its saved mailbox passwords.
- **Timezone and business hours:** set both under **Admin > General**. The timezone starts as Asia/Kolkata, and response targets need the business hours.
- **Mail for invitations and password resets:** save a mail server under **Admin > Notifications > Email**, then run `fly apps restart <app>`. Without one, add the agent, then edit them and use **Set password**.
- **Mailboxes:** Libredesk checks each one every 5 minutes, unless you change it on the inbox.
- **Lost System password:** open `fly ssh console`, run `cd /libredesk && ./libredesk --set-system-user-password`, and type a new one.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change **Root URL** under **Admin > General**, and paste the live chat script into your website again, because it holds the address.

## Troubleshooting

- **The release command stops with a password error.** The admin password breaks the rule above.
- **Attachments fail.** Check the `LIBREDESK_UPLOAD__S3__*` settings. Libredesk reads only `LIBREDESK_*` names, so the `AWS_*` secrets that `fly storage create` sets don't reach it.
- **Links point to `localhost`.** Set the Root URL, step 2 above.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36 | `iad` | 1 min 51 s |
| Dec 16, 2026 | v0.5.36 | `iad` | 2 min 14 s |

Sign-in, an upload to the bucket and back, a restart and two redeploys worked, with the data kept.

The logo is [`android-chrome-512x512-v2.png`](https://libredesk.io/android-chrome-512x512-v2.png) from the Libredesk website.
