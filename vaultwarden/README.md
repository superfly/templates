# Vaultwarden

[Vaultwarden](https://github.com/dani-garcia/vaultwarden) is a password manager server that works with the official Bitwarden® apps and browser extensions. It is written in Rust and uses little memory. This template runs the official image, version 1.38.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database with the encrypted vaults, and the attachments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `ADMIN_TOKEN`, which opens the admin page at `/admin`.

It asks for nothing. Sign-up is off: you invite each person from the admin page.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Copy the admin token from the deploy's first step.
2. Open `https://<app>.fly.dev/admin`, enter the token, select **Users**, then **Invite User**, and enter your email.
3. Open `https://<app>.fly.dev/#/register` and create your account with that email. Without email settings, an invited email can register at once.
4. In a Bitwarden app, choose **Self-hosted** and enter `https://<app>.fly.dev` as the server URL, then sign in.

## Known limits

- **The admin token is plain text,** and Vaultwarden logs a notice about it. To store a hash instead, open `fly ssh console -a <app>`, run `/vaultwarden hash`, and set the result with `fly secrets set ADMIN_TOKEN='<hash>' -a <app>`.
- **Keep the volume safe.** It holds every vault. Your master password encrypts the vault, but Vaultwarden can't recover a lost master password.
- **No email.** Invites, new-device alerts and two-step login by email need SMTP settings (`SMTP_HOST` and the others in [Vaultwarden's wiki](https://github.com/dani-garcia/vaultwarden/wiki/SMTP-Configuration)).
- **`IP_HEADER = "Fly-Client-IP"` stays.** Without it, Vaultwarden sees Fly.io's proxy as every visitor, so all visitors share one sign-in rate limit, and the log shows no real addresses.
- **256 MB is the size.** 10 visitors at once for a minute on the web vault and the API gave no errors, with about 150 MB free.
- **New accounts need current Bitwarden apps.** An account made on 1.38.0 works only with Bitwarden apps from 2026.10.1 (2026.10.2 for the desktop app). An older one says "Please update your app to continue using Bitwarden".
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: the phone, desktop and browser extension apps. The sign-in test used the web vault and Bitwarden's command-line app.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** update each Bitwarden app first, then change the version and its `@sha256` digest on the `image` line in `fly.toml` and run `fly deploy`. A new tag with the old digest deploys the old version. Keep settings in environment variables: saving on the admin page writes a settings file that overrides them.
- **Back up:** run `/vaultwarden backup` in `fly ssh console`, which writes a copy of the database to `/data`. Copy that file and `/data/rsa_key.pem` off with `fly ssh sftp get`, and the attachments with `fly ssh sftp get -R /data/attachments`. Without the key, every device signs out. Vaultwarden's docs say not to rely on disk snapshots, so treat the Volume's daily snapshots, kept 5 days, as a second copy.
- **A lost master password can't be reset,** not even from the admin page. Set up emergency access with someone you trust before you need it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 21 s |

The admin page opened with the token and refused a wrong one. An invited email could start registration, and a stranger's email got "Registration not allowed". The invited user signed in from the Bitwarden CLI 2026.11.2, and a saved login with an attachment survived a restart and a redeploy. An app on 1.37.5 upgraded to 1.38.0 with one deploy, and kept its account, saved login and attachment.

The logo is [`resources/vaultwarden-icon.svg`](https://github.com/dani-garcia/vaultwarden/blob/6ed6921cc2b0e03b4d74189574d2a5e71c512e97/resources/vaultwarden-icon.svg) from the Vaultwarden repo, at 1.37.5. Vaultwarden is not associated with Bitwarden or Bitwarden, Inc.
