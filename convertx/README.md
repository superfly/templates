# ConvertX

[ConvertX](https://github.com/C4illin/ConvertX) converts files in your browser between more than 1,000 formats: images, documents, audio, video, ebooks and 3D models. It runs FFmpeg, ImageMagick, LibreOffice, Pandoc, Calibre and others for you. This template runs the official image, v0.20.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 3 GB at `/app/data`, for the SQLite database, the uploads and the results. ConvertX deletes files older than 24 hours. Destroying the app deletes the volume.
- **One generated secret:** `JWT_SECRET`, which signs the sign-in cookies, so you stay signed in across restarts.

## Monthly cost

At most $4.14 in Ashburn (`iad`): $3.69 for the Machine if it runs all month, and $0.45 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $1.03 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)), so light use costs well under the full price. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/setup` right after the deploy and create your account. Until you do, anyone who opens the URL can. Sign-up closes after that first account.
2. Drop a file, choose the format to convert to, and download the result.

## Known limits

- **One account.** `ACCOUNT_REGISTRATION = "false"` keeps sign-up closed after the first account. To add people, set it to `"true"` in `fly.toml`, deploy, let them sign up, then set it back. ConvertX's own docs warn against leaving it on.
- **512 MB is the size for images and documents.** It served 10 clients uploading and converting images for a minute, 265 conversions and none failed, with 360 MB free. Long videos need more: set `memory = "1gb"` or more in `fly.toml`.
- **Big conversions are slow on one shared CPU,** above all video.
- **Files are deleted after 24 hours.** Set `AUTO_DELETE_EVERY_N_HOURS` in `[env]` to change that, or `0` to keep them.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: video, LibreOffice and ebook conversions, the time to wake a stopped Machine, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** only the accounts need it. Open the app so the Machine runs, and while nobody converts, run `fly ssh sftp get -R /app/data`.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Make the backup first.
- **Add people:** set `ACCOUNT_REGISTRATION` to `"true"` in `fly.toml` and deploy. Anyone with the URL can then sign up at `/register`, so set it back to `"false"` and deploy again when they have. ConvertX has no page to list or remove accounts.
- **A lost password:** ConvertX has no reset. Open sign-up the same way, make a new account with another email address, and close it again.
- **Long conversions:** keep the results page open. After several minutes without a request, Fly.io stops the Machine, even in the middle of a job, and ConvertX doesn't resume it. To convert with the page closed, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy.
- **Large files:** ConvertX holds each upload in memory, so a file larger than the Machine's memory crashes it. Raise `memory` in `fly.toml` well above your largest file and deploy. For more disk space, run `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID).
- **When files go:** ConvertX deletes files older than 24 hours when it starts, then checks once a day while it runs. A stopped Machine deletes nothing until the next visit, and a daily snapshot can keep a deleted file up to 5 days longer. The Delete button on the results page removes a job's files at once.
- **Audio to Markdown leaves the server.** When you turn a WAV or MP3 file, or a ZIP with audio or MP4 video in it, into Markdown, the MarkItDown tool sends the sound to Google to transcribe it.

## Troubleshooting

- **You can't sign in and the page keeps asking.** Open the app over `https`. ConvertX refuses sign-in cookies over plain HTTP.
- **`/setup` sends you to the sign-in page.** The first account exists already. Sign in with it.
- **A conversion never finishes.** The Machine ran out of memory, most often on video. Raise `memory` in `fly.toml` and deploy.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | `iad` | 75 s |

The first account was made at `/setup`, a second sign-up was refused, and a wrong password was refused. A PNG converted to JPG, and the result downloaded after a restart and after a redeploy, with the same sign-in.

The logo is [`public/favicon.svg`](https://github.com/C4illin/ConvertX/blob/d931f77df7dd7f17c71e85797382996fc9dda2e2/public/favicon.svg) from the ConvertX repo.
