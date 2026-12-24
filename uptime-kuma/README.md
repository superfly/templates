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
- **History is kept for 365 days.** To keep less, change it under **Settings > Monitor History**.
- Not tested: an upgrade, alerts by email or chat, and whether a year of history fits on the 1 GB volume.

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
