Uptime Kuma is a monitoring tool you host yourself. It checks your websites, APIs, ports and databases on a schedule, alerts you through Slack, Telegram, Discord, email and more than 90 other services when one stops answering, and publishes status pages. It is open source under the MIT license.

## What you can do with Uptime Kuma

- Check an API with your own headers or token every minute, or more often, and get a message when it returns a status you don't accept.
- Find out when a word disappears from a page, or a site stops answering.
- Find out that a cron job or a backup didn't run: the job calls a push URL, and the monitor goes down when the calls stop.
- Publish a status page on your own domain, with maintenance notices that also mute alerts.
- Check that a Postgres database or a Redis server answers, and get a warning before a TLS certificate expires.

## Hosting Uptime Kuma on Fly.io

Uptime Kuma is one Node.js process on port 3001, and its web page talks to it over a WebSocket. It keeps everything in one data folder: a SQLite database, uploads and screenshots. SQLite needs a local disk with file locks, so a network file system won't do. The checks run inside the server, so when it stops, the checks and the alerts stop too.

This template runs Uptime Kuma on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. It picks SQLite, so the first start skips the database page.

## After you deploy

1. Open the app and create the admin account right away. No setting creates it at launch, so until you do, anyone who opens the URL can.
2. Select Add New Monitor. Add your alert channels under Settings > Notifications, and tick "Default enabled" for the monitors you add later and "Apply on all existing monitors" for the ones you have. Turn on two-factor sign-in under Security.
3. To reset a forgotten password, run `npm run reset-password` in `fly ssh console`.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. A deploy stops the checks for a few seconds.
6. Uptime Kuma's one supported backup is a copy of its data folder. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.

## Why run Uptime Kuma on Fly.io

- **The checks don't sleep.** The Machine stays on, so monitors run on their schedule whether or not anyone has the page open.
- **SQLite gets a local disk.** The Volume is on an NVMe drive in the same server as the Machine.
- **Monitor credentials sit on an encrypted disk.** The tokens and passwords you give your monitors are on a Volume encrypted at rest.

## Questions

### Where do the checks run from?

From the region your Machine runs in, so a problem in that region can stop the monitor along with the apps it watches there. For another location, its Globalping monitor uses community-hosted probes.

### Why do I get alerts when the site is up?

A new monitor starts with 0 retries, so one failed check sends an alert. Set retries to 2 or 3 in the monitor's settings.

### Can my team have accounts, and is there an API?

No. Uptime Kuma has one admin account, and you add monitors in its web page. An API for monitors is the project's most requested open issue.

### Can the status page use my own domain?

Yes. Add the domain in the status page's settings, point its DNS at the app and run `fly certs add <domain>`.

### Can it use MariaDB instead of SQLite?

Yes, but it can't move an existing SQLite database over.

## Links

- [Uptime Kuma website](https://uptime.kuma.pet)
- [Uptime Kuma source on GitHub](https://github.com/louislam/uptime-kuma)
- [Uptime Kuma docs](https://uptime.kuma.pet/docs/)
- [Status pages](https://uptime.kuma.pet/docs/Status-Page)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
