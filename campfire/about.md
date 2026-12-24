Campfire is group chat you host yourself, made by 37signals, the company behind Basecamp. Teams talk in rooms and direct messages. One Campfire serves one team, and it is open source under the MIT license.

## What you can do with Campfire

- Open a room to everyone, keep one for the people you pick, or message someone directly.
- Share files with previews, and find old messages with search.
- Bring your history along: an admin can import a Slack export, or a Discord export made with DiscordChatExporter.
- Let a script post to a room over HTTP, or add a bot that answers when someone mentions it.
- Add your own logo, emoji and CSS.

## Hosting Campfire on Fly.io

Campfire comes as one container that holds the web app, its background jobs and a small Redis. It keeps messages in a SQLite database and uploads in a folder, so it needs a disk that lasts. 37signals says 1 CPU core and 512 MB of memory are enough for "a modest number of people" at once.

This template runs Campfire on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the files. It also passes each visitor's real address to Campfire, so sign-in limits and bans apply to one address, not to everyone.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can.
2. Copy the join link from the account settings and send it to your team.
3. To turn on push notifications, open `fly ssh console` and run `cd /rails && script/admin/generate-secrets`. Set the two VAPID keys it prints with `fly secrets set VAPID_PUBLIC_KEY=<key> VAPID_PRIVATE_KEY=<key>`. Leave out the new `SECRET_KEY_BASE`, which would sign everyone out.
4. To let people reset their own passwords, set `SMTP_ADDRESS`, `SMTP_USERNAME`, `SMTP_PASSWORD` and `MAILER_FROM_ADDRESS` with `fly secrets set`.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it, because a new version changes the database when it starts. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, run `/rails/script/admin/prepare-backup` in `fly ssh console`. Then run `fly ssh sftp get /rails/storage/backups/production.sqlite3` and `fly ssh sftp get -R /rails/storage/files`.

## Why run Campfire on Fly.io

- **Messages arrive live.** Campfire sends them over WebSockets, which Fly Proxy passes through and doesn't close when a room goes quiet.
- **SQLite gets a local disk.** The Volume is on an NVMe drive in the same server as the Machine.
- **Your team's chat is encrypted at rest.** Messages and uploads are both on that Volume.

## Questions

### Who can join my Campfire?

Anyone with the join link can create an account and read every open room. Every member can see the link, so if it gets out, an admin can make a new one in the account settings and remove people. A ban does more: it deletes the person's messages and blocks everyone on their network.

### What if someone forgets their password and email is off?

An admin can copy a sign-in link from that person's profile. It works for 4 hours and doesn't change the password. To set a new one, for them or for a locked-out admin, run `/rails/script/admin/reset-password <email> "<new password>"` in `fly ssh console`.

### Does Campfire work on a phone?

Yes, in the browser, or installed as a web app. On an iPhone, push notifications work only after you add Campfire to the Home Screen, and the server needs its VAPID keys first.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `BASE_URL` in `fly.toml` to the new address and deploy, because links in Campfire's emails use it.

## Links

- [Campfire website](https://once.com/campfire)
- [Campfire source on GitHub](https://github.com/basecamp/once-campfire)
- [Campfire configuration](https://github.com/basecamp/once-campfire/blob/main/docs/configuration.md)
- [Email setup](https://github.com/basecamp/once-campfire/blob/main/docs/email.md)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
