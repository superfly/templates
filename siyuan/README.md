# SiYuan

[SiYuan](https://b3log.org/siyuan/en/) is a note app built from blocks: each paragraph, heading or list item can be linked, embedded elsewhere or found with a query. It also has databases, flashcards and daily notes. This template runs the official image, version 3.9.0.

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
- **512 MB is the size.** 10 searches at a time for a minute held at 512 MB with 361 MB free, and at 256 MB with 108 MB free. 512 MB leaves room for large notebooks, imports and image text recognition, which the test didn't load.
- **Daily notes use UTC.** The image's own default is Asia/Shanghai. Set your zone with `TZ` in `[env]`, such as `TZ = "America/New_York"`, and deploy.
- **One Machine only.** The notes are on one volume.
- Not tested: sync, an import, and an upgrade.

## Troubleshooting

- **The Machine stops at start with a message about the access code.** SiYuan refuses to start in a container without one. Set it: `fly secrets set SIYUAN_ACCESS_AUTH_CODE=<code> -a <app>`.
- **The notes are gone after a deploy.** The volume isn't mounted at `/siyuan/workspace`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 54 s |

The access code from the launch opened SiYuan and a wrong one was refused. A notebook survived a restart and a redeploy. The test launched at 1 GB; `fly.toml` now asks for 512 MB, the size that held the load.

The logo is [`app/stage/icon.svg`](https://github.com/siyuan-note/siyuan/blob/b490d02338e40b2e3b48f92120b0db8f63d99c82/app/stage/icon.svg) from the SiYuan repo, without its generator comment.
