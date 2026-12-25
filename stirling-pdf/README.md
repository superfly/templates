# Stirling PDF

[Stirling PDF](https://www.stirlingpdf.com) is a PDF toolbox in your browser: merge, split, rotate, compress, convert, watermark, sign and redact PDFs, with no file sent to anyone else. This template runs the official `ultra-lite` image, version 3.6.2, on a private Machine that only your Fly.io organization can reach.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **No public address, no login and no volume.** You open it through a tunnel from your computer. Files are processed and then dropped; nothing is kept.

## Why it's private

Stirling PDF's login is part of its proprietary module, which needs a paid license past "internal trial, evaluation, or minimal use". The `ultra-lite` image is built without that module, so it is MIT-licensed, and it has no login. A tool with no login must not have a public address, so this one has none.

## Monthly cost

About $6.70 in Ashburn (`iad`), for the Machine. There is no volume.

## First sign-in

You need [flyctl](https://docs.fly.io/flyctl/install) on your computer.

1. Open the tunnel and leave it running: `fly proxy 8080 -a <app>`
2. Open `http://localhost:8080`. Stirling PDF takes about a minute to start after a deploy.

Anyone who can run `fly proxy` on your organization can use it.

## Known limits

- **Some tools are off in this image:** OCR, auto-rotate, PDF to CBR, PDF/UA, the accessibility report, form detection, replace and invert colors, and URL to PDF. The full images have them, but they also carry the proprietary module.
- **Uploads go through the tunnel,** at about 1 MB/s in the test (4 times slower than the same computer's upload to the internet). A 6.5 MB PDF took about 7 seconds.
- **1 GB is the size.** It served 3 people compressing and merging PDFs for a minute, 90 jobs and none failed, with 480 MB free. At 512 MB it did not finish starting in 10 minutes.
- **One small CPU.** Ten people at once used up its CPU share: jobs that take 1 second took 10 to 27 seconds and some timed out. For a group, use `size = "shared-cpu-2x"` in `fly.toml`.
- Not tested: an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Nothing to back up.** The server keeps no files. Files you open stay in your browser until you delete them from the PDF Library, so clean up on a shared computer.
- **Large files:** a big PDF can take many times its file size in memory, and the project's docs suggest 2 GB for this image. If big jobs fail, raise `memory` in `fly.toml` and deploy. Settings go under `[env]` in the same file.
- **The API** needs no key on this image. With the tunnel open, run `curl -F fileInput=@big.pdf -F optimizeLevel=5 -o small.pdf http://localhost:8080/api/v1/misc/compress-pdf`. The full list is at `/swagger-ui/index.html`. Apps in the same organization call it at `http://<app>.internal:8080`.
- **Conversions with gaps:** PDF to PDF/X is offered but fails, and Office files in Chinese, Japanese or Korean convert without the right fonts.
- **What leaves the server:** your browser asks Stirling's update service for new versions, which gets the version you run. The Timestamp PDF tool sends a hash of the PDF to a timestamp service such as DigiCert.

## Troubleshooting

- **`localhost:8080` doesn't answer.** Check that `fly proxy` still runs. After a deploy, wait a minute. If port 8080 is in use, run `fly proxy 18080:8080 -a <app>` and open `http://localhost:18080`.
- **Every job is slow.** The Machine used up its CPU share. Wait a few minutes, or use a bigger size.
- **The Machine never finishes starting.** It has less than 1 GB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | `iad` | 63 s |

Merge and compress worked through `fly proxy`, and merge worked again after a restart and after a redeploy. The app had no IP address, and the image's jar held no proprietary module.

The logo is [`app/core/src/main/resources/static/favicon.svg`](https://github.com/Stirling-Tools/Stirling-PDF/blob/504c5dcb0b158356baaacbe57f36be1817730341/app/core/src/main/resources/static/favicon.svg) from the Stirling PDF repo.
