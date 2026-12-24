# Vikunja

[Vikunja](https://vikunja.io) is a to-do app for one person or a team: projects with lists, kanban boards, tables and a Gantt chart, with labels, due dates, reminders and sharing. This template runs the official image, version 2.9.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and attachments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `VIKUNJA_SERVICE_SECRET`, which signs sign-ins, so people stay signed in after a deploy.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. Until you do, anyone who opens the URL can make one. Vikunja has no setting that creates the first account.
2. When everyone who needs an account has one, turn off sign-up: `fly secrets set VIKUNJA_SERVICE_ENABLEREGISTRATION=false -a <app>`. Until you do, anyone can make an account. To let someone else in later, set it to `true` for a moment.

## Known limits

- **Some features need a license.** Vikunja 2 keeps the admin panel, time tracking, audit logs and user invites behind a paid license key. Tasks, projects, boards, sharing and teams work without one. Without the license, no account can be an instance admin.
- **No email.** Reminders and password resets by email need SMTP settings (`VIKUNJA_MAILER_*`). Without them, a forgotten password can't be reset.
- **256 MB is enough.** Under 10 task searches at a time for a minute, at least 112 MB stayed free, with no failures.
- **No shell in the image.** `fly ssh console` doesn't work; run Vikunja's own commands with `fly machine exec <machine id> "/app/vikunja/vikunja <command>" -a <app>`.
- **One Machine only.** The data is in SQLite on one volume.
- **Sign-in limits are per visitor address.** Each gets 10 tries a minute. `VIKUNJA_SERVICE_TRUSTEDPROXIES` in `fly.toml` lists Fly.io's addresses, so that Vikunja finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: email, and the desktop and phone apps.

## Troubleshooting

- **Strangers have accounts.** Sign-up is open until you set `VIKUNJA_SERVICE_ENABLEREGISTRATION=false`. Set it, find their IDs with `fly machine exec <machine id> "/app/vikunja/vikunja user list" -a <app>`, then delete each one with `user delete <id> --now --confirm` the same way.
- **Everyone is signed out after a deploy.** `VIKUNJA_SERVICE_SECRET` is missing, so Vikunja makes a new one at each start. Set it once: `fly secrets set VIKUNJA_SERVICE_SECRET=$(openssl rand -hex 32) -a <app>`.
- **The tasks are gone after a deploy.** The volume isn't mounted at `/data`, or `VIKUNJA_DATABASE_PATH` doesn't point into it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

The first account signed up and a task survived a restart and a redeploy. A stranger's sign-up worked before `VIKUNJA_SERVICE_ENABLEREGISTRATION=false` and got a 404 after it. An app on 2.8.0 upgraded to 2.9.1 with one deploy, and kept its account, task, attachment and share link.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`frontend/originalMedia/images/logo.svg`](https://github.com/go-vikunja/vikunja/blob/6e788bf87cebe50e2b8d034b213fcf94ae5449ee/frontend/originalMedia/images/logo.svg) from the Vikunja repo.
