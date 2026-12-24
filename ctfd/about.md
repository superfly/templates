CTFd runs capture the flag contests: security puzzles where each solved challenge gives up a flag, a short text that players submit for points. You write the challenges, players join alone or in teams, and a scoreboard ranks them live. It is open source under the Apache 2.0 license.

## What you can do with CTFd

- Run a timed contest that opens and closes by itself, with a scoreboard you can freeze for the last hour.
- Lower a challenge's points as more people solve it, sell hints for points, and unlock a challenge after another one.
- Attach files, and accept a fixed flag or a pattern.
- Keep a set of challenges open all year for a class or new hires.

## Hosting CTFd on Fly.io

CTFd is a Python web app. The project asks for at least two CPU cores and 1 GB of memory, and recommends MySQL and Redis.

This template runs CTFd on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and uploaded files. That suits building challenges, a class or a small contest. It serves the contest site only: a server that players attack has to run somewhere else.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app right away and finish its setup page. Until you do, anyone who opens the URL can, and becomes the admin.
2. Decide who can join. Sign-up is open to anyone by default. Under Admin Panel > Config, set a Registration Code, or set Registration Visibility to Private and add players yourself.
3. Add challenges under Admin Panel > Challenges.
4. Before a contest, set `auto_stop_machines = "off"`, `min_machines_running = 1` and `memory = "1gb"` in `fly.toml` and deploy, so the Machine stays on. Don't deploy during the contest: each deploy signs everyone out.
5. For a backup, open `fly ssh console` with CTFd running and run `python -c "import sqlite3; sqlite3.connect('/var/data/ctfd.db').execute('VACUUM INTO \"/tmp/ctfd.db\"')"`. Then run `fly ssh sftp get /tmp/ctfd.db` and `fly ssh sftp get -R /var/data/uploads`.
6. Before an update, read the changelog, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run CTFd on Fly.io

- **Pay for CPU and memory while people play.** Between contests the Machine stops and only the Volume is billed. Challenges, players and scores stay on it.
- **Flags and player accounts sit on an encrypted disk.** The Volume is encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days.
- **One guesser doesn't lock everyone out.** CTFd limits sign-in tries by network address, and the template gives it the visitor's address, not the proxy's.

## Questions

### Can it handle a large event?

Not as set up. CTFd says that serving large numbers of users can be difficult. Point `DATABASE_URL` and `REDIS_URL` at a MySQL and a Redis server of your own, and test with many players before the day.

### Can I restore a CTFd export?

Not here. Admin Panel > Config > Backup makes a full export, but CTFd refuses to import one into SQLite. Keep the export as an archive, and use the files from step 5 as this app's backup.

### How is this different from hosted CTFd?

The company behind CTFd sells hosting that also runs challenge servers and sends email for you, and its higher plans accept uploaded themes and plugins. Here, themes and plugins need your own image built from CTFd's.

### Why don't password reset emails arrive?

CTFd needs a mail server first. Add one under Admin Panel > Config > Email.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. CTFd has no address setting to change.

## Links

- [CTFd website](https://ctfd.io)
- [CTFd source on GitHub](https://github.com/CTFd/CTFd)
- [CTFd docs](https://docs.ctfd.io)
- [Getting started tutorial](https://docs.ctfd.io/tutorials/getting-started/)
- [Update CTFd](https://docs.ctfd.io/docs/deployment/updating)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
