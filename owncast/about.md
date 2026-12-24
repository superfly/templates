Owncast is a live video server with chat, for one channel that you run yourself. You stream to it from OBS or another broadcasting app, and people watch and chat on your own page. It is open source under the MIT license.

## What you can do with Owncast

- Stream a concert or a church service from OBS to a page with your logo.
- Let viewers chat without an account, and pick moderators who can hide messages and ban users.
- Put the video or the chat on your existing website with an embed.
- Tell viewers when you go live, through browser notifications or a Discord channel.
- Let people follow your channel from Mastodon, once you turn that on.

## Hosting Owncast on Fly.io

Owncast is one Go server that converts your video with ffmpeg while you stream. That work takes the CPU, while each viewer adds bandwidth. OBS sends its video over RTMP, a protocol that isn't HTTP, on port 1935. The settings, chat and users are in a SQLite database.

This template runs Owncast on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the live video. The launch adds a dedicated IPv4 address for RTMP, billed monthly.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Change both defaults right away. The admin password and the stream key start as `abc123`, which is in Owncast's public docs, so anyone could take over. Open `/admin`, sign in as `admin`, and change both under Configuration > Server Setup.
2. In OBS, open Settings > Stream and choose Custom. Set the server to `rtmp://<app>.fly.dev/live` and paste your new stream key.
3. Add your name, logo and Server URL under Configuration > General. Notifications stay off until the Server URL is set.
4. Owncast saves its database every hour while it runs. Copy the files off with `fly ssh sftp get -R /app/data/backup`. They leave out your logo, custom emoji and plugins.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. A deploy cuts off a live stream.

## Why run Owncast on Fly.io

- **OBS connects directly.** The dedicated IPv4 address takes RTMP on port 1935, and the page has HTTPS on the same host name.
- **Your home connection sends one stream.** The server sends it on to every viewer.
- **Stream keys sit on an encrypted disk.** Keys and chat history are on a Volume encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Does Owncast keep recordings of my streams?

No. It keeps only the last part of a stream for playback, and clears it soon after the stream ends. To keep a copy, record in OBS.

### How many people can watch?

That depends on bandwidth more than CPU. Each viewer gets a copy of the video, which Fly.io bills as outbound data. For a large audience, connect S3-compatible object storage under Server Setup, and viewers load the video from there. You can't add a second Machine to share the load.

### Is the stream from OBS encrypted?

No. RTMP sends the video and the stream key as plain text. Use this key nowhere else, and replace it if someone else could have it. The web pages use HTTPS.

### Can I make my stream private?

Not with Owncast's own settings: anyone with the address can watch. A sign-in needs an authentication plugin. For the chat alone, you can require authentication under Configuration > Chat.

### I lost the admin password. How do I reset it?

When you aren't live, run `fly ssh console`, then `cd /app && ./owncast -adminpassword '<new password>'`. It saves the password, then stops with an "address already in use" error, as expected. Run `fly apps restart <app>` to make the new password work.

## Links

- [Owncast website](https://owncast.online)
- [Owncast source on GitHub](https://github.com/owncast/owncast)
- [Owncast docs](https://owncast.online/docs/)
- [Object storage for Owncast](https://owncast.online/docs/storage/)
- [Services and dedicated IPv4 on Fly.io](https://docs.fly.io/networking/services)
