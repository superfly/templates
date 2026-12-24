CTFd runs capture the flag contests: security puzzles where each solved challenge gives up a flag, a short text that players submit for points. You write the challenges, players join alone or in teams, and a scoreboard ranks them live. It is open source under the Apache 2.0 license.

## What you can do with CTFd

- Run a timed contest that opens and closes by itself, with a scoreboard you can freeze for the last hour.
- Lower a challenge's points as more people solve it, sell hints for points, and unlock a challenge after another one.
- Attach files, and accept a fixed flag or a pattern.
- Keep challenges open all year for a class or new hires.

## Hosting CTFd on Fly.io

CTFd is a Python web app. Its docs ask for at least two CPU cores and 1 GB of memory, and recommend MySQL and Redis.

This template runs CTFd on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and uploaded files. That suits building challenges, a class or a small contest. A server that players attack has to run somewhere else.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app right away and finish its setup page. Until you do, anyone who opens the URL can become the admin.
2. Anyone can sign up by default. Under Admin Panel > Config, set a Registration Code, or set Registration Visibility to Private and add players yourself. Names and scores are public too: set Account Visibility and Score Visibility to Private to hide them.
3. Add challenges under Admin Panel > Challenges.
4. Before a contest, set `auto_stop_machines = "off"`, `min_machines_running = 1` and `memory = "1gb"` in `fly.toml` and deploy, so the Machine stays on. Set the first two back afterwards. Don't deploy during the contest: each deploy or stop signs everyone out.
5. For a backup, open `fly ssh console` with CTFd running and run `python -c "import sqlite3; sqlite3.connect('/var/data/ctfd.db').execute('VACUUM INTO \"/tmp/ctfd.db\"')"`. Then run `fly ssh sftp get /tmp/ctfd.db` and `fly ssh sftp get -R /var/data/uploads`.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run CTFd on Fly.io

- **Pay for CPU and memory while people play.** Between contests the Machine stops and only storage is billed. Challenges, players and scores stay on the Volume.
- **Flags and player accounts are on a Volume encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.
- **One guesser doesn't lock everyone out.** CTFd limits sign-in tries by network address, and the template gives it the visitor's address.

## Questions

### Can it handle a large event?

Not as set up. Point `DATABASE_URL` and `REDIS_URL` at a MySQL and a Redis server of your own before you build the contest: the new database starts empty, with the setup page open again.

### Can I restore a CTFd export?

Not here. Admin Panel > Config > Import & Export makes a full export, but CTFd refuses to import one into SQLite. Use the files from step 5.

### How is this different from hosted CTFd?

The company behind CTFd sells hosting that also runs challenge servers and sends email. Here, themes and plugins need your own image built from CTFd's.

### How do I reset a lost password?

An admin can set a new one for any player. Reset emails need a mail server, under Admin Panel > Config > Email Notifications. For a lost admin password, run `fly secrets set PRESET_ADMIN_NAME=<name> PRESET_ADMIN_EMAIL=<the admin's email> PRESET_ADMIN_PASSWORD=<new password>` and sign in with them. Then set a new password under Admin Panel > Users, and unset the secrets.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. CTFd has no address setting to change.

## Links

- [CTFd website](https://ctfd.io)
- [CTFd source on GitHub](https://github.com/CTFd/CTFd)
- [CTFd docs](https://docs.ctfd.io)
- [Getting started tutorial](https://docs.ctfd.io/tutorials/getting-started/)
- [Update CTFd](https://docs.ctfd.io/docs/deployment/updating)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
