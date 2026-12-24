# Mealie

[Mealie](https://mealie.io) keeps your recipes, imports them from a link, plans meals and makes shopping lists. With an AI provider, it can also read a recipe from a photo, a video or pasted text. This template runs the official image, version 3.33.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/app/data`, for the SQLite database and recipe images. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** Mealie makes its own signing key on its first start, on the volume.

## Monthly cost

About $3.84 in Ashburn (`iad`) when it runs all the time: $3.69 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra, and so is the AI provider's own bill.

## First sign-in

1. Sign in right after the deploy at `https://<app>.fly.dev/login` with `changeme@example.com` and `MyPassword`. Change the password, then the email, under your profile. Until you do, anyone who knows Mealie's default login can sign in. Mealie has no setting for the first admin.
2. Changing the password signs you out. Sign in again with the new one.
3. Sign-up is closed (`ALLOW_SIGNUP = "false"`). Invite others from **Settings**, **Users**.
4. To use AI, add a provider and its API key in the group settings.

## Known limits

- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Mealie.
- **512 MB is the size.** It held 10 clients on the recipe list for 60 seconds, then 10 on the home page for 30 seconds, with no failures and 140 MB of 470 MB free. At 256 MB, Mealie ran out of memory as it started.
- **The first visit after a quiet time waits** a few seconds while the Machine starts.
- **No email.** Password resets and invitations by email need the `SMTP_` settings.
- Not tested: an upgrade, AI features, and email.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open `https://<app>.fly.dev/admin/backups`, create a backup and download the ZIP. It holds everything, any AI key in plain text included, so keep it private. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Invite your household:** open your profile and choose **Get Invite Link**.
- **Locked out:** five wrong passwords lock an account, and on a Machine that stops, the lock can last past its 24 hours. Open the app, run `fly ssh console`, then `/opt/mealie/bin/python -m mealie.scripts.reset_locked_users`. For a lost password, run `/opt/mealie/bin/python -m mealie.scripts.change_password` there.
- **Scheduled webhooks:** Mealie sends them only while it runs, and skips the ones it missed. To keep it on, set `auto_stop_machines = "off"` and `min_machines_running = 1` in `fly.toml`, run `fly deploy`, and open the app once.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `BASE_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **The Machine never passes its health check, and the logs say `Out of memory: Killed process (mealie)`.** The Machine has less than 512 MB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 42 s |

The default login worked, and stopped working once the password and email changed. A recipe survived a restart and a redeploy.

The logo is [`frontend/public/icons/android-chrome-512x512.png`](https://github.com/mealie-recipes/mealie/blob/43922816a2b8a06c232a7c290e3f9bf58caa831b/frontend/public/icons/android-chrome-512x512.png) from the Mealie repo.
