# ntfy

[ntfy](https://ntfy.sh) sends push notifications to your phone or browser. A script, a cron job or a server sends one HTTP request to a topic, such as `curl -d "Backup done" https://<app>.fly.dev/backups`, and every phone and browser subscribed to that topic shows it. This template runs the official image, version 2.39.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stays on, so it delivers a notification as soon as it arrives.
- **One volume:** 1 GB at `/var/lib/ntfy`, for the users, the tokens, the message cache, attachments and the browsers that get background notifications. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated key pair,** `NTFY_WEB_PUSH_PRIVATE_KEY` and `NTFY_WEB_PUSH_PUBLIC_KEY`, for notifications in a browser when the ntfy tab is closed.

Nobody can send or read anything until you create a user (`NTFY_AUTH_DEFAULT_ACCESS = "deny-all"`). `NTFY_PROXY_FORWARDED_HEADER = "Fly-Client-IP"` makes ntfy's rate limits count each visitor's own address.

## Monthly cost

$2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

ntfy has no setting that makes a user from a plain password, so you make the admin in a shell on the Machine:

1. Open a shell: `fly ssh console -a <app>`.
2. Run `ntfy user add --role=admin admin`. It asks for a password.
3. Make a user for your scripts that can only send to the topic `backups`: `ntfy user add backup && ntfy access backup backups write-only && ntfy token add backup`. It asks for a password, then shows a token. Save the token for your scripts. Don't give them an admin's token, which can read and send on every topic.
4. Open `https://<app>.fly.dev/login` and sign in. Subscribe to a topic there, or in the ntfy phone app with this server's address.

Send a message from a script:

```sh
curl -H "Authorization: Bearer <token>" -d "Backup done" https://<app>.fly.dev/backups
```

## Known limits

- **ntfy limits each visitor.** A visitor gets 60 requests at once, then one more every 5 seconds. In the test, 10 senders from one address got 70 messages through in 60 s, and the rest got 429. To exempt a server that sends a lot, set `NTFY_VISITOR_REQUEST_LIMIT_EXEMPT_HOSTS` to its address.
- **Phone notifications on iOS go through ntfy.sh.** Apple's push service needs ntfy.sh to relay them. Set `NTFY_UPSTREAM_BASE_URL = "https://ntfy.sh"` in `fly.toml` for iOS. Android and an open ntfy tab connect to your server directly. Background notifications reach a browser through its maker's push service, encrypted.
- **Messages are kept for 12 hours,** ntfy's default cache time. Raise `NTFY_CACHE_DURATION` to keep them longer.
- **Attachments are open to anyone with the link,** without signing in, until they expire, after 3 hours by default.
- **One Machine only.** The data is on one volume.
- Not tested: the phone apps, iOS delivery, attachments, email notifications and the Background notifications switch in a browser.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **iPhone:** add `NTFY_UPSTREAM_BASE_URL = "https://ntfy.sh"` under `[env]` and deploy, or iPhone notifications can arrive hours late. The default server in the app must match your address exactly.
- **Phone app:** in the app's settings, set your app's address as the default server and add your user.
- **Browser:** in ntfy's settings, turn on **Background notifications**. Messages then show with the ntfy tab closed. ntfy pauses them in a browser that has not opened ntfy for 60 days, after a warning 5 days before. On an iPhone, add ntfy to the Home Screen first.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up users and tokens:** run `apk add sqlite` and `sqlite3 /var/lib/ntfy/user.db ".backup /tmp/user.db"` in `fly ssh console`, then `fly ssh sftp get /tmp/user.db` on your computer. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change `NTFY_BASE_URL` in `fly.toml` and deploy, because attachment links and iPhone delivery depend on it.

## Troubleshooting

- **A message gets 403.** The user or token has no access to the topic. An admin has access to every topic. For other users, run `ntfy access <user> <topic> rw` in a shell on the Machine.
- **A message gets 429.** That address hit ntfy's limit. See Known limits.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.43 | `iad` | 16 s |

With the generated keys, a test client got a message as a background notification through Firefox's push service, also after a restart. The push service refused it for a client registered with another key.

Tested on Dec 24, 2026: before the admin existed, an anonymous message got 403. The admin was made with `ntfy user add` over `fly ssh console -C`, with the password in `NTFY_PASSWORD`, and a token with `ntfy token add`. Then a message with the password and one with the token got 200 and could be read back, a wrong password got 401, and an anonymous message still got 403. The messages, the user and the token survived a restart, a redeploy and an upgrade from 2.38.4. At 256 MB, with the test's own address exempt from the limit, 10 senders sent 1,743 messages in 60 s with no failures, and about 140 MB stayed free. The exemption worked only because ntfy saw the real address from `Fly-Client-IP`.

The logo is [`.github/images/logo.png`](https://github.com/binwiederhier/ntfy/blob/69eb1dca47729c30849bb688e521f7c95dd2aba9/.github/images/logo.png) from the ntfy repo, made smaller.
