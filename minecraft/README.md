# Minecraft server

A Minecraft: Java Edition server for you and the friends you add. This template runs [itzg/minecraft-server](https://github.com/itzg/docker-minecraft-server), version 2026.12.0, the most used Minecraft server image. It is not made by Mojang. It downloads the newest Minecraft release when it starts.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. Java gets 1,280 MB of it (`MEMORY` in `fly.toml`).
- **One volume:** 1 GB at `/data`, for the world, the settings and the server files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A dedicated IPv4 address,** because Minecraft speaks its own protocol on port 25565, which the shared address can't carry.
- **Secrets:** your answer to the EULA and your player name, from the launch form.

Destroying the app deletes the volume and the world.

## Monthly cost

About $15.54 in Ashburn (`iad`): $13.39 for the Machine, $0.15 for the volume and $2 for the IPv4 address. Outbound data is extra.

## First sign-in

1. In Minecraft Java Edition, select **Multiplayer**, then **Add Server**, and enter `<app>.fly.dev`. The server is ready about a minute after the deploy.
2. Join. Your player is the server's operator, and the whitelist is on, so only you can join at first.
3. Add each friend by their player name: `fly ssh console -a <app> -C "rcon-cli whitelist add NAME"`. Any other server command works the same way, such as `rcon-cli difficulty hard`.

## Known limits

- **Java Edition only.** Bedrock (phones, consoles) needs another server.
- **A few players.** 2 GB held the work of one player exploring new land with no lag. Loading three times that at once made the server fall behind and left 37 MB of memory free. For a bigger group, set `MEMORY = "3G"` in `fly.toml` and `memory = "4gb"` under `[[vm]]`, then `fly deploy` ($12 a month more).
- **New Minecraft releases arrive on their own.** Each start takes the newest release, and a world can't go back to an older one. To stay on one version, add `VERSION = "<version>"` to `[env]`.
- **The world grows as players explore.** Make the volume bigger with `fly volumes extend <volume id> -s 5 -a <app>`.
- **Restart with `--signal SIGTERM`.** `fly machine restart <machine id> --signal SIGTERM --time 90 -a <app>` saves the world first. Without `--signal`, that command and `fly apps restart` stop the server before it saves, and the last few minutes of play can be lost. `fly deploy` and `fly machine stop` do save, because of `kill_signal` in `fly.toml`.
- **One Machine only.** The world is on one volume.
- Not tested: a real game client joining, mods and plugins, and an upgrade.

## Troubleshooting

- **The server stops at start, and the logs say "Could not resolve user".** The player name in `OPS` doesn't exist. Fix it with `fly secrets set OPS=<your player name> -a <app>`.
- **The game says "Connection refused" or can't find the server.** The app has no dedicated IPv4 address. Check `fly ips list -a <app>`: it must show one `public ingress (dedicated)` v4 address and no shared one. Add it with `fly ips allocate-v4 --yes -a <app>`, release a shared one with `fly ips release <address> -a <app>`, and wait a few minutes for DNS.
- **The logs say "Can't keep up".** The server needs more memory or CPU. See Known limits.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 56 s |
| Dec 17, 2026 | v0.5.37 | `iad` | 71 s |

The server answered a server list ping (version 26.4.1) on its dedicated IPv4 address, and not on the shared one. A block placed with `rcon-cli` and the world's seed survived a restart and a redeploy. Loading 256 new chunks, about one player exploring, kept 20 ticks a second and 340 MB free.

On Dec 24, blocks changed in 64 chunks just before a deploy, and a score, were all there after it. Without `kill_signal`, 10 of the 64 and the score were lost.

The logo is a plain cube drawn for this template.
