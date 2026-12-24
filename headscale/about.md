Reach your home server from a hotel, or your office from the train, without opening a port on any router. Headscale is a self-hosted Tailscale control server, open source and free. Your laptops, phones and servers keep using the normal Tailscale apps, but they join a private network that you run, with no Tailscale account and no charge per user. It is a community project, not a product of Tailscale Inc.

This template runs Headscale on Fly.io with the public HTTPS address that every device needs to reach it, ready for your first device a few minutes after you choose Deploy.

## What you can do with Headscale

- **Reach home from anywhere.** Open your NAS, your media server or a desktop at home as if you were on the same Wi-Fi.
- **Stop memorizing addresses.** Each device gets a fixed private address and a name, so `ssh laptop` works from anywhere on the network.
- **Browse through your own connection.** Make a device at home an exit node, and your phone's traffic goes out from there while you're on airport Wi-Fi.
- **Include things that can't run an app.** One device can pass traffic to the printer, the camera or the whole subnet next to it.
- **Connect servers in different clouds.** Machines from different providers talk over one encrypted network, with rules for who can reach what.

## Headscale compared with other tools

### Headscale vs Tailscale

Tailscale runs the control server for you, with a web console, support and its newest features. Its free Personal plan covers six users for non-commercial use. Headscale gives you the same kind of network on your own server, managed from the command line, with nobody else holding the list of your devices. Pick Tailscale if you want nothing to run. Pick Headscale if you want to own the control server, or have outgrown the free plan's user limit. The apps on your devices are the same either way.

### Headscale vs NetBird

NetBird is open source on both sides, its apps and its server, and it comes with a web console and single sign-on. It is a larger system to host. Headscale is one small program that works with Tailscale's apps. Pick NetBird if a team needs a web console. Pick Headscale if you like Tailscale's apps and want a light server behind them.

### Headscale vs plain WireGuard

WireGuard is the encryption that Tailscale's apps are built on. On its own, you make the keys, copy them to every device and edit each configuration when something changes. Two devices behind home routers also need a way to find each other. Headscale does that work: a device joins with one key, and everything else learns about it. For two servers with fixed addresses, plain WireGuard is enough. Past that, Headscale saves you the bookkeeping.

## Hosting Headscale on Fly.io

The control server has to be somewhere every device can reach, on a public address with HTTPS, and up all the time. That is hard to do from the home network you're trying to get into. This template runs Headscale on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for its database and private key. The launch sets its address for you, and the configuration file is already written, with private DNS names turned on. You open no ports and renew no certificates.

## Why run Headscale on Fly.io

- **It is outside the network you need to reach.** If the control server sat at home, a home outage would take down the thing that connects you.
- **Always reachable.** The Machine stays on, so a new device can join, and existing ones can find each other, at any hour.
- **HTTPS on the standard port.** Tailscale's apps expect it, and Fly.io provides it from the first deploy.
- **A light job for a small server.** Your devices talk directly to each other whenever they can, so your files and video don't pass through the control server.
- **Your device list is encrypted at rest.** The database and the server's private key sit on their own Volume.

## After you deploy

1. Create your user and a join key with the two commands that the deploy shows.
2. On a computer with Tailscale installed, run the join command with that key.
3. On a phone, open the Tailscale app, choose a custom control server and enter your app's address. Then approve the phone with the command in the deploy notes.
4. Add a second device, and reach it by name.

The deploy notes below cover updates, backups, access rules and exit nodes.

## Questions

### Is Headscale free?

Yes. It is open source under the BSD 3-Clause license, with no paid plan and no charge per user or device. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Headscale?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Headscale?

Tailscale itself, if you want it hosted. NetBird, if you want an open source network with a web console. Plain WireGuard, if you have a couple of servers and don't mind editing keys by hand.

### Does Headscale work with the Tailscale apps?

Yes. The apps for Linux, macOS, Windows, iPhone and Android can all point at another control server. Install them as usual and enter your Headscale address when you sign in.

### Can Headscale see my traffic?

No. Traffic is encrypted between your devices, with private keys that never leave them. The control server knows your devices, their names and their addresses, and it hands out the public keys. When two devices can't connect directly, the encrypted traffic goes through Tailscale's public relays.

### Does Headscale have a web interface?

Not built in. You manage it with short commands, and the community has made several web interfaces you can run beside it. For a handful of devices, the commands are all you need.

### Is Headscale good for a team?

It is made for personal use and small open source organizations, with one network per server. Access rules let you limit who reaches what. A company that needs support and single sign-on out of the box is better off with Tailscale.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Headscale's address to match. Do it before you add devices, so they all join at the final address.

## Deploy Headscale on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later your laptop and phone are on a private network that answers to you.

## Links

- [Headscale website and docs](https://headscale.net)
- [Headscale source on GitHub](https://github.com/juanfont/headscale)
- [Access policies](https://headscale.net/stable/ref/policy/)
- [Exit nodes and subnet routers](https://headscale.net/stable/ref/routes/)
- [Tailscale pricing](https://tailscale.com/pricing)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
