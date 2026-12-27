# Jellyfin

[Jellyfin](https://jellyfin.org) is a free media server for your own films, series and music. It adds posters and descriptions, keeps each person's place, and plays in the browser and in apps for phones and TVs. This template runs the official image, version 12.4.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB, always on.
- **One volume:** 10 GB at `/config`. It holds the settings, the database, the artwork, the cache and your media, in `/config/media`. Destroying the app destroys the volume and the media on it.
- **No secrets.** You choose the admin password in the setup guide.

## Monthly cost

About $8.89 in Ashburn (`iad`): $7.39 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Streaming is outbound data, which is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and follow the setup guide. Until you finish it, anyone who opens the URL can make the admin account. After that, only an admin can add people. Choose **Next** on the media libraries page, because there are no files yet, and leave **Allow remote connections** on.
2. Install [flyctl](https://docs.fly.io/flyctl/install) and copy your files: `fly ssh sftp put -R ./media /config/media -a <app>`. Inside `media`, use a folder for each kind, such as `Movies`, `Shows` and `Music`. The remote folder must not exist yet.
3. Open **Dashboard > Libraries**, choose **Add Media Library**, pick the content type, and add its folder, such as `/config/media/Movies`.

## Files that play best

- **Direct play** sends the file as it is and needs almost no CPU. MP4 files with H.264 video and AAC sound play this way in nearly every browser, phone and TV. See [the formats that each app plays](https://jellyfin.org/docs/general/clients/codec-support).
- **Converting only the sound,** for example from AC3 to AAC, is light work.
- **Converting the video is slow on shared CPUs.** It starts fast, uses up the CPU's burst in under a minute, and then runs at about a third of playing speed. A short clip works, and a whole film stops to load. Convert such files on your own computer first, or use a larger Machine.

## Known limits

- **No upload in the browser.** Files come in with `fly ssh sftp` or a download inside the Machine.
- **An upload from far away is slow.** From California to Virginia it ran at less than 1 MB a second, so a 4 GB film takes hours. If the file has a download link, the Machine can get it by itself, and 59 MB took 3 seconds:

  ```
  fly ssh console -a <app> -C "curl -fL --create-dirs -o '/config/media/Movies/Film Name (2024)/Film Name (2024).mp4' '<link>'"
  ```

- **Media must be under `/config`.** That is the volume. Anything elsewhere is lost on the next deploy.
- **File names matter.** Give each film a folder such as `Movies/Film Name (2024)`, and each series one such as `Shows/Series Name/Season 01`. See the guides for [films](https://jellyfin.org/docs/general/server/media/movies) and [series](https://jellyfin.org/docs/general/server/media/shows).
- **Jellyfin sees every visitor as local,** because all of them arrive through Fly.io's proxy. Its limits for remote visitors, such as the internet streaming bitrate, don't apply. To use them, set **Known proxies** under **Dashboard > Networking** to `172.16.0.0/12` and restart the app.
- **A restart takes about 20 seconds,** and up to a minute right after a long conversion.
- **One Machine only.** The database is SQLite on one volume.
- **UDP port 7359** is open inside the Machine. Jellyfin's apps use it to find a server on a home network. It isn't public, so type the app's address in each app.
- Not tested: the phone and TV apps, live TV, plugins, a very large library, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/jellyfin/jellyfin/releases) first.
- **Back up:** **Dashboard > Backups** saves the settings and the database to `/config/data/backups`. Copy them off with `fly ssh sftp get -R /config/data/backups`, and the media with `fly ssh sftp get -R /config/media`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Add a film later:** `fly ssh sftp put -R "./Film Name (2024)" "/config/media/Movies/Film Name (2024)"`. Jellyfin lists it by itself in about a minute.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **More CPU:** change `size` and `memory` under `[[vm]]` in `fly.toml`, then run `fly deploy`.
- **Add a person:** **Dashboard > Users**. You choose the password and the libraries they see.

## Troubleshooting

- **A film stops to load again and again.** Jellyfin is converting the video. While it plays, **Dashboard** shows whether the session is a direct play or a transcode. See [Files that play best](#files-that-play-best).
- **An upload stopped halfway.** The last file is cut short, and the command refuses a folder that is already there. Delete that folder with `fly ssh console -a <app> -C "rm -r '/config/media/Movies/Film Name (2024)'"`, and copy it again.
- **You lost the admin password.** On the sign-in page, choose **Forgot Password** and type the username. Read the PIN with `fly ssh console -a <app> -C "sh -c 'cat /config/passwordreset*.json'"` and enter it. The PIN, with its dashes, becomes the password, so change it after you sign in. This doesn't work while **Known proxies** is set.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 44 s |

The logo is [`icon-transparent.svg`](https://github.com/jellyfin/jellyfin-ux/blob/69a2b7b1237732a134dd501ff55b9404cf2d1601/branding/SVG/icon-transparent.svg) from the Jellyfin UX repository, under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
