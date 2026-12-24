Audiobookshelf is an audiobook and podcast server that you host yourself. You add your own books and podcasts, listen in a browser or a phone app, and it keeps your place on every device. Each person gets their own account and progress. It is open source under the GPL-3.0 license.

## What you can do with Audiobookshelf

- Start a book on your laptop and continue from the same minute on your phone.
- Search for a podcast, subscribe, and set a schedule to download new episodes.
- Match a badly tagged book to an online source for its cover, author and series, and edit its chapters.
- Give your children an account that sees only one library or tag.
- Read EPUB, PDF and comic files in the browser.

## Hosting Audiobookshelf on Fly.io

Audiobookshelf is one Node.js server with a SQLite database, which must be on a local disk, not a network share. The server must be running to download podcasts on schedule.

This template runs Audiobookshelf on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the library, the database and the covers.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create the root account right away. Until you do, anyone who opens the URL can. Keep its password safe: an admin can reset other people's passwords, but not this one.
2. Add a library under Settings > Libraries with a folder under `/data`, such as `/data/audiobooks`. Files outside `/data` are lost at the next deploy.
3. Select Upload to add books. For a large collection, run `fly ssh sftp put -R <folder> /data/audiobooks/<folder>`, where the second folder is a new one.
4. For more room, run `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID). A Volume can grow but not shrink.
5. Turn on automatic backups under Settings > Backups, because they are off at first. They hold users, progress, book details and covers, but not your audio. Copy them off with `fly ssh sftp get -R /data/metadata/backups`, and the books with `fly ssh sftp get -R /data/audiobooks`.
6. Before an update, run `fly volumes snapshots create <volume id>` and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Audiobookshelf on Fly.io

- **Your phone reaches it away from home.** The app has an HTTPS address, so there is no router port to open.
- **Podcasts arrive when nobody is listening.** The Machine stays on, so the download schedule runs.
- **Listening history sits on an encrypted disk.** Accounts, progress and books are on a Volume encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days, so keep your own copy.

## Questions

### Are there Audiobookshelf apps for Android and iPhone?

Yes, and both are beta versions. The Android app is on Google Play. The iPhone app comes through Apple's TestFlight, which limits the number of testers and may be full. The web app works on an iPhone too, but not offline. Other developers also make apps for Audiobookshelf.

### Who can sign in and upload?

Only people you give an account to, because there is no sign-up page. Normal users can listen and download, and only admins can upload until you allow others. Sign-in through OpenID Connect works once you set it up. A share link or an open RSS feed works for anyone who has the link, with no account.

### Why does sign-in fail for everyone, even with the right password?

Audiobookshelf counts wrong passwords for the whole server, not for each person. After 40 in 10 minutes it refuses every password, so wait 10 minutes and try again.

### Does streaming cost extra?

Audiobookshelf itself is free. Fly.io bills the Machine, the Volume and the data that streams and downloads send out. Data that you upload is free.

## Links

- [Audiobookshelf website](https://www.audiobookshelf.org)
- [Audiobookshelf source on GitHub](https://github.com/advplyr/audiobookshelf)
- [Audiobookshelf docs](https://audiobookshelf.org/docs/)
- [Audiobookshelf backups](https://audiobookshelf.org/docs/documentation/server-management/backups)
- [The phone app betas](https://audiobookshelf.org/docs/faq/app-beta)
- [Resize a Volume on Fly.io](https://docs.fly.io/volumes/volume-manage)
