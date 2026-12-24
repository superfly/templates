Uptime Kuma is a monitoring tool you host yourself. It checks your websites, APIs, ports and databases on a schedule, alerts you through Slack, Telegram, Discord, email and more than 90 other services when one stops answering, and publishes status pages. Its author built it as a self-hosted tool like Uptime Robot, and it is open source under the MIT license.

## What you can do with Uptime Kuma

- Check an API with your own headers or token, as often as every 20 seconds, and get a message in Slack, Telegram or Discord when it returns a status you don't accept.
- Find out when a word disappears from a page, or a site stops answering.
- Find out that a cron job or a backup didn't run: the job calls a push URL, and the monitor goes down when the calls stop.
- Publish a status page on your own domain, with maintenance notices that also mute alerts.
- Check that a Postgres database or a Redis server answers, and get a warning before a TLS certificate expires.

## Hosting Uptime Kuma on Fly.io

Uptime Kuma is one Node.js process on port 3001, and its web page talks to it over a WebSocket. It keeps everything in one data folder: a SQLite database, uploads and screenshots. SQLite needs a local disk with file locks, so a network file system won't do. The checks run inside the server, so when it stops, the checks and the alerts stop too.

This template runs Uptime Kuma on one Machine that stays on, with a Volume for the data folder. It picks SQLite, so the first start skips the database page. There is nothing to generate at launch: Uptime Kuma makes its own key the first time it starts.

## After you deploy

1. Open the app and create the admin account right away. No setting creates it at launch, so until you do, anyone who opens the URL can.
2. Select Add New Monitor. Then add your alert channels under Settings > Notifications, and tick "Apply on all existing monitors" so every monitor uses them. Turn on two-factor sign-in under Security.
3. If you forget the password, open a shell on the Machine with `fly ssh console` and run `npm run reset-password`.
4. To update, change the image tag in `fly.toml` and run `fly deploy`. The new version changes the database, so take a snapshot first with `fly volumes snapshots create`. A deploy stops the checks for a few seconds.
5. The data folder is Uptime Kuma's one supported backup, and Fly.io snapshots the Volume every day.

## Why run Uptime Kuma on Fly.io

- **The checks don't sleep.** The template keeps the Machine running, so monitors run on their schedule whether or not anyone has the page open.
- **SQLite gets a local disk.** A Fly Volume is a slice of an NVMe drive in the same server as the Machine, with the file locks SQLite needs.
- **The backup it supports is the one Fly.io takes.** Uptime Kuma backs up as a whole data folder, and the Volume that holds it gets a snapshot every day.
- **The status page can use your domain.** Fly.io issues the certificate, so `status.example.com` works over HTTPS.

## Questions

### Where do the checks run from?

From the region your Machine runs in. For a check from somewhere else, Uptime Kuma's Globalping monitor runs it on community-hosted probes in a location you name.

### Can it tell me when a cron job didn't run?

Yes. A push monitor gives the job a URL to call each time it runs. When the calls stop, the monitor goes down and sends an alert.

### Can the status page use my own domain?

Yes. Add the domain in the status page's settings, point its DNS at the app and run `fly certs add <domain>`.

### Can it use MariaDB instead of SQLite?

Yes, but it can't move an existing SQLite database over. This template uses SQLite on the Volume.

### Can it watch Docker containers?

Not here. That monitor needs a Docker host's socket, and Uptime Kuma's docs warn against exposing an instance with that access to the internet.

## Links

- [Uptime Kuma website](https://uptime.kuma.pet)
- [Uptime Kuma source on GitHub](https://github.com/louislam/uptime-kuma)
- [Uptime Kuma docs](https://uptime.kuma.pet/docs/)
- [Status pages](https://uptime.kuma.pet/docs/Status-Page)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
