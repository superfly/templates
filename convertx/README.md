# ConvertX

[ConvertX](https://github.com/C4illin/ConvertX) converts files in your browser between more than 1,000 formats: images, documents, audio, video, ebooks and 3D models. It runs FFmpeg, ImageMagick, LibreOffice, Pandoc, Calibre and others for you. This template runs the official image, v0.20.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next visit.
- **One volume:** 3 GB at `/app/data`, for the SQLite database, the uploads and the results. ConvertX deletes files older than 24 hours. Destroying the app deletes the volume.
- **One generated secret:** `JWT_SECRET`, which signs the sign-in cookies, so you stay signed in across restarts.

## Monthly cost

At most $4.14 in Ashburn (`iad`): $3.69 for the Machine if it runs all month, and $0.45 for the volume. A stopped Machine costs nothing, so light use costs well under that. Outbound data is extra.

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
