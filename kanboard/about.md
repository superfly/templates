Kanboard is a kanban board that shows a small team what is waiting, in progress and done, with swimlanes, task limits and rules that act on tasks for you. It is open source under the MIT license and in maintenance mode: its author makes small fixes, not big new features.

## What you can do with Kanboard

- Set a task limit on a column, which turns red when you go over it.
- Split a board into swimlanes, such as one per client or release.
- Break a task into subtasks, and add comments, files, due dates and time spent.
- Add automatic actions, such as closing a task when it moves to Done.
- Find tasks with searches such as `assignee:me due:tomorrow`, and save them as filters.

## Hosting Kanboard on Fly.io

Kanboard is a PHP app that keeps a SQLite database and attached files in one data folder. Its docs suggest SQLite for one person or a small team. A daily job, at 8:00 UTC, sends overdue notices, updates the reports and runs the automatic actions that work on a schedule.

This template runs Kanboard on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. The daily job doesn't run while the Machine is stopped.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Right away, sign in as `admin` with the password `admin`, then open the admin's menu > My profile > Change password. Until you do, anyone with the URL is an admin. Two-factor authentication is on the same page.
2. Add people under Users management in the same menu. Kanboard has no public sign-up.
3. If you want the daily job, set `auto_stop_machines` to `"off"` and `min_machines_running` to `1` in `fly.toml`, run `fly deploy`, and open the app once.
4. To back up, choose Settings > Download the database. While the Machine is still running, copy attached files with `fly ssh sftp get -R /var/www/app/data/files`. Upload the database, on the same Settings page, restores it. The Volume's daily snapshots, kept for 5 days, are a second copy.
5. Before an update, read the changelog, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Kanboard on Fly.io

- **A quiet board costs only storage.** At night and on weekends, the Machine stops, and a stopped Machine isn't billed for CPU or memory. The next visit starts it.
- **Tasks and files are on one Volume, encrypted at rest.** You can restore a daily snapshot of the whole board into a new Volume.

## Questions

### Is it safe to put Kanboard on the internet?

Kanboard's docs advise against exposing it directly, and suggest a reverse proxy or a VPN, with rate limiting. Fly Proxy is a reverse proxy, but this template adds no rate limit. Use long passwords and two-factor authentication. Kanboard also locks an account for 15 minutes after repeated failed sign-ins.

### Why doesn't Kanboard send email?

It needs an SMTP server. Use `fly secrets set` to set `MAIL_TRANSPORT` to `smtp`, `MAIL_FROM` and the `MAIL_SMTP_*` settings. Enter the app's URL under Settings > Application settings, so links in emails work. Each person then turns on notifications in their profile.

### Can I install plugins?

Not to keep: Kanboard stores plugins outside the Volume, so a restart or a deploy removes them.

### What if I forget the admin password?

Open the app's URL so the Machine starts, then run `fly ssh console`. In it, run `cd /var/www/app && ./cli user:reset-password admin` and type a new password. If you lost your two-factor device, run `./cli user:reset-2fa admin` there too.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change Application URL under Settings > Application settings, or links in emails keep the old address.

## Links

- [Kanboard website](https://kanboard.org)
- [Kanboard source on GitHub](https://github.com/kanboard/kanboard)
- [Kanboard's daily job](https://docs.kanboard.org/v1/admin/cronjob/)
- [Kanboard email settings](https://docs.kanboard.org/v1/admin/email/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
