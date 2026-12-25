# Bugsink

[Bugsink](https://www.bugsink.com) collects the errors from your apps and groups them into issues, with the stack trace and the request. Your apps send errors with any Sentry SDK: you only change the DSN. This template runs the official image, version 2.7.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It runs the web server and Bugsink's background worker.
- **One volume:** 1 GB at `/data`, for the SQLite database with the users, projects and events. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `SECRET_KEY`, which signs the sessions, and `CREATE_SUPERUSER`, the first admin's email and password.

The admin's email is `admin@<app>.fly.dev`. It asks for nothing.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Copy the sign-in from the deploy's first step. The email is before the colon, and the password is after it.
2. Open the app's URL and sign in.
3. Create a team, then a project. Bugsink shows the DSN to put in your app's Sentry SDK.
4. Sign-up is off. To add people, invite them from the team's page.

## Known limits

- **The admin from the launch is made on the first start only.** After that, change the password in Bugsink. `fly secrets set` has no effect on it.
- **The admin's email isn't a real mailbox.** Change it in Bugsink before you turn on alerts by email.
- **No email.** Invites and alerts by email need SMTP settings (`EMAIL_HOST` and the others in [Bugsink's settings](https://www.bugsink.com/docs/settings/)).
- **1,000 events in 5 minutes for each project** is Bugsink's default limit. Over it, Bugsink answers 429 and drops the event. `MAX_EVENTS_PER_PROJECT_PER_5_MINUTES` changes it. The same limit covers all projects together, so raise `MAX_EVENTS_PER_5_MINUTES` with it. The hourly and monthly limits work the same way.
- **512 MB is the size.** It took 999 events in a minute, then answered 429 to the rest by its limit, with no 5xx and about 240 MB free. At 256 MB, 10 users at once on the sign-in page made the health check fail, and Bugsink stopped answering.
- **Bugsink keeps up to 10,000 events for each project** by default, and drops old and repetitive ones first.
- **Bugsink reports to its maker** its address, sender email, version and user counts, unless you set `PHONEHOME = "false"` under `[env]`.
- **Error tracking only.** Bugsink tells the Sentry SDKs to stop sending traces, and drops replays and logs.
- **One Machine only.** The data is in SQLite on one volume.
- **The license is the PolyForm Shield 1.0.** You may run it for yourself and your company, but not offer it as a service that competes with Bugsink. The image holds an `ee` folder under a separate license, which this template doesn't turn on.
- Not tested: an upgrade, alerts, and source maps.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Invite people:** select **Invite Member** on the team's member page. With no mail server, Bugsink gives you the link to pass on. Anyone you invite can invite others, unless you set `USER_REGISTRATION = "CB_ADMINS"` under `[env]`.
- **Alerts:** select the megaphone icon next to the project, add a chat channel and test it. Email needs your own mail server: set `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` and `DEFAULT_FROM_EMAIL` with `fly secrets set`.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version changes the database when it starts, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `rm -f /tmp/bugsink.db; python -m sqlite3 /data/db.sqlite3 "VACUUM INTO '/tmp/bugsink.db'"` in `fly ssh console`, then `fly ssh sftp get /tmp/bugsink.db` on your computer. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Forgotten password:** in `fly ssh console`, run `cd /app && bugsink-manage create_set_password_link <email>`. It prints a link that sets a new password.
- **Own domain:** run `fly certs add <domain>`, point its DNS at the app, set `BASE_URL` in `fly.toml` to the new address and run `fly deploy`. Bugsink then refuses errors sent to the old address. To accept both while you update your apps, set `ALLOWED_HOSTS` to `<app>.fly.dev,<domain>`, with no space.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 32 s |

The admin signed in with the sign-in from the launch, a wrong password was refused, and the sign-up page wasn't there. An error sent to the project's store endpoint showed as an issue, and it survived a restart and a redeploy.

The logo is the [Bugsink organization's picture](https://github.com/bugsink) on GitHub, the same ladybug as Bugsink's favicon.
