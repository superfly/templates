SiYuan is a note app for building a personal knowledge base. Every paragraph, heading and list item is a block that you can link to, embed in another note or find with a query. It is open source under the AGPL-3.0, and suits one person who wants the same notes in every browser.

## What you can do with SiYuan

- Link blocks to each other, and see every note that links back.
- Keep a reading list or a project in a database, and view it as a table, calendar, kanban board, gallery or chart.
- Turn notes into flashcards, and review them on a spaced schedule.
- Start each day with a daily note that opens from your own template.
- Let an AI app search and edit your notes over MCP. It needs SiYuan's API token, which opens the whole workspace, or the OAuth sign-in you turn on in the settings.

## Hosting SiYuan on Fly.io

SiYuan is one process that keeps everything in one workspace folder: the notes as JSON files, attachments, edit history and settings. There are no accounts: one access code opens the whole workspace. In a browser, SiYuan can't export notes as PDF or Word files.

This template runs SiYuan on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the workspace. The launch generates the access code as a secret.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Save the access code from the launch, then enter it at the app's URL. If you lose it, `fly ssh console -C "printenv SIYUAN_ACCESS_AUTH_CODE"` prints it.
2. To change the code, run `fly secrets set SIYUAN_ACCESS_AUTH_CODE=<new code>`. A change in SiYuan's own settings lasts only until the next start.
3. Daily notes are dated in UTC. For your own time zone, set `TZ` under `[env]` in `fly.toml`, such as `TZ = "America/New_York"`, and run `fly deploy`.
4. To back up, choose Settings > App > Data > Export Data. It downloads a ZIP of your notes and attachments, not your settings or edit history, and needs free space on the Volume for about two more copies of your notes. Import Data on the same page reads it back. The Volume's daily snapshots, kept for 5 days, are a second copy.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run SiYuan on Fly.io

- **One copy of your notes, open anywhere.** Every browser opens the same workspace on the same Volume, so a second computer doesn't need SiYuan's paid sync.
- **Encryption under plain files.** SiYuan saves regular notes as readable files, and the Volume that holds them is encrypted at rest.

## Questions

### Can a team share one SiYuan?

Not well. Everyone with the access code controls every note, and SiYuan has no live co-editing. Run one for each person.

### Do the desktop and phone apps connect to a self-hosted SiYuan?

SiYuan's guide says the desktop app does, over HTTPS and only if its version matches the server's exactly: choose Workspaces > Connect to remote kernel and enter the app's URL. The phone apps can't connect to a server, so open the URL in your phone's browser.

### Is SiYuan free?

Yes, and it needs no SiYuan account. SiYuan charges only for extras, such as syncing copies of your notes between devices, even to your own S3 or WebDAV storage. Fly.io bills the Machine and the Volume.

### Can I import Markdown notes?

Yes. Pack them in a ZIP with their images, open a notebook's menu, and choose Import > Markdown .zip. A browser can't import a loose file or folder.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. SiYuan has no address setting to change, but update the URL in any desktop or MCP app you connected.

## Links

- [SiYuan website](https://b3log.org/siyuan/en/)
- [SiYuan source on GitHub](https://github.com/siyuan-note/siyuan)
- [SiYuan pricing](https://b3log.org/siyuan/en/pricing.html)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Volume snapshots](https://docs.fly.io/volumes/snapshots)
