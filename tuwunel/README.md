# Tuwunel

[Tuwunel](https://matrix-construct.github.io/tuwunel/) is a Matrix chat server. You and the people you invite chat in Element or any other Matrix app, and your server can talk to rooms on other Matrix servers. This template runs the official image, version 2.1.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 5 GB at `/var/lib/tuwunel`, for the RocksDB database and uploaded media. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A generated secret:** `TUWUNEL_REGISTRATION__TOKEN`. Sign-up needs it.
- **The server name** is `<app>.fly.dev`. It is part of every user ID, such as `@you:<app>.fly.dev`, and can't change later.
- **Federation over HTTPS:** Tuwunel serves `/.well-known/matrix/server`, so other servers reach it on port 443. No other port is needed.

Destroying the app deletes the volume, every account and every message.

## Monthly cost

About $4.44 in Ashburn (`iad`): $3.69 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. Save the registration token that the launch shows.
2. Open [Element](https://app.element.io/#/register), choose **Create account**, edit the homeserver to `<app>.fly.dev`, and sign up with the token. The first account becomes the admin and joins the admin room.
3. Give the token only to people you invite. Anyone with it can create an account.

## Known limits

- **The server name can't change.** Moving to your own domain means a new server.
- **One Machine only.** The database is RocksDB on one volume.
- **Uploads stop when less than 1 GiB is free.** Tuwunel then answers `M_RESOURCE_LIMIT_EXCEEDED`. Make the volume bigger with `fly volumes extend <volume id> -s <GB> -a <app>`.
- **Sign-in limits are per visitor address.** Three wrong passwords for an account block more tries from that address for a while. `TUWUNEL_HTTP__IP_SOURCE = "fly_client_ip"` in `fly.toml` makes Tuwunel use the visitor's address and not Fly Proxy's.
- **Voice and video calls** need a separate LiveKit server. Not set up here.
- Not tested: an upgrade, and 256 MB.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** the image has no shell, so volume snapshots are the backup. Fly.io takes one every day and keeps it for 5 days. `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. After you restore one, send `!admin users clear-one-time-keys` in the admin room, or some messages may not decrypt.
- **Your own domain, before anyone signs up:** accounts don't move. Run `fly certs add <domain>` and point its DNS at the app. In `fly.toml`, set `TUWUNEL_SERVER_NAME` to the domain, `TUWUNEL_WELL_KNOWN__CLIENT` to `https://<domain>`, `TUWUNEL_WELL_KNOWN__SERVER` to `<domain>:443` and `TUWUNEL_DATABASE_PATH` to `/var/lib/tuwunel/chat`, then deploy. Without the new folder, Tuwunel won't start.
- **Invite with a token that works once:** send `!admin token issue --once` in the admin room. The launch token has no limit. Element's phone app can sign in, but not sign up, so each person signs up on a computer.
- **Free some space:** `!admin media delete-range 30d --older-than` deletes files from other servers older than 30 days.
- **Close the server to other servers:** set `TUWUNEL_FEDERATION__ENABLE = "false"` in `fly.toml` and deploy, ideally from the start. The project advises against turning federation off later.
- **Forgotten password:** in the admin room, send `!admin users reset-password <name>`. For your own, add `TUWUNEL_ADMIN__EXECUTE = '["users reset-password <name> <new password>"]'` under `[env]` in `fly.toml`, deploy, sign in, then remove the line and deploy again. Tuwunel logs that password, so change it in Element.

## Troubleshooting

- **Sign-up says "Invalid registration token".** Use the token that the launch showed. It is the secret `TUWUNEL_REGISTRATION__TOKEN`.
- **Other servers can't reach yours.** Check that `https://<app>.fly.dev/.well-known/matrix/server` answers `{"m.server":"<app>.fly.dev:443"}`, then test it at [federationtester.matrix.org](https://federationtester.matrix.org).
- **Uploads fail with `M_RESOURCE_LIMIT_EXCEEDED`, or one person's wrong passwords block everyone.** The app was made from an older version of this template, with a 1 GB volume. Run `fly volumes extend <volume id> -s 5 -a <app>`, add `TUWUNEL_HTTP__IP_SOURCE = "fly_client_ip"` under `[env]` and `kill_signal = "SIGTERM"` as the first line in `fly.toml`, and deploy. That deploy takes about 5 minutes, because the old Machine ignores the stop signal.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

An upload right after the launch worked. After three wrong passwords from one address, a sign-in from a second address still worked, and a faked `Fly-Client-IP` header did not get around the limit. The account and uploads still worked after a restart and a redeploy.

On Dec 17, 2026, sign-up worked only with the token; the first account joined the admin room and the second did not. The Matrix federation tester reported the server as working through port 443. A room and its messages survived a restart and a redeploy. Three senders posting 615 messages in 60 seconds, none failed, plus 21 reads a second left 371 MB of 461 MB free.

The logo is a plain drawing made for this template: the project publishes no logo.
