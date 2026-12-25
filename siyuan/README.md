# SiYuan

[SiYuan](https://b3log.org/siyuan/en/) is a note app built from blocks: each paragraph, heading or list item can be linked, embedded elsewhere or found with a query. It also has databases, flashcards and daily notes. This template runs the official image, version 3.9.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/siyuan/workspace`, for the notes, attachments and SiYuan's own settings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One secret:** `SIYUAN_ACCESS_AUTH_CODE`, the access code that opens the notes. The launch makes one for you if you leave it empty.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Save the access code from the launch.
2. Open the app's URL and enter the code. There are no accounts: the code is the only sign-in.

## Known limits

- **One user.** Whoever has the access code has every note.
- **The access code comes from the secret.** SiYuan reads it at each start, so a code changed in SiYuan's settings comes back to the secret's value after a restart. To change it, run `fly secrets set SIYUAN_ACCESS_AUTH_CODE=<new code> -a <app>`.
- **Paid features stay paid.** Sync through SiYuan's cloud and some other features need a SiYuan subscription. The app runs without one.
- **512 MB is the size.** 10 searches at a time for a minute held at 512 MB with 350 MB free. Version 3.9.0 also held at 256 MB, with 108 MB free. 512 MB leaves room for large notebooks, imports and image text recognition, which the test didn't load.
- **Daily notes use UTC.** The image's own default is Asia/Shanghai. Set your zone with `TZ` in `[env]`, such as `TZ = "America/New_York"`, and deploy.
- **One Machine only.** The notes are on one volume.
- Not tested: sync and an import.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** choose Settings > App > Data > Export Data. It downloads a ZIP of your notes and attachments, not your settings or edit history, and needs free space on the volume for about two more copies of your notes. Import Data on the same page reads it back.
- **A lost access code:** run `fly ssh console -C "printenv SIYUAN_ACCESS_AUTH_CODE"`.
- **Import Markdown:** pack the notes in a ZIP with their images, open a notebook's menu, and choose Import > Markdown .zip. A browser can't import a loose file or folder.
- **The desktop app:** choose Workspaces > Connect to remote kernel and enter the app's URL. Its version must match the server's exactly. The phone apps can't connect.
- **AI apps over MCP** need SiYuan's API token, which opens the whole workspace, or the OAuth sign-in that you turn on in the settings.
- **No PDF or Word export in a browser.** The desktop app has both.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Update the URL in any desktop or MCP app that you connected.

## Troubleshooting

- **The Machine stops at start with a message about the access code.** SiYuan refuses to start in a container without one. Set it: `fly secrets set SIYUAN_ACCESS_AUTH_CODE=<code> -a <app>`.
- **The notes are gone after a deploy.** The volume isn't mounted at `/siyuan/workspace`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 48 s |

The access code from the launch opened SiYuan and a wrong one was refused. A notebook, a note and an attachment survived a restart, a redeploy and an upgrade from 3.9.0.

The logo is [`app/stage/icon.svg`](https://github.com/siyuan-note/siyuan/blob/b490d02338e40b2e3b48f92120b0db8f63d99c82/app/stage/icon.svg) from the SiYuan repo, without its generator comment.
