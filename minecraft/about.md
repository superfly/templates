Give your friends a world that is there when they want to play, not only when you're online. This is a private Minecraft: Java Edition server of your own, open to the players you add and closed to everyone else. It is an alternative to Minecraft Realms that also takes mods and plugins, with no charge per player and the world files in your hands. It runs [itzg/minecraft-server](https://docker-minecraft-server.readthedocs.io), a popular open source image that downloads the game's official server. It is a community project, not made by Mojang or Microsoft.

This template runs the server on Fly.io with an address of its own and a disk for the world, so you can be punching trees a few minutes after you choose Deploy.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## What you can do with a Minecraft server

- **Keep one world for the group.** Family and friends build in the same survival world, and it is still up when you log off.
- **Play with mods and plugins.** Name the Fabric mods or Paper plugins you want from Modrinth, and the server downloads them.
- **Bring the world you already love.** Upload a single-player world and go on building in it together.
- **Know who is coming in.** The whitelist is on from the start, so a stranger who finds the address can't join.
- **Be in charge.** You're the operator from the first login. Change the difficulty, the time or the game rules while people play.

## Minecraft server compared with other tools

### Minecraft server vs Aternos

Aternos is free, and it supports mods and plugins. The server stops when nobody plays, and someone has to start it before the next session. A server on Fly.io stays up, so anyone can join at any time. Pick Aternos if you play now and then and free matters most. Pick your own server if people drop in at all hours.

### Minecraft server vs Apex and other game hosts

Game hosts such as Apex Hosting rent Minecraft servers with a control panel, one-click modpacks and support. This template gives you the server itself: you change a setting in a file or type a command. Pick a game host if you want buttons and someone to ask. Pick this if you'd like full control and already use a command line.

### Minecraft server vs your own computer

Opening a world to friends from your own computer costs nothing, but the world closes when you do, and friends outside your home need a way in through your router. A server on Fly.io has a public address and doesn't slow down your game.

## Minecraft Realms or self-hosting

Mojang sells a hosted version, Minecraft Realms. It is the easiest way to play together: you start it from the game, invite friends and never see a server. A Java Realm takes you and up to ten other players at once, and it doesn't run mods or plugins. See Mojang's [Realms page](https://www.minecraft.net/realms) for the plans.

Your own server has mods, plugins, every setting and direct access to the world files, and its size decides how many people can play. Running one yourself usually means Java, a computer that is always on, and an open port. This template takes care of all three on Fly.io.

## Hosting a Minecraft server on Fly.io

This template runs Minecraft on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the world and its settings. The launch gives the server an IPv4 address of its own, so it answers on Minecraft's usual port and players type a name with no number after it. You choose a region and enter your player name. The server starts with the whitelist on and you as its operator.

## Why run a Minecraft server on Fly.io

- **Up when you're not.** The Machine stays on, so nobody has to message you to start the world.
- **An address people can remember.** Friends type `<app>.fly.dev`, or your own domain, with no port number.
- **Pick a region near your players.** A shorter trip to the server means less lag in a fight.
- **Only the game is public.** Admin commands go through your Fly.io sign-in, so there is no remote console on the internet to guess a password for.
- **Grow it later.** Give the Machine more memory when the group or the mod list gets bigger. The world stays on its Volume.

## After you deploy

1. In Java Edition, choose Multiplayer, then Add Server, and enter `<app>.fly.dev`.
2. Join. You're the operator, and at first the only player allowed in.
3. Add each friend to the whitelist with the command in the deploy notes, and send them the address.

The deploy notes below cover updates, backups, your own world and mods.

## Questions

### Is a Minecraft server free?

The server software is. Mojang's server is a free download, and the image is open source under the Apache 2.0 license, with no charge per player. Each player needs their own copy of Java Edition, and on Fly.io you pay for the Machine, its Volume and its IPv4 address.

### How much does it cost to self-host a Minecraft server?

{cost} The software costs nothing, so the cost is the server: here, one Machine, a Volume and an IPv4 address, billed by Fly.io.

### What are the alternatives to running my own server?

Minecraft Realms, for the easiest start without mods. Aternos, for a free server that stops between sessions. Apex Hosting and similar hosts, for a control panel and support.

### Can friends on Bedrock, a phone or a console join?

No. This server is for Java Edition on a computer. If your group plays on phones, consoles or the Windows Bedrock version, a Bedrock Realm suits you better.

### Can I use mods and plugins?

Yes. Choose Fabric for mods or Paper for plugins, and list the projects you want from Modrinth in the settings. Players usually need the same mods on their computers. Plugins run only on the server.

### Can I bring my single-player world?

Yes. Zip the world's folder, upload it and tell the server to use it. The deploy notes have the commands. Your builds, chests and animals come along.

### How much memory does a Minecraft server need?

This template starts with 2 GB, which suits a few players. Go to 4 GB for a bigger group, for mods, or for friends who explore in different directions at once. You can raise it at any time without touching the world, and the deploy notes show how.

### Can I use my own domain?

Yes. Point an A record at the server's IPv4 address, and players can join with that name. A game server needs no certificate, so there is nothing else to set up.

## Deploy a Minecraft server on Fly.io

Choose Deploy, pick a name and a region near your friends, and enter your Minecraft player name. Fly.io creates the Machine, the Volume and the server's address. A few minutes later you join, add your friends and look for a place to build.

## Links

- [Server image docs](https://docker-minecraft-server.readthedocs.io)
- [Server image on GitHub](https://github.com/itzg/docker-minecraft-server)
- [Mods and plugins from Modrinth](https://docker-minecraft-server.readthedocs.io/en/latest/mods-and-plugins/modrinth/)
- [Minecraft EULA](https://www.minecraft.net/eula)
