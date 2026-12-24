Mailpit is a test inbox for the email your apps send. Point a staging app at it instead of a real mail server, and every message lands in one web inbox, whoever it is addressed to. You see the HTML, text, headers and attachments, and nothing reaches a customer. It is open source under the MIT license, and was inspired by MailHog, which is no longer maintained.

## What you can do with Mailpit

- Open the password reset your staging app just sent, and click its link.
- Have an automated test ask the API for the newest message and read the sign-in code from it.
- Score a newsletter's HTML against what Gmail, Outlook and other mail clients support.
- Test the links and images in a message before you send it for real.
- Find one message among hundreds by sender, subject or tag.

## Hosting Mailpit on Fly.io

Mailpit is one Go program: a web inbox with an API, and an SMTP server. It keeps messages in a SQLite database. It has to be up when your app sends, or the app gets an error.

This template runs Mailpit on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the messages. Fly.io handles HTTPS for the inbox and TLS for SMTP. The launch generates two sign-ins, one to read mail and one to send it. Mail over 25 MB is refused, so keep attachments under 18 MB.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and sign in as `admin`, with the password after the colon in `MP_UI_AUTH`. Everyone with this sign-in can read and delete every message.
2. In your app's mail settings, set the host to `<app>.fly.dev`, the port to 465 and TLS on. The user name is `mail`, and the password comes after the colon in `MP_SMTP_AUTH`.
3. To see a sign-in again, run `fly ssh console -C "printenv MP_SMTP_AUTH"`, or the same with `MP_UI_AUTH`.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. To keep the messages, run `fly ssh console -C "/mailpit dump --database /data/mailpit.db /tmp/mail"`, then `fly ssh sftp get -R /tmp/mail`. Each is an `.eml` file.

## Why run Mailpit on Fly.io

- **Staging, CI and laptops share one inbox.** Each sends to the same public address with the SMTP sign-in.
- **TLS on SMTP with no certificate to make.** Fly.io ends the TLS, so passwords and messages don't cross the internet in the clear.
- **Reset links and codes are encrypted at rest.** Test mail is full of them, and Mailpit keeps it on a Volume that Fly.io encrypts.

## Questions

### Can Mailpit send mail to a real address?

Not as the template sets it up. It can pass mail on only after you give it another mail server, with the `MP_SMTP_RELAY_*` or `MP_SMTP_FORWARD_*` settings.

### Why can't my app connect to Mailpit?

Most often it uses STARTTLS or port 587. Mailpit here takes only port 465, with TLS from the start. In Django that is `use_ssl` (`EMAIL_USE_SSL` before 6.1), and in Nodemailer `secure: true`. If the credentials are refused, use the SMTP sign-in, not the inbox one.

### Can automated tests read the messages?

Yes. Call `/api/v1/message/latest` for the newest message in full, or `/api/v1/search?query=to:<address>` to find one, with the inbox sign-in as basic auth.

### How long does Mailpit keep messages?

It keeps the newest 500 and deletes older ones. To change that, set `MP_MAX_MESSAGES` under `[env]` in `fly.toml` and deploy, or `MP_MAX_AGE` to delete by age, such as `7d`.

### Can each person have their own inbox?

No. You can put several `user:password` pairs in `MP_UI_AUTH`, with a space between them, but they all open the same inbox.

## Links

- [Mailpit website](https://mailpit.axllent.org)
- [Mailpit source on GitHub](https://github.com/axllent/mailpit)
- [Mailpit docs](https://mailpit.axllent.org/docs/)
- [API reference](https://mailpit.axllent.org/docs/api-v1/)
- [Relay settings](https://mailpit.axllent.org/docs/configuration/smtp-relay/)
