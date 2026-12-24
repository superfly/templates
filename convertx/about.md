ConvertX is a file converter with a web page: you drop in files, pick a format and download the results. It handles more than 1,000 formats, across images, documents, ebooks, audio, video and 3D models. It suits files you don't want to give to a public converter site. It is open source under the AGPL-3.0 license.

## What you can do with ConvertX

- Turn a batch of HEIC photos into JPEG or PNG files.
- Make a PDF from a Word document or a Markdown file.
- Convert an EPUB ebook to MOBI or AZW3.
- Take the sound out of an MP4 video as an MP3.
- Turn a Word file, a spreadsheet or a PDF into Markdown.

## Hosting ConvertX on Fly.io

ConvertX is one web server that runs other programs for each job, such as FFmpeg, ImageMagick, LibreOffice, Pandoc and Calibre. One data folder holds a SQLite database with the accounts, the uploads and the results.

This template runs ConvertX on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/setup` on the app right away and create your account. Until you do, anyone who opens the URL can. Sign-up closes after that first account.
2. To add people, set `ACCOUNT_REGISTRATION` to `"true"` in `fly.toml` and run `fly deploy`. Anyone with the URL can now sign up at `/register`, so set it back to `"false"` and deploy again when they have. ConvertX has no page to list or remove accounts. Each account sees only its own files.
3. Keep the results page open during a long conversion. After several minutes without a request, Fly.io stops the Machine, even in the middle of a job, and ConvertX doesn't resume it. To convert with the page closed, set `auto_stop_machines` to `"off"` and deploy.
4. Only the accounts need a backup. Open the app so the Machine runs, and while nobody converts, copy the data folder with `fly ssh sftp get -R /app/data`.
5. To update, make that copy first. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run ConvertX on Fly.io

- **You pay for converting, not waiting.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The Volume is billed all the time.
- **Files sit on your own encrypted disk.** Uploads and results stay on a Volume encrypted at rest until ConvertX deletes them. A daily snapshot can keep a deleted file up to 5 days longer.

## Questions

### How big a file can I convert?

ConvertX sets no limit, but it holds each upload in memory, so a file larger than the Machine's memory crashes it. Raise `memory` in `fly.toml` well above your largest file and deploy. Files also need room on the Volume, which `fly volumes extend <volume id> -s <size in GB>` makes larger (`fly volumes list` shows the ID).

### When are my files deleted?

ConvertX deletes files older than 24 hours when it starts, then checks once a day while it runs. A stopped Machine deletes nothing until the next visit, so a file can stay longer. The Delete button on the results page removes a job's files at once. `AUTO_DELETE_EVERY_N_HOURS` in `[env]` changes the time.

### Do my files go to anyone else?

The converters run on your Machine, but one sends data out. When you turn a WAV or MP3 file, or a ZIP with audio or MP4 video in it, into Markdown, the MarkItDown tool sends the sound to Google to transcribe it.

### Does ConvertX have an API?

No official one.

### What if I forget my password?

ConvertX has no password reset. Set `ACCOUNT_REGISTRATION` to `"true"` in `fly.toml`, deploy, and make a new account at `/register` with another email address. Then set it back to `"false"` and deploy, because anyone can sign up until you do.

## Links

- [ConvertX source and docs on GitHub](https://github.com/C4illin/ConvertX)
- [ConvertX settings](https://github.com/C4illin/ConvertX#environment-variables)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
