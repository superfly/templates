# PeerTube

[PeerTube](https://joinpeertube.org) is a video site that you run yourself. You upload videos, make channels and playlists, and share them with a link or an embedded player. Your site can follow other PeerTube sites, and people on Mastodon can follow your channels. This template runs the official image, version 9.0.1, with Postgres for its data and Valkey for its job queue.

## What it creates

- **One Machine:** `shared-cpu-8x` with 2 GB, always on. It runs three containers: PeerTube, Postgres for users, channels, comments and video details, and Valkey for the queue.
- **One volume:** 10 GB at `/data`, for the videos, images, settings, database and queue. It grows by 10 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Generated secrets:** the admin's password, the database password, and `PEERTUBE_SECRET`, which signs and encrypts what PeerTube keeps private. Six more secrets, `PEERTUBE_SMTP_*`, wait for your mail server.

It asks for your email. Nobody else can sign up until you open sign-up in **Administration**, then **Settings**, then **General**. Valkey listens on `127.0.0.1` only. Other apps in your organization can reach Postgres over the private network, and it refuses them without the password.

## Monthly cost

About $19.05 in Ashburn (`iad`): $17.55 for the Machine and $1.50 for the volume. Each 10 GB that the volume grows adds $1.50. Outbound data is extra, and each view of a video sends some. When several people watch the same video, their browsers pass parts of it to each other, so the server sends less. The site types **Private** and **Institutional** turn that off.

## First sign-in

1. Open `https://<app>.fly.dev/login` and sign in as `root` with the password from the launch.
2. Answer the questions about your site. **Community-based** lets people ask for an account, and you approve each one. PeerTube may ask for your password again to install its live chat plugin. You can change everything later in **Settings**, except live video, which this template keeps off.
3. In your account's settings, change the password. PeerTube writes the first one to the app's log.
4. Before the first video, decide on the address. See "Your own domain" below.
5. Choose **Publish** and upload a video.

## Email

Password resets, notifications and the contact form need a mail server. This command connects yours and restarts the site:

```sh
fly secrets set -a <app> PEERTUBE_SMTP_HOSTNAME=smtp.example.com PEERTUBE_SMTP_USERNAME=<user name> PEERTUBE_SMTP_PASSWORD=<password> PEERTUBE_SMTP_FROM=videos@example.com
```

It uses port 465. For port 587, add `PEERTUBE_SMTP_PORT=587 PEERTUBE_SMTP_TLS=false`.

## Known limits

- **Long videos take time to convert.** A 10-second clip was ready 24 s after the upload. A 15-minute film was ready after 23 minutes in one test and 33 in another. The CPU sets the speed: shared CPUs run at full speed for a short time and then slow down.
- **If you publish many long videos,** set `size = "performance-1x"` under `[[vm]]` in `fly.toml` and deploy. Its CPU doesn't slow down, and the same film took 16 minutes. That Machine costs $33.00 a month instead of $17.55.
- **Choose the domain first.** Other sites remember your videos by their address. A change later breaks those links.
- **Videos are on the volume.** It grows by itself up to 100 GB. For more, raise `auto_extend_size_limit` in `fly.toml` and deploy. PeerTube can use a bucket too, but the bucket must be public, so the template doesn't set one up.
- **Only the original size at first.** To make smaller sizes for slow connections, turn them on in **Administration**, then **Settings**, then **VOD**. Each size takes more time and space.
- **No email until you connect a mail server.** Until then, a forgotten password needs the command under [Troubleshooting](#troubleshooting). See [Email](#email).
- **No live video.** A stream comes in on TCP port 1935, and the template doesn't open it, so `PEERTUBE_LIVE_ENABLED = "false"` in `fly.toml` keeps live video off, also when the first questions say yes. To use it, remove that line, add a public service for the port, and give the app a dedicated IPv4 or an IPv6 address.
- **Import from YouTube and other sites is off** until you turn it on, in the first questions or in **Administration**.
- **One Machine only.** The videos and the database are on one volume.
- Not tested: following other sites, live video, plugins and the phone app.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** read the important notes in [PeerTube's changelog](https://github.com/Chocobozzz/PeerTube/blob/develop/CHANGELOG.md). Then run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. PeerTube changes its database when it starts, and the old version can't read the new one.
- **Stay on Postgres 18.** A new major version can't read the old files.
- **Keep a copy of your own.** Snapshots last 5 days.
  1. Write the database to a file: `fly ssh console -a <app> --container postgres -C "pg_dump -U peertube -d peertube -f /data/peertube.sql"`.
  2. In an empty folder on your computer, copy that file, the settings and the videos. Do it when no video is converting, because that makes the copy slow.

     ```sh
     fly ssh sftp get /data/peertube.sql --container peertube -a <app>
     fly ssh sftp get /data/local-production.json --container peertube -a <app>
     for folder in streaming-playlists web-videos original-video-files thumbnails storyboards captions avatars uploads torrents; do
       fly ssh sftp get -R /data/$folder --container peertube -a <app>
     done
     ```

  3. Delete the file from the volume: `fly ssh console -a <app> --container postgres -C "rm /data/peertube.sql"`.
- **Keep the secret with the backup:** `fly ssh console -a <app> --container peertube -C "printenv PEERTUBE_SECRET"`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, set `PEERTUBE_WEBSERVER_HOSTNAME` in `fly.toml` to the domain, and deploy. If the site already has videos, also run this command:

  ```sh
  fly ssh console -a <app> --container peertube -C "sh -c 'cd /app && gosu peertube npm run update-host'"
  ```

## Troubleshooting

- **You lost the admin password:** run this command and type a new one:

  ```sh
  fly ssh console --pty -a <app> --container peertube -C "sh -c 'cd /app && gosu peertube npm run reset-password -- -u root'"
  ```

- **A video stays on "To transcode":** conversion runs one video at a time. **Administration**, then **System**, then **Jobs**, shows the queue and any error.
- **An upload stops:** check the free space with `fly ssh console -a <app> --container peertube -C "df -h /data"`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 53 s |

Tested: sign-in, a wrong password, sign-up closed at first and opened in the settings, uploads of 30 MB and 310 MB, conversion, playback with no sign-in, a private video, a restart during a conversion, videos and settings after a new deploy, live video staying off with each of the three site types, the password and domain commands, 25 people who browse, search, watch and comment for a minute, a database dump and its restore, copying files off, and email to a test mail server: a password reset on ports 465 and 587, and a contact form message on 465.

The logo is [`client/src/assets/images/logo.svg`](https://github.com/Chocobozzz/PeerTube/blob/7ecdc00c0f952fc834c0f772abbc77c78d629d58/client/src/assets/images/logo.svg) from the PeerTube repo, at v9.0.1.
