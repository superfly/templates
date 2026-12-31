# Navidrome

[Navidrome](https://www.navidrome.org) streams your own music collection. You listen in its web player or in any Subsonic app on your phone or desktop, such as Symfonium, Feishin or play:Sub. This template runs the official image, version 0.66.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next play.
- **One volume:** 10 GB at `/data`, for the database and cache, and your music in `/data/music`. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the music on it.
- **No secrets.** Navidrome makes its own keys on its first start.

## Monthly cost

At most $3.69 in Ashburn (`iad`): $2.19 for the Machine if it runs all month, and $1.50 for the 10 GB volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $1.54 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Each extra GB of music is $0.15. Streaming is outbound data, which is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the admin account. Until you do, anyone who opens the URL can. Navidrome has no setting that creates it.
2. Copy your music in. Navidrome has no upload page. You need [flyctl](https://docs.fly.io/flyctl/install). On your computer, go to the place that holds your music folder, and run this with the folder's name:

   ```sh
   fly ssh sftp put -R <folder> /data/music/<folder> -a <app>
   ```

   It makes `/data/music` if it isn't there. It refuses a folder that is already on the volume, so give new music a folder of its own.
3. In Navidrome, open the **Activity** panel (top right) and start a **Quick** scan. Your albums appear in a few seconds.
4. In a Subsonic app, the server is `https://<app>.fly.dev`, with the same user and password.

## Known limits

- **No upload in the browser.** Music goes in through `fly ssh sftp`.
- **`/data/music` doesn't exist at first.** Navidrome logs a scan error until you copy music in. After you add files, start a scan by hand.
- **256 MB is the size.** It served 10 clients streaming a 4.8 MB song for a minute, 593 streams and none failed, with 145 MB free.
- **The first play after a quiet spell waits a few seconds,** while the Machine starts.
- **One Machine only.** The data is in SQLite on one volume.
- **The volume holds the music.** To store more, extend it: `fly volumes extend <volume id> -s <GB> -a <app>`.
- Not tested: transcoding and the phone apps.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open Navidrome so the Machine runs, then run `fly ssh console -C "/app/navidrome backup create -d /data/backups"` and `fly ssh sftp get -R /data/backups`. This leaves out the music, so keep your own copy of the files. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Copy a large collection:** keep Navidrome open in a browser tab until the copy ends, because a copy alone doesn't keep the Machine running. After the first copy, run `fly apps restart <app>`. Navidrome then scans the folder, and finds later copies by itself.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Scans and scrobbles:** Navidrome scans the music folder each time it starts and watches it while it runs. Unsent scrobbles wait in the database. A scan or backup that you schedule runs only if the Machine is up at that time.
- **ListenBrainz and Last.fm:** each person adds their own ListenBrainz token under **Personal** settings. Last.fm needs your own API key and secret first, set with `fly secrets set` as `ND_LASTFM_APIKEY` and `ND_LASTFM_SECRET`.
- **Share links:** every user can make them, and they last a year by default. To stop sharing, set `ND_ENABLESHARING = "false"` under `[env]` in `fly.toml` and deploy.
- **A lost admin password:** open Navidrome so the Machine starts. In `fly ssh console`, run `/app/navidrome user edit --user <name> --set-password` and type a new password twice. If sign-in fails, wait a minute: all visitors share 5 tries in 20 seconds.

## Troubleshooting

- **No albums after you copy music.** Start a scan from the **Activity** panel. Check that the files are under `/data/music`.
- **The log says `stat /data/music: no such file or directory`.** The folder doesn't exist yet. Copy your music in, then scan.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 21 s |

The first admin was made, a second one was refused, and a wrong password was refused. Two folders copied one after the other with `fly ssh sftp put -R` showed up after a scan. A song and the admin survived a restart and a redeploy. An app on 0.65.0 upgraded to 0.66.0 with one deploy, and kept its admin, song, star, rating and playlist.

The logo is [`ui/public/android-chrome-512x512.png`](https://github.com/navidrome/navidrome/blob/c7544f024686bbcd2f58d0dcd9a821e521a7ffe9/ui/public/android-chrome-512x512.png) from the Navidrome repo.
