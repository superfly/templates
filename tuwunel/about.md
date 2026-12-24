Tuwunel is a chat server for Matrix, an open network where people on different servers can share rooms. You and the people you invite get accounts on it and chat in Element or another Matrix app. It is an open source alternative to Synapse, under the Apache 2.0 license, but can't import a Synapse server's data.

## What you can do with Tuwunel

- Give a family or a team its own chat, where only people with a token can sign up.
- Join rooms and message people on other Matrix servers.
- Send private messages that the apps encrypt end to end.
- Connect Discord, Telegram or Slack through a bridge you run separately.

## Hosting Tuwunel on Fly.io

Tuwunel is one process with its database, RocksDB, built in. Uploaded files go beside the database. Its server name is part of every account, as in `@you:<app>.fly.dev`, and can't change later. Element's newer calls need a separate LiveKit server.

This template runs Tuwunel on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and media. The launch sets the server name to `<app>.fly.dev` and generates the sign-up token.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. To use your own domain, set it up first, as described under Questions.
2. On a computer, open [Element](https://app.element.io/#/register), choose Create account, change the homeserver to `<app>.fly.dev`, or your domain, and enter the token that the launch showed. The first account becomes the admin and joins the admin room. Element's phone app can sign in, but not sign up.
3. Invite each person with a token that works once: send `!admin token issue --once` in the admin room. The launch token has no limit.
4. Tuwunel refuses uploads when the Volume is nearly full. For more room, run `fly volumes extend <volume id> -s <GB>`; `fly volumes list` shows the ID. `!admin media delete-range 30d --older-than` deletes files from other servers older than 30 days.
5. Before an update, run `fly volumes snapshots create <volume id>` and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Tuwunel on Fly.io

- **Other servers can find it from the first deploy.** Matrix servers find each other over HTTPS, and the app's address has it.
- **Messages keep arriving.** The Machine stays on, so other servers can reach yours while your apps are closed.
- **Chat history is on a Volume encrypted at rest,** rooms without end-to-end encryption included.

## Questions

### Can I use my own domain?

Yes, before anyone signs up: accounts don't move. Run `fly certs add <domain>` and point its DNS at the app. In `fly.toml`, set `TUWUNEL_SERVER_NAME` to the domain, `TUWUNEL_WELL_KNOWN__CLIENT` to `https://<domain>`, `TUWUNEL_WELL_KNOWN__SERVER` to `<domain>:443` and `TUWUNEL_DATABASE_PATH` to `/var/lib/tuwunel/chat`, then deploy. Without the new folder, Tuwunel won't start.

### Can the server's owner read messages?

Not in encrypted rooms, where only the members' apps can decrypt them. The server sees each room's name, members and message times. Without encryption, it stores the text.

### Who can contact the people on my server?

Anyone on another Matrix server can invite them to a chat. For a closed server, set `TUWUNEL_FEDERATION__ENABLE = "false"` in `fly.toml` and deploy, ideally from the start: the project advises against turning federation off later.

### What if someone forgets their password?

In the admin room, send `!admin users reset-password <name>`. For your own, add `TUWUNEL_ADMIN__EXECUTE = '["users reset-password <name> <new password>"]'` under `[env]` in `fly.toml`, deploy, sign in, then remove the line and deploy again. Tuwunel logs that password, so change it in Element.

### How do I back it up?

The image has no shell, so Volume snapshots are the backup. Fly.io takes one every day and keeps it for 5 days. `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. After you restore one, send `!admin users clear-one-time-keys` in the admin room, or some messages may not decrypt.

## Links

- [Tuwunel docs](https://matrix-construct.github.io/tuwunel/)
- [Tuwunel source on GitHub](https://github.com/matrix-construct/tuwunel)
- [Backup and recovery](https://matrix-construct.github.io/tuwunel/backups.html)
- [Use a root domain in user IDs](https://matrix-construct.github.io/tuwunel/deploying/root-domain-delegation.html)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
