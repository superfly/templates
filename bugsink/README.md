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
- **1,000 events in 5 minutes for each project** is Bugsink's default limit. Over it, Bugsink answers 429 and drops the event. `MAX_EVENTS_PER_PROJECT_PER_5_MINUTES` changes it.
- **512 MB is the size.** It took 999 events in a minute, then answered 429 to the rest by its limit, with no 5xx and about 240 MB free. At 256 MB, 10 users at once on the sign-in page made the health check fail, and Bugsink stopped answering.
- **One Machine only.** The data is in SQLite on one volume.
- **The license is the PolyForm Shield 1.0.** You may run it for yourself and your company, but not offer it as a service that competes with Bugsink. The image holds an `ee` folder under a separate license, which this template doesn't turn on.
- Not tested: an upgrade, alerts, and source maps.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 32 s |

The admin signed in with the sign-in from the launch, a wrong password was refused, and the sign-up page wasn't there. An error sent to the project's store endpoint showed as an issue, and it survived a restart and a redeploy.

The logo is the [Bugsink organization's picture](https://github.com/bugsink) on GitHub, the same ladybug as Bugsink's favicon.
