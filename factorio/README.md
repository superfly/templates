# Factorio server

A dedicated server for [Factorio](https://factorio.com), so you and your friends can play one map that stays up when you log off. This template runs the community image [factoriotools/factorio](https://github.com/factoriotools/factorio-docker), version 2.1.28. It is not made by Wube, the maker of Factorio. Each player needs their own copy of the game.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on.
- **One volume:** 2 GB at `/factorio`, for saves, mods and server settings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A dedicated IPv4 address.** Factorio uses UDP on port 34197, which Fly.io's shared IPv4 can't carry. The server binds to `fly-global-services`, the address where Fly.io delivers UDP.
- **A new map** on the first start, saved as `_autosave1`.

It asks for your Factorio username, for the whitelist.

## Monthly cost

About $15.69 in Ashburn (`iad`): $13.39 for the Machine, $0.30 for the volume and $2 for the IPv4 address.

## First sign-in

1. **Close the server to strangers.** Run this right after the launch. It puts the username you gave at the launch on the whitelist:

   ```
   fly ssh console -a <app> -C 'sh -c "rcon /whitelist add $FACTORIO_PLAYER"'
   ```

   For each friend, run it again with their name in place of `$FACTORIO_PLAYER`. `fly ssh console -a <app> -C "rcon '/whitelist get'"` lists everyone.
2. In Factorio, choose **Multiplayer**, **Connect to address**, and enter `<app>.fly.dev`.

## Known limits

- **Not in the public server list.** Listing needs a factorio.com username and token. Players join by address. The log shows `Missing token` for this; it is harmless.
- **One Machine only.** The map is on one volume.
- **Big factories need more.** An empty map used about 600 MB and almost no CPU, because Factorio pauses when nobody is on. A large base may need `fly scale vm performance-2x -a <app>`.
- Not tested: a real game client and mods.

## Troubleshooting

- **The game can't connect.** Check that `fly ips list -a <app>` shows a dedicated `v4` address, and that `<app>.fly.dev` resolves to it.
- **"You are not whitelisted".** Add that player with the command in First sign-in.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 24 s |
| Dec 24, 2026 | v0.5.34 | `iad` | 35 s |
| Dec 18, 2026 | v0.5.38 | `iad` | 31 s |

On Dec 24, version 2.1.28 started with a new map, and an app on 2.1.26 updated to it with one deploy and kept its map and whitelist. The same day, on 2.1.26, the first step's command put the username from the launch on the whitelist, and it stayed there after a restart and a redeploy. On Dec 18, the server bound to `fly-global-services` and answered a Factorio connection request over UDP at the dedicated IPv4 and at `<app>.fly.dev`. A player added with `rcon` stayed on the whitelist, and the saved map loaded again, after a restart and a redeploy. With nobody on, the Machine kept 1,357 MB of 1,971 MB free.

The logo is a plain gear drawn for this template.
