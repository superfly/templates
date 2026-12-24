ntfy (said "notify") sends push notifications to your phone or browser from any script. One HTTP request to a topic, such as `/backups`, shows a message on each device subscribed to it. There are apps for Android and iPhone, and the server is open source under the Apache 2.0 and GPLv2 licenses.

## What you can do with ntfy

- Get a message when a backup or build ends, with one `curl` line in the script.
- Receive alerts from Uptime Kuma, Home Assistant and other tools.
- Mark a message urgent, or add buttons that open a link or call an API.
- Attach a log or camera image, or schedule a message for tomorrow.

## Hosting ntfy on Fly.io

ntfy is one Go program with two SQLite databases, one for users and tokens and one for recent messages. Android phones and browsers hold a connection open to it, so it has to keep running.

This template runs ntfy on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the databases and attachments. Anyone can load the web page, but nobody can send or read a message until you add a user.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. If there is no admin yet, run `ntfy user add --role=admin admin` in `fly ssh console` and choose a password.
2. In `fly ssh console`, give each script a user that can only send: `ntfy user add backup`, `ntfy access backup backups write-only`, then `ntfy token add backup`. A token can do whatever its user can, so keep the admin's out of scripts.
3. Send a test: `curl -H "Authorization: Bearer <token>" -d "Backup done" https://<app>.fly.dev/backups`.
4. In the phone app's settings, set your app's address as the default server and add the `admin` user. Then subscribe to `backups`. In a browser, messages show only while an ntfy tab is open.
5. A new version can change the databases. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. To copy users and tokens, run `apk add sqlite` and `sqlite3 /var/lib/ntfy/user.db ".backup /tmp/user.db"` in `fly ssh console`, then `fly ssh sftp get /tmp/user.db` on your computer.

## Why run ntfy on Fly.io

- **Alerts come from outside your own network.** When your home or office connection fails, ntfy still runs, so a monitor elsewhere can reach your phone.
- **Rate limits count the real sender.** ntfy limits requests per address, 60 at once and then one every 5 seconds. Fly.io passes each sender's address along and the template has ntfy read it, so one noisy server doesn't block the rest.
- **Messages and tokens are on an encrypted disk.** The Volume that holds them is encrypted at rest.

## Questions

### Do notifications work on an iPhone?

Yes, but add `NTFY_UPSTREAM_BASE_URL = "https://ntfy.sh"` under `[env]` in `fly.toml` and deploy, or they can arrive hours late. Only the project's own server, ntfy.sh, can wake the app through Apple. It gets a message ID and a hash of the topic's address, and the phone fetches the text from your server. The default server in the app must match your address exactly.

### What happens to messages while my phone is offline?

ntfy keeps each message for 12 hours, and the Android app fetches the ones it missed when it reconnects. Raise `NTFY_CACHE_DURATION` to keep them longer.

### Are attachments private?

Not fully. A file gets a random link, and anyone with the link can download it without signing in until it expires, after 3 hours by default.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change `NTFY_BASE_URL` in `fly.toml` and deploy, because attachment links and iPhone delivery depend on it.

## Links

- [ntfy website](https://ntfy.sh)
- [ntfy source on GitHub](https://github.com/binwiederhier/ntfy)
- [ntfy docs](https://docs.ntfy.sh)
- [Tools that work with ntfy](https://docs.ntfy.sh/integrations/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
