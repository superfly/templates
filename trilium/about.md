Trilium Notes is a personal knowledge base for one person: notes in a tree, as deep as you like, with links between them. One note can sit in several places at once. This is the TriliumNext version, the community project that carries on the original Trilium. It is open source under the AGPL-3.0 license.

## What you can do with Trilium Notes

- Write rich text, code, diagrams, drawings and mind maps in one tree.
- Show notes as a table, a board, a calendar or a map.
- Sync the desktop app with your server, and keep writing offline.
- Clip web pages into your notes from Chrome or Firefox.
- Publish a note, or a whole branch, as read-only web pages.

## Hosting Trilium Notes on Fly.io

Trilium is a Node.js server. It keeps notes, images and attachments in one SQLite file, in a data folder that also holds its own backups. It has one user and one password, with no accounts for other people.

This template runs Trilium Notes on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder.

For use in a browser only, the template can instead use a Linux VM that sleeps between uses and keeps its disk, which Fly.io calls a Sprite. Only admins of your Fly.io organization can open it, after a Fly.io sign-in. That sign-in also stops the desktop app and the web clipper, so pick the Machine for those.

## After you deploy

If you launched a Machine from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app right away, choose New knowledge base and set a long password. Until you do, anyone who opens the address can.
2. If your notes are already in the desktop app, do this in place of step 1: set a password there under Options > Password & Auth, then go to Options > Sync, enter the app's address and select Test now. Your notes and password go to the server. Without a password, anyone who opens the address can set one and read your notes.
3. Turn on two-factor sign-in under Options > Password & Auth.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. An older Trilium can't read an updated database.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. Update your desktop apps at the same time, because sync needs matching versions.
6. For your own copy, press Backup now under Options > Backup and download the file from the list. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.

## Why run Trilium Notes on Fly.io

- **Sync needs a server that's on.** Your laptop and your work computer each sync with the Machine, even when the other is off.
- **Protected notes get a second layer.** Trilium encrypts them with your password, and the Volume under all your notes is encrypted at rest.
- **HTTPS from the first deploy.** Trilium's server speaks plain HTTP by default, and here Fly.io puts HTTPS in front.

## Questions

### Why can't I sign in with the right password?

Ten wrong passwords in 15 minutes block sign-in, and new sync connections, for up to 15 minutes. Behind Fly.io's proxy everyone shares that limit, so a stranger can cause it. `fly apps restart <app>` clears it.

### Can I use Trilium on my phone?

Yes. The server has a mobile page for the phone's browser, which needs a connection.

### Can I import from Evernote, Notion or OneNote?

Yes. Trilium has importers for all three, and for Obsidian, Google Keep and Markdown files.

### I lost my password. How do I get back in?

In `fly ssh console`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /home/node/trilium-data/document.db`, and paste the four `UPDATE` lines from [Trilium's docs](https://docs.triliumnotes.org/user-guide/setup/server/auth/password-reset). Run `fly apps restart <app>`. The password is then `password`, so change it right away. Protected notes can't be recovered.

## Links

- [Trilium website](https://triliumnotes.org)
- [Trilium source on GitHub](https://github.com/TriliumNext/Trilium)
- [Trilium docs](https://docs.triliumnotes.org)
- [Set up sync](https://docs.triliumnotes.org/user-guide/setup/synchronization)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
- [Sprites](https://docs.fly.io/sprites)
