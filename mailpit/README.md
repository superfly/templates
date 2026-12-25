# Mailpit

[Mailpit](https://mailpit.axllent.org) catches the email that your apps send while you build and test them, so nothing reaches a real inbox. You read each message in a web inbox, with its HTML, text, headers and attachments. This template runs the official image, version 1.35.1. It is for testing only: it never delivers mail onward.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB and 512 MB of swap, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database of messages. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two services:** the web inbox on HTTPS (port 443), and SMTP with TLS on port 465 (SMTPS). Fly.io holds the TLS certificate for both.
- **Two generated secrets:** `MP_UI_AUTH`, the inbox sign-in, and `MP_SMTP_AUTH`, the sign-in your apps send with. Each is `user:password`.

Destroying the app deletes the volume and every message.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra. No dedicated IPv4 is needed.

## First sign-in

1. Save both sign-ins that the launch shows. The user name is before the colon, the password after it.
2. Open the app and sign in with the first one.
3. In your app's mail settings, use host `<app>.fly.dev`, port `465`, TLS on (also called SMTPS or implicit TLS, not STARTTLS), and the SMTP user name and password.

## Known limits

- **Port 465 only.** Fly.io's proxy handles the TLS, so a client that only speaks STARTTLS on port 587 or plain SMTP on port 25 can't connect from outside.
- **Mailpit keeps the newest 500 messages** and deletes older ones. Set `MP_MAX_MESSAGES` in `[env]` to keep more, or `0` for no limit.
- **Mail up to 25 MB,** which is an attachment of about 18 MB, because email encoding makes files larger. A larger mail is refused with a `552` error. A mail over about 10 MB can take a minute or more to store, and the inbox may not answer meanwhile. One that is nearly all HTML tags can still run Mailpit out of memory, and that mail is lost.
- **One Machine only.** The messages are in SQLite on one volume.
- Not tested: sending from your other Fly.io apps over the private network (`<app>.internal`, port `1025`), the POP3 server, message relay, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep the messages:** run `fly ssh console -C "/mailpit dump --database /data/mailpit.db /tmp/mail"`, then `fly ssh sftp get -R /tmp/mail`. Each is an `.eml` file. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **See a sign-in again:** `fly ssh console -C "printenv MP_SMTP_AUTH"`, or the same with `MP_UI_AUTH`.
- **How long messages stay:** set `MP_MAX_MESSAGES` under `[env]` in `fly.toml` to keep more than 500, or `MP_MAX_AGE` to delete by age, such as `7d`. Then deploy.
- **More sign-ins:** put several `user:password` pairs in `MP_UI_AUTH`, with a space between them. They all open the same inbox.
- **Pass messages on to a real mail server:** set the `MP_SMTP_RELAY_*` settings from [Mailpit's docs](https://mailpit.axllent.org/docs/configuration/smtp-relay/).
- **Tests:** `/api/v1/message/latest` gives the newest message in full, and `/api/v1/search?query=to:<address>` finds one, with the inbox sign-in as basic auth.
- **Django and Nodemailer:** use `use_ssl` in Django (`EMAIL_USE_SSL` before 6.1) and `secure: true` in Nodemailer.

## Troubleshooting

- **The app has no address after the deploy.** A deploy with a TCP service doesn't add IP addresses by itself. Run `fly ips allocate-v4 --shared -a <app>` and `fly ips allocate-v6 -a <app>`. Both are free.
- **The client says the connection was closed or timed out.** It is trying STARTTLS or plain SMTP. Turn on TLS (SMTPS) and use port 465.
- **The client says "Authentication credentials invalid".** Use the SMTP sign-in (`MP_SMTP_AUTH`), not the inbox one. Read it with `fly ssh console -a <app> -C "printenv MP_SMTP_AUTH"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 24 s |
| Dec 17, 2026 | v0.5.37 | `iad` | 21 s |

On Dec 24, with swap added: the messages survived a restart and a redeploy. Then, with the 25 MB limit added too: a 25 MB mail with an attachment and a 25 MB HTML report were stored, and a 30 MB mail was refused.

On Dec 17, before those two settings: mail sent over SMTPS on port 465, through the shared IPv4 address, showed in the inbox, and a wrong SMTP password was refused. The messages survived a restart and a redeploy. Five senders for 60 seconds (206 messages, none failed) and 20 inbox requests a second, all answered, left 147 MB of 210 MB free. Sending over IPv6 was not tested.

The logo is [`server/ui/favicon.svg`](https://github.com/axllent/mailpit/blob/e7518f1b9476a67ba824c65bb651438497a02ac1/server/ui/favicon.svg) from the Mailpit repo.
