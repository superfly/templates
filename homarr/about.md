Put every app you use behind one good-looking page. Homarr is a free, open source dashboard that you build in the browser: drag tiles into place, add widgets for calendars, weather and media, and give each person the board they need. There are no YAML files to edit. It's a favorite homelab dashboard, and it works just as well as a start page for a small team that has lost track of its own tools.

This template runs Homarr on Fly.io with a disk for its data and an HTTPS address, so the dashboard opens from anywhere. A few minutes after you choose Deploy, you create your account and place the first tile.

## What you can do with Homarr

- **Give your team one front door.** Put links to every tool on one page, with a check on whether each one answers.
- **Build it by hand, not by file.** Drag tiles, resize widgets and pick from thousands of icons, all in the browser.
- **Follow your media.** See what Jellyfin or Plex is playing, and what Sonarr and Radarr will download next.
- **Make a start page for yourself.** Add a calendar, weather, RSS feeds, notes and bookmarks.
- **Show each group its own board.** Choose who can see a board and who can change it.
- **Let an AI assistant keep it tidy.** A built-in MCP server lets an AI client manage your boards with an API key.

## Homarr compared with other tools

### Homarr vs Homepage

Homepage is a fast dashboard that you write in YAML, with live widgets for a very long list of services. People who keep everything in Git love it. Its sign-in is one gate in front of the whole page. Homarr has a visual editor, and users and groups who can each have boards of their own. Pick Homepage if you want your dashboard as code. Pick Homarr if you'd rather click than type, or if other people will use it.

### Homarr vs Dashy

Dashy has many themes, status checks on every link, and an editor that saves to a YAML file. Homarr goes further with integrations: it shows what's inside your apps, not only whether they're up. Pick Dashy for a page of links that you can style in every detail. Pick Homarr for live data, and for a board for each group of people.

### Homarr vs Glance

Glance is a page to read, with feeds, videos, weather and new releases. Homarr is a page to work from, with your apps, their status and their data. Pick Glance for the morning news. Pick Homarr for the tools you open all day. Fly.io has a template for both.

## Hosting Homarr on Fly.io

A dashboard at home has one weakness: it goes down with the server it's meant to watch. This template runs Homarr on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your boards, users and settings. Homarr's database and cache are inside the same app, so there's no second server to look after. The deploy also makes the key that encrypts the passwords of the services you connect.

Homarr then reaches your services over the internet. That suits cloud apps, and anything you host with a public address. Links to devices at home still open when you're on your home network. Live data from those devices needs an address that Homarr can reach.

## Why run Homarr on Fly.io

- **It opens from any network.** Use the same HTTPS address at work, at home and on your phone, without a VPN.
- **It's still there when home isn't.** If your home server is down, your links and notes are not.
- **Your service passwords have a separate key.** The key is in Fly.io's secrets vault, and the data is on an encrypted Volume.
- **Very little to run.** It's one Machine and one Volume, and Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Open the app right away and create the administrator account. Until you do, anyone who opens the address can.
2. Add your first apps: a name, an icon and a link for each one.
3. Connect a service under Management > Integrations, and put its widget on the board.
4. Invite other people, and choose what each group can see.

The deploy notes below cover backups, updates, a lost password and the encryption key.

## Questions

### Is Homarr free?

Yes. It's open source under the Apache 2.0 license, with no paid edition and no charge per user. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host Homarr?

One small Machine that stays on, and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Homarr?

Homepage and Dashy are the closest, and both are open source. Glance is better for reading, and Heimdall is a plain page of links.

### Can Homarr reach services on my home network?

Only if they have an address that's reachable from the internet. Links to local addresses still open in your browser at home. If you mainly want live data from devices at home, run Homarr there.

### Do people need to sign in?

Yes, unless you make a board public. A public board also shows the data from every service on it, so keep private services off it.

### Which services does Homarr work with?

Dozens, among them Home Assistant, Jellyfin, Plex, Sonarr, Radarr, Nextcloud and Pi-hole. Homarr's site has the full list, and any other app can be a tile with a link.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. An address such as `home.example.com` is easy to remember and to share with your team.

## Deploy Homarr on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the encryption key and the HTTPS address. A few minutes later your apps have a front page.

## Links

- [Homarr website](https://homarr.dev)
- [Homarr source on GitHub](https://github.com/homarr-labs/homarr)
- [Integrations](https://homarr.dev/docs/category/integrations/)
- [Users and invitations](https://homarr.dev/docs/management/users/)
- [Backup and restore](https://homarr.dev/docs/management/backup/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
