Bugsink is an error tracker you host yourself. Your apps report errors to it through the Sentry SDKs, and it groups them into issues with the stack trace and the request that failed. Its source code is public under the PolyForm Shield license: you can use it for anything except offering a product that competes with it.

## What you can do with Bugsink

- Keep the Sentry SDK your app already uses, and change only the DSN, the address it reports to.
- Get a message in Slack, Discord, Microsoft Teams, Telegram or email when a new error appears, or when a resolved one comes back.
- Upload source maps with the Sentry CLI, and read minified JavaScript errors in your own source code.
- Let a script or an AI agent read issues and stack traces over the REST API, with a token.

## Hosting Bugsink on Fly.io

Bugsink is a Python web server and a background worker in one container. It keeps the users, projects and events in SQLite on a local disk, which its docs call ready for production. By default Bugsink keeps up to 10,000 events for each project, and drops old and repetitive ones first. It reports its address, sender email, version and user counts to its maker, unless you set `PHONEHOME = "false"` under `[env]`.

This template runs Bugsink on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in with the email and password from the launch. The email isn't a real mailbox, so change it under Users before you turn on email alerts.
2. Create a team and a project. Bugsink shows the DSN and the setup code for your SDK.
3. Nobody can sign up without an invite, but anyone you invite can invite others, unless you set `USER_REGISTRATION = "CB_ADMINS"` under `[env]`. Select Invite Member on the team's member page. With no mail server, Bugsink gives you the link to pass on.
4. Select the megaphone icon next to the project, add a chat channel and test it. Email needs your own mail server: set `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` and `DEFAULT_FROM_EMAIL` with `fly secrets set`.
5. A new version changes the database when it starts. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For your own copy, run `rm -f /tmp/bugsink.db; python -m sqlite3 /data/db.sqlite3 "VACUUM INTO '/tmp/bugsink.db'"` in `fly ssh console`, then `fly ssh sftp get /tmp/bugsink.db` on your computer.

## Why run Bugsink on Fly.io

- **A crash at night is recorded.** The Machine stays on to receive it.
- **Error reports hold personal data.** They can carry user IDs, email addresses and session tokens. Their Volume is encrypted at rest.

## Questions

### Does Bugsink do tracing, session replay or logs?

No, it tracks errors only. It tells Sentry SDKs to stop sending traces, and throws away replays and logs.

### Why are some of my errors missing?

Check the rate limit first. By default Bugsink takes 1,000 events in 5 minutes, then answers 429 and drops the rest. That limit applies to each project and to all projects together, so raise both `MAX_EVENTS_PER_PROJECT_PER_5_MINUTES` and `MAX_EVENTS_PER_5_MINUTES` under `[env]`. The hourly and monthly limits work the same way.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `BASE_URL` in `fly.toml` to the new address and run `fly deploy`. Bugsink then refuses errors sent to the old address. To accept both while you update your apps, set `ALLOWED_HOSTS` to `<app>.fly.dev,<domain>`, with no space.

### How do I reset a lost password?

In `fly ssh console`, run `cd /app && bugsink-manage create_set_password_link <email>`. It prints a link that sets a new password.

## Links

- [Bugsink website](https://www.bugsink.com)
- [Bugsink source on GitHub](https://github.com/bugsink/bugsink)
- [Bugsink docs](https://www.bugsink.com/docs/)
- [Bugsink settings](https://www.bugsink.com/docs/settings/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
