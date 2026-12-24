Navidrome is a music server for the songs you own. You copy your music files to it, then play them in its web player or in any app that speaks the Subsonic protocol. Each person gets their own playlists, favorites and play counts. It is open source under the GPL-3.0 license.

## What you can do with Navidrome

- Play your FLAC collection on mobile data: Navidrome can convert songs to a smaller format as it streams.
- Choose from many Subsonic apps for Android, iPhone and desktop.
- Write a small rule file for a playlist that fills itself, such as songs you rated highly but haven't played this year.
- Choose which music libraries each person can open.
- Send an album or a playlist to a friend as a link that plays in a browser.

## Hosting Navidrome on Fly.io

Navidrome is one Go program with a SQLite database. It never writes to your music folder, so it has no upload page. It finds new files with a scan.

This template runs Navidrome on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the music and the database. The next visit or play starts it, so the first one waits a little.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can. Add other people under Settings > Users.
2. Copy your music with `fly ssh sftp put -R <folder> /data/music/<folder>`. The second folder must be a new one. Keep Navidrome open in a browser tab until the copy ends: a copy alone doesn't keep the Machine running.
3. After the first copy, run `fly apps restart <app>`. Navidrome then scans the folder, and finds later copies by itself.
4. For more room, run `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID). A Volume can grow but not shrink.
5. To back up, open Navidrome, then run `fly ssh console -C "/app/navidrome backup create -d /data/backups"` and `fly ssh sftp get -R /data/backups`. This leaves out the music, so keep your own copy of the files.
6. Before an update, run `fly volumes snapshots create <volume id>` and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Navidrome on Fly.io

- **Quiet hours cost only storage.** A stopped Machine isn't billed for CPU or memory, and the Volume always is.
- **Your phone reaches it anywhere.** Subsonic apps connect to the app's HTTPS address.
- **The library sits on an encrypted disk.** Music, accounts and play history are on a Volume encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Does Navidrome scan and scrobble while the Machine is stopped?

No, but it catches up. It scans the music folder each time it starts and watches the folder while it runs. Unsent scrobbles wait in the database for the next try. A scan or backup that you schedule runs only if the Machine is up at that time.

### How do I connect ListenBrainz or Last.fm?

For ListenBrainz, each person adds their own token under Personal settings. Last.fm needs your own API key and secret first, set with `fly secrets set` as `ND_LASTFM_APIKEY` and `ND_LASTFM_SECRET`.

### I lost the admin password. How do I reset it?

Open Navidrome so that its Machine starts. Run `fly ssh console`, then `/app/navidrome user edit --user <name> --set-password`, and type a new password twice. If sign-in fails, wait a minute: all visitors share 5 tries in 20 seconds.

### Can other people hear my music?

Only people with an account or a share link. Every user can make these links, which last a year by default. To stop sharing, set `ND_ENABLESHARING = "false"` under `[env]` in `fly.toml` and deploy.

## Links

- [Navidrome website](https://www.navidrome.org)
- [Navidrome source on GitHub](https://github.com/navidrome/navidrome)
- [Navidrome docs](https://www.navidrome.org/docs/)
- [Apps that work with Navidrome](https://www.navidrome.org/apps/)
- [Copy files with fly ssh sftp put](https://docs.fly.io/flyctl/cmd/fly_ssh_sftp_put)
- [Autostop on Fly.io](https://docs.fly.io/launch/autostop-autostart)
