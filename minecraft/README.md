# Minecraft server

A Minecraft: Java Edition server for you and the friends you add. This template runs [itzg/minecraft-server](https://github.com/itzg/docker-minecraft-server), version 2026.12.0, the most used Minecraft server image. It downloads the newest Minecraft release when it starts.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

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

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Save and take a snapshot before an update:** run `fly ssh console -C "rcon-cli save-all flush"`, then `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. This updates the image. The game itself updates at each start, unless you set `VERSION`.
- **Back up the world:** in `fly ssh console`, run `rcon-cli save-off` and `rcon-cli save-all flush`. On your computer, run `fly ssh sftp get -R /data/world <new folder>`, then run `rcon-cli save-on` in the console. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Use your own world:** zip the world's folder and run `fly ssh sftp put world.zip /data/world.zip`. Under `[env]` in `fly.toml`, set `WORLD = "/data/world.zip"` and `LEVEL = "myworld"`, then run `fly deploy`. From then on, back up `/data/myworld`.
- **Add mods or plugins:** under `[env]`, set `TYPE` to `"FABRIC"` or `"PAPER"`, and `MODRINTH_PROJECTS` to names from Modrinth, such as `"fabric-api,lithium"`. Set `VERSION` to a release they all support, or the server won't start, then run `fly deploy`.
- **Friends can't join after a Minecraft update:** the game and the server need the same version. Save the world as above, then `fly apps restart <app>` installs the newest release.
- **Your own domain:** add an A record with the IPv4 address that `fly ips list` shows. It needs no certificate.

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
