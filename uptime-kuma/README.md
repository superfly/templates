# Uptime Kuma

[Uptime Kuma](https://uptime.kuma.pet) watches your websites and services, alerts you when one goes down, and hosts status pages. This template runs the official image, version 2.5.13.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/app/data`, for the SQLite database and uploads. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** Uptime Kuma makes its own signing key on its first start.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra. In San Jose (`sjc`) it is $4.55.

## First sign-in

1. Open `https://<app>.fly.dev/setup` right after the deploy and create the admin account. Until you do, anyone who opens the URL can. Uptime Kuma 2 has no setting that creates it.
2. Select **Add New Monitor**, enter a URL and save.

## Known limits

- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Uptime Kuma.
- **512 MB is the size.** It held 30 monitors that each check every 20 seconds, with 194 MB in use. At 256 MB the same load ran with only 15% of the memory free, and Uptime Kuma's own password reset tool froze the Machine.
- **A deploy stops the checks for a few seconds.**
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- **Not on a Sprite.** A Sprite sleeps when nobody visits it, and a monitor must keep checking. Kept awake, a Sprite costs about $13.63 a month.
- Not tested: an upgrade, and alerts by email or chat.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. A deploy stops the checks for a few seconds.
- **Back up:** Uptime Kuma's one supported backup is a copy of its data folder, `/app/data`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Forgotten password:** run `npm run reset-password` in `fly ssh console`.

## Troubleshooting

- **The first page asks which database to use.** `UPTIME_KUMA_DB_TYPE = "sqlite"` is missing from `[env]` in `fly.toml`.
- **The monitors are gone after a deploy.** The volume isn't mounted at `/app/data`. Check `[[mounts]]` and `fly volumes list`.
- **The Machine stops answering after a password reset.** At 256 MB, Uptime Kuma's reset tool freezes it. Keep 512 MB.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36 | `iad` | 58 s |
| Dec 15, 2026 | v0.5.34 | `sjc` | 49 s |

The admin account, a monitor and its history survived a restart.

The logo is [`public/icon.svg`](https://github.com/louislam/uptime-kuma/blob/b244e8fcbb6796913bd9f19d5cc84d2c189463a5/public/icon.svg) from the Uptime Kuma repo.
