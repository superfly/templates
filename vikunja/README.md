# Vikunja

[Vikunja](https://vikunja.io) is a to-do app for one person or a team: projects with lists, kanban boards, tables and a Gantt chart, with labels, due dates, reminders and sharing. This template runs the official image, version 2.9.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and attachments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `VIKUNJA_SERVICE_SECRET`, which signs sign-ins, so people stay signed in after a deploy, and `FIRST_PASSWORD`, the password in the command that makes your account.

It asks for your email, for that same command.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

Sign-up is closed, so accounts are made from your terminal.

1. Create your account with the command that the deploy shows. It has your email and a generated password in it, so save the password. To write it yourself: `fly machine exec '/app/vikunja/vikunja user create -u admin -e you@example.com -p <password>' -a <app>`, with a password of at least 8 characters. If flyctl shows a list of Machines, choose the only one.
2. Open `https://<app>.fly.dev` and sign in as `admin`.

Run the same command with another name, email and password for each person who needs an account. To open sign-up instead, set `VIKUNJA_SERVICE_ENABLEREGISTRATION = "true"` in `fly.toml` and deploy.

## Known limits

- **Some features need a license.** Vikunja 2 keeps the admin panel, time tracking, audit logs and user invites behind a paid license key. Tasks, projects, boards, sharing and teams work without one. Without the license, no account can be an instance admin.
- **10 wrong passwords lock the account.** They count from any address, and Vikunja then refuses the right password too. It emails a reset link, which needs SMTP. To unlock without email: `fly machine exec <machine id> "/app/vikunja/vikunja user change-status admin --enable" -a <app>`.
- **No email.** Reminders and password resets by email need SMTP settings (`VIKUNJA_MAILER_*`). Without them, a forgotten password can't be reset.
- **256 MB is enough.** Under 10 task searches at a time for a minute, at least 112 MB stayed free, with no failures.
- **No shell in the image.** `fly ssh console` doesn't work; run Vikunja's own commands with `fly machine exec <machine id> "/app/vikunja/vikunja <command>" -a <app>`.
- **One Machine only.** The data is in SQLite on one volume.
- **Sign-in limits are per visitor address.** Each gets 100 tries a minute, a count it shares with sign-ups and share links. Vikunja's own 10 is too few for people behind one office address. `VIKUNJA_SERVICE_TRUSTEDPROXIES` in `fly.toml` lists Fly.io's addresses, so that Vikunja finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: email, and the desktop and phone apps.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** Fly.io's daily snapshots cover the whole server. They are kept 5 days, and `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. Each person can also open **Settings**, then **Export your Vikunja data**, request a copy, and reload the page to download a ZIP. **Import from other services**, then **Vikunja Export**, reads it back. For a ZIP over 20 MB, first set `VIKUNJA_FILES_MAXSIZE = "200MB"` under `[env]` in `fly.toml` and deploy.
- **Forgotten password, without email:** run `fly machine exec <machine id> "/app/vikunja/vikunja user reset-password <username> --direct --password <new password>" -a <app>`. `fly machine list` shows the machine ID.
- **Email:** set `VIKUNJA_MAILER_ENABLED` to `true` and the other `VIKUNJA_MAILER_*` settings for your SMTP server.
- **Import from Todoist, Trello or Microsoft To Do:** each needs an API key that you register yourself. See [Vikunja's import guide](https://vikunja.io/docs/migration-from-third-party-services/). TickTick, WeKan and CSV files need none.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `VIKUNJA_SERVICE_PUBLICURL` in `fly.toml` to the new address and deploy, because share links and emails use it.

## Troubleshooting

- **The right password gives "account is locked".** See the unlock command above.
- **Strangers have accounts.** The app was made from an older version of this template, where sign-up was open. Add `VIKUNJA_SERVICE_ENABLEREGISTRATION = "false"` under `[env]` in `fly.toml` and deploy. Then find their IDs with `fly machine exec <machine id> "/app/vikunja/vikunja user list" -a <app>`, and delete each one with `user delete <id> --now --confirm` the same way.
- **Everyone is signed out after a deploy.** `VIKUNJA_SERVICE_SECRET` is missing, so Vikunja makes a new one at each start. Set it once: `fly secrets set VIKUNJA_SERVICE_SECRET=$(openssl rand -hex 32) -a <app>`.
- **The tasks are gone after a deploy.** The volume isn't mounted at `/data`, or `VIKUNJA_DATABASE_PATH` doesn't point into it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 23 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

The command made the first account, which signed in, also after a restart. A stranger's sign-up got a 404. After 10 wrong passwords the right one was refused, until the unlock command. A task survived a restart and a redeploy. An app on 2.8.0 upgraded to 2.9.1 with one deploy, and kept its account, task, attachment and share link.

The deploy's command, with the email and the generated password in it, made an account that signed in with that password.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`frontend/originalMedia/images/logo.svg`](https://github.com/go-vikunja/vikunja/blob/6e788bf87cebe50e2b8d034b213fcf94ae5449ee/frontend/originalMedia/images/logo.svg) from the Vikunja repo.
