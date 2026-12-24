# Homarr

[Homarr](https://homarr.dev) is a start page for the apps and services you use: boards of links and widgets, such as calendars, weather, media and system status, with search across them. This template runs the official image, version 2.16.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/appdata`, for the SQLite database and Homarr's Redis data. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET_ENCRYPTION_KEY`, which encrypts the passwords and API keys you save for integrations. If it changes, Homarr can't read them and you enter them again.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

Open `https://<app>.fly.dev` right after the deploy, select **Get started** and create the administrator. Until you do, anyone who opens the URL can make that account. After it exists, there is no sign-up page: you add other people in **Manage**, **Users**, or send them an invite.

## Known limits

- **512 MB.** Under 10 board loads at a time for a minute, about 100 MB stayed free, with no failures. 256 MB is too small: Homarr used about 400 MB under that load.
- **Integrations must be reachable from the internet.** Homarr runs on Fly.io, so it can't reach services on your home network unless they have a public address.
- **One Machine only.** The data is in SQLite on one volume.
- **Limits for MCP clients are per visitor address.** Each can register 5 clients a minute. `HOMARR_TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that Homarr finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: integrations, sign-in through an identity provider, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** export a ZIP under **Management > Tools > Backup**. Anyone who has the file can recover your saved service passwords, so keep it private. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Snapshot before an update,** after a new ZIP: `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep a copy of the encryption key:** `fly ssh console -C "printenv SECRET_ENCRYPTION_KEY"` prints it. Without it, Homarr can't read the saved service passwords.
- **Forgotten password:** in `fly ssh console`, run `homarr reset-password --username <name>`. It prints a new password and signs that user out everywhere. The command doesn't return to the prompt, so press Ctrl+C after you copy the password.
- **Use a long password.** Homarr doesn't limit wrong ones.
- **Invite people** under **Management > Users > Invitations**. Homarr shows each link once, and you send it yourself.
- **Turn off analytics:** Homarr sends anonymous product analytics to its developers by default. The switch is in the setup's Essentials step.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Homarr needs no change.

## Troubleshooting

- **Integrations stop working after a change of secrets.** `SECRET_ENCRYPTION_KEY` changed. Set the old value back, or enter the integrations' passwords and keys again.
- **The boards are gone after a deploy.** The volume isn't mounted at `/appdata`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 33 s |

The administrator was created in the onboarding, and the board and the signed-in session survived a restart and a redeploy. A stranger who opens the URL afterward gets the sign-in page, and `/auth/register` returns 404.

On Dec 24, one address registered MCP clients until it was refused. Another address could still register one, and a faked address header didn't get around the limit.

The logo is [`apps/docs/public/img/logo.svg`](https://github.com/homarr-labs/homarr/blob/16fd7e4614ccca72c86b0110d35a2008b9da57ff/apps/docs/public/img/logo.svg) from the Homarr repo.
