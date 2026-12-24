Homarr is a dashboard for the apps and services you use. You build boards of links and widgets by dragging them into place in the browser, and connect them to services such as Home Assistant, Jellyfin or Nextcloud to see live data. It is free and open source under the Apache 2.0 license, with no cost per user.

## What you can do with Homarr

- Give your team one page of links to its tools, with a check on whether each one answers.
- See what your media server plays and what Sonarr and Radarr will download next.
- Put a calendar, weather, RSS feeds, notes and bookmarks on a personal start page.
- Make a board for each group, and choose who can view or change it.
- Let an AI client manage your boards through the built-in MCP server, with an API key.

## Hosting Homarr on Fly.io

Homarr is a Node.js app with a SQLite database and its own copy of Redis in the same image, so it needs no other server. Its docs ask for 500 MB of memory.

This template runs Homarr on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The launch generates `SECRET_ENCRYPTION_KEY`, which Homarr uses to encrypt the passwords and API keys of the services you connect.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app right away, select Get started and create the administrator. Until you do, anyone who opens the URL can. Pick a long password, because Homarr doesn't limit wrong ones.
2. Homarr sends anonymous product analytics to its developers by default. To stop that, use the switch in the setup's Essentials step.
3. Connect a service under Management > Integrations. Homarr calls it from Fly.io, so the service needs an address that is reachable from the internet.
4. Add people under Management > Users > Invitations. Homarr shows each link once, and you send it yourself.
5. For your own domain, run `fly certs add <domain>` and point its DNS at the app.
6. For a backup, export a ZIP under Management > Tools > Backup. Anyone who has the file can recover your saved service passwords, so keep it private.
7. Before an update, export a new ZIP and run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID). Wait until `fly volumes snapshots list <volume id>` shows the snapshot, which Fly.io keeps for 5 days. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Homarr on Fly.io

- **It opens from any network.** The dashboard has a public HTTPS address, so you don't need a VPN to see it.
- **It stays up when your home server is down.** The board runs elsewhere, so your links and notes still open.
- **The encryption key isn't on the disk with the data.** The key is in Fly.io's secrets vault, and the database is on an encrypted Volume.

## Questions

### Can Homarr reach services on my home network?

Not by itself. Links to local addresses still open when your own device is on that network, but status checks and integrations need Homarr itself to reach the service. For those, run Homarr at home or give the service a public address.

### Can people see a board without signing in?

Only if you make that board public. Its visitors can then also read the data from every integration on it, so keep private services off public boards.

### I forgot the admin password. How do I reset it?

In `fly ssh console`, run `homarr reset-password --username <name>`. It prints a new password and signs that user out everywhere. The command doesn't return to the prompt, so press Ctrl+C after you copy the password.

### What happens if I lose the encryption key?

Homarr can't read the saved service passwords, and you enter them again. Keep a copy: `fly ssh console -C "printenv SECRET_ENCRYPTION_KEY"` prints it.

## Links

- [Homarr website](https://homarr.dev)
- [Homarr source on GitHub](https://github.com/homarr-labs/homarr)
- [Integrations](https://homarr.dev/docs/category/integrations/)
- [Users and invitations](https://homarr.dev/docs/management/users/)
- [Backup and restore](https://homarr.dev/docs/management/backup/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
