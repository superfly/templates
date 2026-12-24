Memos is a note-taking app for short notes, which land on a timeline like posts in a private feed. You write in Markdown, add tags or photos, and find a note again by search or by date. People use it as a journal, a work log or a small public microblog, for one person or a group. It is open source under the MIT license.

## What you can do with Memos

- Jot down a thought from your phone's browser, with no title or folder to pick.
- Keep a daily log, and look back through it on a calendar.
- Publish chosen notes as a public page, or send one private note as a link that expires.
- Write with others in a shared space.
- Let an AI assistant read and add notes through the built-in MCP server.

## Hosting Memos on Fly.io

Memos is a single Go program. It keeps notes and accounts in SQLite and uploads in a folder next to it, so it needs no database server.

This template runs Memos on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the notes and uploads. The launch sets the HTTPS address. You create the admin yourself.

For one person, the template can instead use a Linux VM that sleeps between uses and keeps its disk, which Fly.io calls a Sprite. Only admins of your Fly.io organization can open it, after a Fly.io sign-in, and the web clipper can't. To let the whole organization in, run `fly sprites config update <name> --url-auth sprite --private-access org_users`.

## After you deploy

If you launched a Machine from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create the admin account right away. Until you do, anyone who opens the address can.
2. Under Settings > System, turn on Disallow user registration and save. You can still add people under Settings > Member.
3. New notes are private. To hide public notes from visitors too, turn off Allow public access on the same page.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Memos can't go back to an older version.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.
6. For your own copy, use Settings > Export & Import. It gives a ZIP of one account's notes as Markdown, with the files. Fly.io also snapshots the whole Volume every day and keeps each snapshot for 5 days.

## Why run Memos on Fly.io

- **Public notes and shared links stay up.** The Machine doesn't sleep, so a link opens at any hour.
- **A private journal gets an encrypted disk.** The Volume is encrypted at rest.
- **A Sprite puts a second door in front.** Strangers meet the Fly.io sign-in before they reach Memos. Asleep, it costs only its stored data.

## Questions

### Can the admin read my private notes?

Yes. In Memos, an admin can open every note, private ones included. Join someone else's Memos only if you trust its admin.

### Why does Memos say "too many requests" when I sign in?

Ten wrong passwords for one account, or 30 across all accounts, block sign-in for up to 15 minutes. Behind Fly.io's proxy, visitors share the second limit, so a stranger can trigger either. `fly apps restart <app>` clears both.

### I lost the admin password. How do I get back in?

In `fly ssh console`, run `apk add sqlite apache2-utils`, then `H=$(htpasswd -nbB x '<new password>' | cut -d: -f2)`. Then run `sqlite3 /var/opt/memos/memos_prod.db "UPDATE user SET password_hash='$H' WHERE username='<username>'"`.

### Can I use my own domain?

Yes, on a Machine. Run `fly certs add <domain>`, point its DNS at the app, then set `MEMOS_INSTANCE_URL` in `fly.toml` and deploy, or copied links keep the old address.

## Links

- [Memos website](https://usememos.com)
- [Memos source on GitHub](https://github.com/usememos/memos)
- [Memos docs](https://usememos.com/docs)
- [Back up and restore Memos](https://usememos.com/docs/operations/backup-restore)
- [Memos web clipper](https://usememos.com/web-clipper)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
- [Sprites](https://docs.fly.io/sprites)
