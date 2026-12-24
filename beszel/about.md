Beszel is a server monitoring tool you host yourself. A small agent on each server reports to a hub, and the hub charts CPU, memory, disk, network and Docker containers and alerts you when a value passes your limit. It is open source under the MIT license.

## What you can do with Beszel

- See all your servers in one table, with charts for the last 30 days.
- Find the container that uses the most CPU or memory.
- Get a message in Slack, Discord, Telegram or ntfy when a server goes offline, a disk fills up or the CPU stays busy.
- Watch temperatures, GPU load and failed systemd services.
- Give teammates their own accounts, read-only if you like.

## Hosting Beszel on Fly.io

The agent runs on each server you watch, on Linux, macOS, Windows or FreeBSD. The hub is the web app: one program on port 8090, with a SQLite database. It has to stay on to collect the numbers and send the alerts.

This template runs Beszel on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the hub's database and key. You install the agents yourself.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Save the admin password. It opens two accounts, one in Beszel and one in its admin area at `/_/`. A new password on one doesn't change the other.
2. Open `/_/#/settings`, add `Fly-Client-IP` as a trusted proxy header and save. Until then, a stranger's wrong passwords can use up the sign-in limit for everyone.
3. In Beszel, select Add System, copy the Docker or Linux command and select Add System again to save. Then run the command on your server.
4. Turn on alerts with the bell next to each system; none is on at first. Add chat webhooks under Settings > Notifications. Email needs your own mail server, set in `/_/#/settings/mail`.
5. To back up, open `/_/#/settings/backups`, create a backup and download it. The zip holds the database and the hub's key. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Beszel on Fly.io

- **The hub isn't on a server it watches.** When one of them goes down, the hub is still up to tell you.
- **Agents connect with no VPN.** They open a WebSocket to the app's HTTPS address, and Fly.io passes it through.
- **The hub's key is encrypted at rest.** Agents know your hub by that key, and it stays on the hub's own Volume.

## Questions

### Do I have to open a port on my servers?

No. The agent connects out to the hub, using the `HUB_URL` and `TOKEN` in the install command. Without them, the hub has to reach the agent over SSH, and that needs port 45876 open.

### Can someone use Beszel to run commands on my servers?

No. The agent gives the hub no shell. People with access to a system can read its container logs, and its service logs if the agent can. `CONTAINER_DETAILS = "false"` in `[env]` turns off only the container logs.

### Who can sign in to the hub?

Only people you add in the admin area, under Users. There is no sign-up. Users see their own systems and the ones shared with them.

### How do I find out that the hub itself is down?

Set `HEARTBEAT_URL` in `[env]` to a check in Healthchecks or Uptime Kuma. Beszel calls it every minute, and that monitor alerts you when the calls stop.

### Can the hub use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, then set `APP_URL` in `fly.toml` and deploy. Alert links and new install commands use it.

## Links

- [Beszel website](https://beszel.dev)
- [Beszel source on GitHub](https://github.com/henrygd/beszel)
- [Beszel docs](https://beszel.dev/guide/what-is-beszel)
- [Agent installation](https://beszel.dev/guide/agent-installation)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
