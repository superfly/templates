Keep the factory growing even when the friend who hosts it goes to bed. This is a dedicated Factorio server of your own: the map stays online, and anyone you invite can drop in for an hour, lay some rail and leave. It costs nothing per player, plays Space Age or the base game, and takes mods. It uses the free server program from Wube, Factorio's makers, in a well-known open source image from the factoriotools community. Each player needs their own copy of the game.

This template runs the server on Fly.io with an address of its own and a disk for your saves, ready to join a few minutes after you choose Deploy.

## What you can do with Factorio server

- **Play on your own schedule.** Friends in three time zones work on one base, and nobody waits for the host to start the game.
- **Carry on from the map you have.** Upload a save you started alone, and invite people into it.
- **Build in space together.** The server starts with Space Age on, and one setting turns it off for a group that has only the base game.
- **Pick your kind of trouble.** Start a map from a preset such as rail world, death world or ribbon world.
- **Play with mods.** Put them on the server once, and the game offers to download the same ones for each player who joins.
- **Keep it among friends.** A whitelist lets in the people you name and nobody else.

## Factorio server compared with other tools

### Factorio server vs hosting from your own game

Factorio lets you host a multiplayer game from its menu, which is free and fine for an evening. But the map is there only while your computer is, and it has to be reachable from outside your home. A dedicated server is there all the time, and it leaves your computer free to play. Pick your own game for a one-off session. Pick a server for a base you plan to keep for months.

### Factorio server vs GPORTAL and other game hosts

Game hosts such as GPORTAL and Nitrado rent servers with a control panel, and usually sell them by player slots. You manage the server from a web page. With this template there are no slots to buy: you pay for a small server, whoever joins, and you manage it with commands. Pick a game host if you want buttons for everything. Pick this if you're comfortable with a command line and want the whole server, files included.

## Hosting Factorio server on Fly.io

Factorio talks to players over UDP on one port, which many app platforms don't carry. Fly.io does, so players connect straight to the server with nothing to install. This template runs Factorio on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for saves, mods and settings. The launch gives it an IPv4 address of its own and creates a new Space Age map. You choose a name, a region near your group and your Factorio username.

## Why run Factorio server on Fly.io

- **Straight in, with no tunnel.** Fly.io carries UDP to the game's usual port. Players type an address, and nobody opens a port on a home router.
- **Close to your friends.** You choose the region, and a server near the group makes building and fighting feel quicker.
- **It pauses when you do.** The factory stops when the last player leaves, so nobody comes back to a base eaten by biters.
- **Your map is safe.** The game saves itself every 10 minutes to a Volume that is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **Room for the megabase.** When the factory outgrows its server, give the Machine more CPU and memory and keep the same map.

## After you deploy

1. Put your Factorio username on the whitelist right away, with the command in the deploy notes. Until the list has a name, anyone who has the address can join.
2. In Factorio, choose Multiplayer, then Connect to address, and enter your app's address, `<app>.fly.dev`.
3. Add your friends to the whitelist and send them the address.
4. Launch a rocket.

The deploy notes below cover updates, backups, your own save and mods.

## Questions

### Is a Factorio server free?

The server software is. Wube gives away the server program, and the image is open source under the MIT license, with no charge per player. Everyone who plays needs to own Factorio, and on Fly.io you pay for the Machine, its Volume and its IPv4 address.

### How much does it cost to self-host a Factorio server?

The software costs nothing, so the cost is the server: here, one Machine, a Volume and an IPv4 address, billed by Fly.io. This page shows that monthly cost before you deploy, and it stays the same whether two people play or ten.

### What are the alternatives to a dedicated Factorio server?

Host from the game's own menu if you play together at set times. Rent from a game host such as GPORTAL or Nitrado if you want a control panel. A spare computer at home works too, if you can open a port and leave it on.

### Can I use my own save?

Yes. Upload the save file to the server and tell it to load that map. The deploy notes have the commands. Your base, research and trains are where you left them.

### Can friends without Space Age join?

Only if the server runs without it. Everyone on a Space Age server needs the expansion. Turn it off with one setting before you start the map, and people with the base game can play.

### How do I add mods to a Factorio server?

Upload the mod files to the server's mods folder and restart it. When a player joins, the game compares mods and offers to download what they're missing.

### Why can't my friends join after a Factorio update?

The game and the server must be the same version, and Steam often updates the game first. Update the server to match, or have players choose the server's version under Betas in Steam.

### Does the factory keep running when nobody plays?

No, it pauses when the last player leaves and carries on when someone joins. If you want research to finish overnight, you can turn auto-pause off in the server's settings.

## Deploy Factorio server on Fly.io

Choose Deploy, pick a name and a region near your friends, and enter your Factorio username. Fly.io creates the Machine, the Volume and the server's address. A few minutes later you connect, invite your friends and place the first miner.

## Links

- [Factorio website](https://factorio.com)
- [Server image on GitHub](https://github.com/factoriotools/factorio-docker)
- [Multiplayer on the Factorio Wiki](https://wiki.factorio.com/Multiplayer)
- [UDP on Fly.io](https://docs.fly.io/networking/udp-and-tcp)
