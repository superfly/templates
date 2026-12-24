Vikunja is a to-do app for one person, a household or a team. Each project can be a list, a kanban board, a table or a Gantt chart, and you can share it with other people. It is open source under the AGPL-3.0, and a self-hosted server has no limit on users.

## What you can do with Vikunja

- Type `Pay rent tomorrow *bills !4` to add a task with its due date, label and priority already set.
- Share a project with a person, a team or a public link, and choose who can only read.
- Assign tasks, comment on them, and link the ones that block each other.
- Sync your tasks with Apple Reminders or an Android task app over CalDAV, which Vikunja still calls early alpha.
- Import from TickTick, WeKan or a CSV file. Todoist, Trello and Microsoft To Do need API keys that you register yourself.

## Hosting Vikunja on Fly.io

Vikunja is one process with a database, which can be one SQLite file, and a folder for attachments. It needs its own public address, and a secret that keeps people signed in across restarts. Email is off until you give it an SMTP server.

This template runs Vikunja on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and attachments. The launch sets the address and generates the secret.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign-up is closed, so create your account from your terminal: `fly machine exec '/app/vikunja/vikunja user create -u admin -e you@example.com -p <password>' -a <app>`.
2. Open `https://<app>.fly.dev` and sign in as `admin`. Run the same command with another name and email for each person you want to add.
3. To back up, each person opens Settings > Export your Vikunja data, requests a copy, and reloads the page to download a ZIP of their projects, tasks and attachments. Import from other services > Vikunja Export reads it back. For a ZIP over 20 MB, first set `VIKUNJA_FILES_MAXSIZE = "200MB"` under `[env]` in `fly.toml` and deploy. The Volume's daily snapshots cover the whole server, kept for 5 days unless you raise it, up to 60.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Vikunja on Fly.io

- **Reminders fire on time.** Vikunja checks for due reminders every minute, and only while it runs. The Machine stays on, so none of them wait for someone to open the app.
- **Its address is right from the first deploy.** The launch gives Vikunja its HTTPS URL, which it needs for share links and emails.
- **Task lists and attachments are encrypted at rest.** They are on the app's own Volume, and the secret that signs sign-ins is in Fly.io's vault.

## Questions

### Can people sign up on their own?

Not as launched. To let them, set `VIKUNJA_SERVICE_ENABLEREGISTRATION = "true"` in `fly.toml` and deploy. Until you set it back, anyone with the URL can make an account.

### Why is my right password refused?

After 10 wrong passwords, from anyone, Vikunja locks the account. Run `fly machine exec <machine id> "/app/vikunja/vikunja user change-status <username> --enable" -a <app>`. `fly machine list` shows the machine ID.

### What if I forget my password?

Without email, Vikunja can't send a reset link. Run `fly machine exec <machine id> "/app/vikunja/vikunja user reset-password <username> --direct --password <new password>" -a <app>`. `fly machine list` shows the machine ID.

### Do reminders work without email?

Yes, inside Vikunja: they appear in its notifications, and a webhook can send them to another service. For email, set `VIKUNJA_MAILER_ENABLED` to `true` and the other `VIKUNJA_MAILER_*` settings for your SMTP server.

### Which features are paid?

The admin panel, time tracking, audit logs and user invites need a Vikunja Pro license. Projects, sharing, teams and every view work without one.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `VIKUNJA_SERVICE_PUBLICURL` in `fly.toml` to the new address and deploy, because share links and emails use it.

## Links

- [Vikunja website](https://vikunja.io)
- [Vikunja source on GitHub](https://github.com/go-vikunja/vikunja)
- [Import from other services](https://vikunja.io/docs/migration-from-third-party-services/)
- [Use Vikunja with a calendar app](https://vikunja.io/docs/caldav/)
- [What to back up](https://vikunja.io/docs/what-to-backup/)
- [Volume snapshots](https://docs.fly.io/volumes/snapshots)
