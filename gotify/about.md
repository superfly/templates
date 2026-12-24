Gotify is a server for push notifications that you run yourself. Your scripts and services send it messages over HTTP, and they show up in its Android app and on its web page, where they stay until you delete them. It is open source under the MIT license.

## What you can do with Gotify

- Send a message from a cron job or a deploy script with one `curl` line.
- Give each sender its own token and message list, and delete one without touching the rest.
- Choose per message whether the phone stays quiet, makes a sound or vibrates.
- Let an AI agent send you a message when it finishes, through the built-in MCP endpoint.

## Hosting Gotify on Fly.io

Gotify is one Go program that keeps users, tokens and messages in a SQLite database. The Android app holds a WebSocket open to the server and gets each message over it, without Google's push service.

This template runs Gotify on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. An open WebSocket counts as use, so the Machine runs, and is billed, while a phone or a browser tab is connected.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. Nobody can sign up: the admin adds people under Users, and each person sees only messages from their own applications.
2. Under Apps, create an application and set its default priority to 5. Copy the token, which Gotify shows once.
3. Send a test: `curl "https://<app>.fly.dev/message?token=<token>" -F "message=Backup done"`.
4. Sign in to the Android app with your app's address, and turn off battery optimization for Gotify, or Android can stop it.
5. A new version can change the database. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For your own copy, stay signed in to Gotify in a browser tab so the Machine runs. In `fly ssh console`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /app/data/gotify.db ".backup /tmp/gotify.db"`. Copy it off with `fly ssh sftp get /tmp/gotify.db`.

## Why run Gotify on Fly.io

- **WebSockets work as they are.** Gotify's docs list nginx and Apache settings that let its WebSocket through. Fly.io's proxy passes it with no setup.
- **A server that only collects messages costs little.** With no phone or tab connected, the Machine stops, and you pay for its disk. The next message starts it.
- **Your message history is on an encrypted disk.** Alerts name servers and errors, and the Volume that holds them is encrypted at rest.

## Questions

### Why does my phone show no notification?

A new application's default priority is 0, and the Android app shows no notification for that. Raise it under Apps. Priority 1 to 3 shows an icon, 4 to 7 adds a sound, and 8 to 10 also vibrates.

### Is there an iPhone app?

Gotify has no official one. The Android app stays connected in the background, and an iPhone needs Apple's push service for that. iGotify, a separate project, has an iPhone app, but it needs a second server that this template doesn't run.

### Do I lose messages while my phone is offline?

No. Gotify stores each message even with no phone connected, and the Android app fetches the ones it missed when it reconnects.

### How do I reset a lost admin password?

Load Gotify's page to start the Machine, which stops again within minutes if nobody is signed in. In `fly ssh console`, run `cd /app && ./gotify-app user set-password admin` and type a new one. Then run `fly apps restart <app>`, because Gotify's docs warn against changing users under a running server.

## Links

- [Gotify website](https://gotify.net)
- [Gotify source on GitHub](https://github.com/gotify/server)
- [Gotify docs](https://gotify.net/docs/)
- [Gotify for Android](https://github.com/gotify/android)
- [Message priorities](https://gotify.net/docs/priority)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
