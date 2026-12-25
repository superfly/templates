# Audiobookshelf

[Audiobookshelf](https://www.audiobookshelf.org) is a server for your audiobooks and podcasts. You listen in a browser or in its Android and iOS apps, and it keeps your place across devices. It downloads new podcast episodes on its own. This template runs the official image, version 2.39.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 10 GB at `/data`. It holds the database and settings (`/data/config`), covers and cache (`/data/metadata`), and your libraries, such as `/data/audiobooks` and `/data/podcasts`. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the books on it.
- **No secrets.** Audiobookshelf makes its own signing key on its first start.

## Monthly cost

About $5.19 in Ashburn (`iad`): $3.69 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Streaming is outbound data, which is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the root account. Until you do, anyone who opens the URL can. Audiobookshelf has no setting that creates it.
2. Under **Settings**, **Libraries**, add a library with a folder under `/data`, such as `/data/audiobooks` for books or `/data/podcasts` for podcasts.
3. Add books with **Upload** in the top bar, or search for a podcast and subscribe. In the phone app, the server address is `https://<app>.fly.dev`.

## Known limits

- **Libraries must be under `/data`.** Anything elsewhere is lost on the next deploy.
- **512 MB is the size.** It served 10 clients downloading a 4.8 MB book for a minute, 589 downloads and none failed, with 354 MB free. 256 MB passed the same test with 100 MB free, but the test library held two books, and a scan of a big library needs more.
- **One Machine only.** The data is in SQLite on one volume.
- **40 wrong passwords in 10 minutes block every sign-in for 10 minutes.** The count is shared by all users, not kept per person or address, so one person guessing can lock everyone out for a while.
- **The volume holds the books.** To store more, extend it: `fly volumes extend <volume id> -s <GB> -a <app>`. Big libraries upload faster with `fly ssh sftp shell -a <app>` than through the browser.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: the phone apps, podcast downloads, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** turn on automatic backups under **Settings > Backups**, because they are off at first. They hold users, progress, book details and covers, but not your audio. Copy them off with `fly ssh sftp get -R /data/metadata/backups`, and the books with `fly ssh sftp get -R /data/audiobooks`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Copy a large collection:** use one folder for each author, and run `fly ssh sftp put -R <folder> /data/audiobooks` before that folder exists on the Volume. Then add a library with the folder `/data/audiobooks` and scan it.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Keep the root password safe.** No admin can reset it, and a lost one means editing the database.
- **Who can upload:** normal users can listen and download, and only admins can upload until you allow others. A share link or an open RSS feed works for anyone who has the link.

## Troubleshooting

- **A library shows no books.** The folder isn't under `/data`, or the files are still being scanned. Open the library's menu and choose **Scan**.
- **Sign-in fails for everyone, even with the right password.** There were 40 wrong passwords in the last 10 minutes, from anyone. Wait 10 minutes and sign in again.
- **Books are gone after a deploy.** They were in a folder outside the volume. Keep every library under `/data`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | `iad` | 46 s |

The first visitor's account became root, a second attempt to set up the server was refused, and a wrong password was refused. A book made on the volume and a book uploaded in the browser showed up in the library, and both survived a restart and a redeploy.

The logo is [`client/static/icon.svg`](https://github.com/advplyr/audiobookshelf/blob/1436f0cacc78f29dae9ec5e67373b53663f3adfc/client/static/icon.svg) from the Audiobookshelf repo.
