# 2FAuth

[2FAuth](https://docs.2fauth.app) keeps your two-factor accounts in a site of your own and shows their codes, like an authenticator app you can open from any device. This template runs the official image, version 10.0.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/2fauth`, for the SQLite database, the sessions and the icons. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `APP_KEY`, which encrypts the saved secrets of your accounts once you turn encryption on (step 3 below). After that, lose it and the accounts can't be read.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. The first account is the admin. Until you make it, anyone who opens the URL can.
2. Open **Admin**, then **Authentication**, and turn on **Disable registration**. Until you do, anyone can make an account.
3. Open **Admin**, then **App setup**, and turn on **Protect sensitive data**. It is off at first, and no setting in `fly.toml` turns it on. Until you do, the secrets of your accounts are plain text in the database and its snapshots.
4. Add an account: scan its QR code, or paste its `otpauth://` link.

## Known limits

- **It is slow under a crowd.** A page takes about 0.5 s. Ten people who each loaded pages without a pause used up the Machine's share of CPU in a minute, and pages then took about 15 s until the load stopped. More memory doesn't help, because the limit is CPU. One person, or a family, is fine.
- **256 MB is the size.** Under that load 32 MB stayed free, and PHP never runs more than 5 workers.
- **2FAuth limits each account to 60 API requests a minute,** and answers 429 after that.
- **Older snapshots keep plain text.** Turning on **Protect sensitive data** also encrypts the accounts you already have, but not the volume snapshots made before it. Each goes away after 5 days.
- **One Machine only.** The data is in SQLite on one volume.
- **Keep a backup of `APP_KEY`:** `fly ssh console -a <app> -C "printenv APP_KEY"`. With **Protect sensitive data** on, a new key makes the saved accounts unreadable.
- **No email.** 2FAuth makes new accounts confirm their email address by default. This template sends no email, so `ENFORCE_EMAIL_VERIFICATION = "false"` in `fly.toml` turns that off. Without that line, a new account can't add anything. To use it, set up email with [2FAuth's `MAIL_*` settings](https://docs.2fauth.app/getting-started/config/env-vars/#email-setting) first.
- **Sign-in limits are per visitor address.** 5 wrong passwords for an account block that address for a minute, and 20 from any addresses block the account for a minute. `TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that 2FAuth finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: email, passkeys and SSO.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** `fly ssh sftp get /2fauth/database.sqlite`. Keep the file apart from `APP_KEY`, and keep both: with **Protect sensitive data** on, one is no use without the other. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Add people:** with registration off, open **Admin**, then **Users**, then **Create a user**. To let people share accounts, turn on **Enable sharing** in **Admin**, then **App setup**.
- **Move accounts out:** open **Manage**, select the accounts and choose **Export**. The file shows the secrets in plain text.
- **Forgotten password:** under `[env]` in `fly.toml`, set `MAIL_MAILER = "log"` and `LOG_LEVEL = "debug"`, run `fly deploy`, and ask for a reset link on the sign-in page. `fly ssh console -C "grep -rh password/reset /2fauth/storage/logs"` prints it. Then remove both lines and deploy.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `APP_URL` under `[env]` in `fly.toml` to the new address and deploy. Passkeys belong to the old address, so register them again.

## Troubleshooting

- **The health check fails for a minute under load.** The Machine used up its CPU share. It comes back when the load stops.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 33 s |

The first account was the admin. An account and its code survived a restart and a redeploy, and so did the sign-in. With registration turned off, a stranger's sign-up got a 403. A saved secret was plain text in the database before **Protect sensitive data** was on and encrypted after it, and its code still worked after a restart. An app on 9.1.0 upgraded to 10.0.0 with one deploy and kept its account and codes. People who were signed in had to sign in again.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`public/logo.svg`](https://github.com/Bubka/2FAuth/blob/b3180c84bb33cd410b768021b7ebd5c994a457a7/public/logo.svg) from the 2FAuth repo, with its white fill made black, so it shows on a white page.
