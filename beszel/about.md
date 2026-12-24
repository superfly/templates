Beszel is a server monitoring tool you host yourself. A small agent on each server reports to a hub, and the hub charts CPU, memory, disk, network and Docker containers and alerts you when a value passes your limit. It is open source under the MIT license.

## What you can do with Beszel

- See all your servers in one table, with 30 days of charts.
- Get a message in Slack, Discord, Telegram or ntfy when a server goes offline or a disk fills up.
- Watch temperatures, GPU load and failed systemd services. In Docker, the agent needs extra settings for systemd and NVIDIA GPUs.
- Give teammates their own accounts, read-only if you like.

## Hosting Beszel on Fly.io

The agent runs on each server you watch, on Linux, macOS, Windows or FreeBSD. The hub is one program on port 8090, with a SQLite database. It has to stay on to collect numbers and send alerts.

This template runs Beszel on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the hub's database and key.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Save the admin password. It opens two accounts, one in Beszel and one in its admin area at `/_/`. A new password on one doesn't change the other.
2. Open `/_/#/settings`, add `Fly-Client-IP` as a trusted proxy header and save. Until then, a stranger's wrong passwords can use up the sign-in limit for everyone.
3. In Beszel, select Add System, enter a name and address, copy the Docker Compose file or the Linux command (under Binary), and select Add System to save. Then start the agent on your server with it.
4. Turn on alerts with the bell next to each system; none is on at first. For chat, add a [Shoutrrr URL](https://beszel.dev/guide/notifications/) under Settings > Notifications, such as `discord://<token>@<webhook id>`. A plain `https://` webhook URL fails. Email needs your own mail server, set in `/_/#/settings/mail`.
5. To back up, open `/_/#/settings/backups`, create a backup and download it. The zip holds the database and the hub's key. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Beszel on Fly.io

- **The hub isn't on a server it watches.** When one goes down, the hub can still tell you.
- **The hub's key is encrypted at rest.** Agents know your hub by that key.

## Questions

### Do I have to open a port on my servers?

No. The agent connects out to the hub, using the `HUB_URL` and `TOKEN` in the install command. Without them, the hub reaches the agent over SSH, which needs port 45876 open.

### Can someone use Beszel to run commands on my servers?

No. The agent gives the hub no shell. But people with access to a system can read its container logs, and its service logs if you used the Linux command. `CONTAINER_DETAILS = "false"` in `[env]` hides container logs and details in Beszel, not service logs, and container health alerts still quote log lines.

### Who can sign in to the hub?

Only people you add in the admin area, under Users. There is no sign-up. Users see their own systems and the ones shared with them.

### How do I find out that the hub itself is down?

Set `HEARTBEAT_URL` in `[env]` to a check in Healthchecks, with its period set to a few minutes, or a Push monitor in Uptime Kuma. Beszel calls it every minute, and that monitor alerts you when the calls stop.

### Can the hub use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, then set `APP_URL` in `fly.toml` and deploy. Alert links and new install commands use it.

## Links

- [Beszel website](https://beszel.dev)
- [Beszel source on GitHub](https://github.com/henrygd/beszel)
- [Agent installation](https://beszel.dev/guide/agent-installation)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
