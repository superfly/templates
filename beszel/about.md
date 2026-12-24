See every server you run on one screen, and hear about a full disk before it takes a site down. Beszel is a free, open source server monitor that you host yourself, a light alternative to Datadog and Netdata for people with a handful to a few dozen machines. A small agent on each server reports to a hub, and the hub charts CPU, memory, disk, network and Docker containers, keeps the history, and alerts you when a value crosses your limit.

This template runs the Beszel hub on Fly.io with a disk for its history and an HTTPS address, so your first server can report in a few minutes after you choose Deploy.

## What you can do with Beszel

- **Watch all your servers in one table.** CPU, memory, disk and network for each, with charts of the past days and weeks.
- **See which container is the problem.** Beszel tracks CPU, memory and network for each Docker or Podman container.
- **Get warned before it breaks.** Alerts on Slack, Discord, Telegram, ntfy, email and more when a server goes offline, a disk fills up or the load stays high.
- **Watch the hardware too.** Temperatures, GPU load and failed systemd services, where the server reports them.
- **Share with your team.** Give teammates their own accounts, read-only if you like, or sign in with an OAuth provider.
- **Use your own scripts.** A REST API reads and updates the same data.

## Beszel compared with other tools

### Beszel vs Datadog

Datadog is a hosted platform for metrics, logs, traces and much more, billed per host and per product. Beszel covers the basics most small teams check every day: resources, containers and alerts, with no charge per server, on a hub small enough to fit in Fly.io's Free plan. Pick Datadog for full observability across a large fleet. Pick Beszel for a clear view of your servers at the cost of one small app.

### Beszel vs Netdata

Netdata collects detailed metrics every second and has rich dashboards. Its cloud's free plan covers a few connected servers, and its paid plans are billed per server. Beszel is lighter: a small agent, the numbers most people actually look at, and no per-server charge. Pick Netdata for deep, second-by-second detail. Pick Beszel for a simple dashboard that stays out of the way.

### Beszel vs Grafana and Prometheus

Prometheus and Grafana can chart anything, after you set up exporters, write queries and build dashboards. Beszel works the moment its agent starts, with the charts already made. If you want to build your own views, Fly.io has a Grafana template too.

## Hosting Beszel on Fly.io

Beszel has two parts: the agent, which you install on each server you watch, on Linux, macOS, Windows or FreeBSD, and the hub, one program with a SQLite database that has to stay on to collect numbers and send alerts. This template runs the hub on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the hub's key. The launch creates your admin account from the email and password you enter, and sets the hub's address so every install command points to it. The agents connect out to the hub over HTTPS, so your servers need no open port.

## Why run Beszel on Fly.io

- **The hub isn't on a server it watches.** When one of your servers goes down, the hub is still up to tell you.
- **No open ports on your servers.** Each agent connects out to the hub's HTTPS address, which works from behind a firewall or a home router.
- **It stays on.** The Machine never sleeps, so history has no gaps and alerts go out on time.
- **The hub's key is protected.** Agents trust your hub by its key, which sits on a Volume that is encrypted at rest.

## After you deploy

1. Sign in with the email and password from the launch, and turn on the trusted proxy setting that the deploy's steps show.
2. Select Add System, enter your server's name and address, and copy the install command for Docker or Linux. Save the system, then run the command on your server.
3. Turn on alerts with the bell next to each system, and add where they go under Settings.

The deploy notes below cover backups, updates and your own domain.

## Questions

### Is Beszel free?

Yes. Beszel is open source under the MIT license, with no paid edition and no limit on servers or users. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Beszel?

The software costs nothing, so the cost is the hub's server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Beszel?

Datadog or Netdata, if you want a hosted platform with more detail. Grafana with Prometheus, if you want to build your own dashboards.

### Do I have to open a port on my servers?

No. The install command gives the agent the hub's address and a token, and the agent connects out over HTTPS.

### Can Beszel run commands on my servers?

No. The agent sends numbers and gives the hub no shell. People who can see a system can read its container logs, and one setting hides them.

### How much does the agent slow my servers down?

Very little. The agent is one small program that reads the numbers your system already keeps, and Beszel is built to be lighter than the better-known tools.

### Can I monitor servers at home or on other clouds?

Yes. Any server that can reach the hub's HTTPS address can report to it, wherever it runs.

### Can the hub use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the hub's address in `fly.toml`. New install commands then use it.

## Deploy Beszel on Fly.io

Choose Deploy, enter the admin email and password, and pick a region. Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you run one command on your first server and watch its charts fill in.

## Links

- [Beszel website](https://beszel.dev)
- [Beszel source on GitHub](https://github.com/henrygd/beszel)
- [Agent installation](https://beszel.dev/guide/agent-installation)
- [Notifications](https://beszel.dev/guide/notifications/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
