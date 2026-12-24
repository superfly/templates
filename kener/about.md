Kener is a status page you host yourself. It checks your websites, APIs, DNS and servers on a schedule and shows their uptime on a public page. You add monitors, post incidents and plan maintenance in a web dashboard. It is open source under the MIT license.

## What you can do with Kener

- Show customers what is up, with up to 90 days of history.
- Post an incident, add updates as you work on it, and mark it resolved.
- Announce maintenance ahead of time, once or on a repeating schedule.
- Give each product its own page, with its own monitors and logo.
- Get a message in Slack or Discord when a service goes down, and have Kener open the incident for you.

## Hosting Kener on Fly.io

Kener is one Node.js process on port 3000. It keeps monitors, results, incidents and accounts in a database, and it passes each check through a queue in Redis. When Redis is down, checks stop. Kener's docs give 512 MB of memory as the minimum and advise 1 GB for a small production site.

This template runs Kener on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database. It also creates the Redis database, from Upstash.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/account/signin` and create your admin account right away. The first person there becomes the admin, and then sign-up closes.
2. Under Monitors, select New Monitor and save it. Then set its type and URL under Configuration, or it checks nothing, and pick its page under Page Visibility. Delete the two sample monitors.
3. For alerts, add a webhook, Slack or Discord under Triggers, then an alert that uses it under Alerts. Without both, Kener stays silent.
4. Invitations, password resets and subscriber emails need your own mail server: set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` and `SMTP_FROM_EMAIL` with `fly secrets set`. For port 465, also set `SMTP_SECURE=1`.
5. To back up, open `fly ssh console` and run `sqlite3 /data/kener.sqlite.db ".backup /tmp/kener.db"`. Then run `fly ssh sftp get /tmp/kener.db` on your computer. Fly.io also snapshots the Volume daily and keeps each snapshot for 5 days.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Kener on Fly.io

- **Redis comes with it.** The launch creates the queue Kener needs, and Kener reaches it over a private network.
- **The status page is apart from your product.** An outage on your own servers doesn't take down the page that explains it.
- **Tokens for private APIs are encrypted at rest.** Kener saves the ones you give a monitor in its database, on an encrypted Volume.

## Questions

### Can the status page use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, change `ORIGIN` in `fly.toml` and deploy. Then change the site URL under Site Configurations. Kener refuses sign-ins and other forms at any address that isn't `ORIGIN`.

### Can I keep a monitor private?

Yes. Turn off its Visible switch under Monitors. Leaving it off every page isn't enough: its own page and badges stay public. Its checks and alerts keep running.

### Why does one failed check show as downtime?

A new monitor has a grace period of 1, so every failed check counts. Raise it in the monitor's general settings: with 3, Kener records downtime only after 3 failed checks in a row.

### Where do the checks run from?

From your Machine's region. A problem there can stop Kener along with anything it watches there, so pick a different region from your product's.

### What is left when I delete the app?

The Redis database. It keeps costing money until you run `fly redis destroy <name>`.

## Links

- [Kener website](https://kener.ing)
- [Kener source on GitHub](https://github.com/rajnandan1/kener)
- [Kener docs](https://kener.ing/docs/v4/getting-started/introduction)
- [Alerting](https://kener.ing/docs/v4/alerting/overview)
- [Upstash Redis on Fly.io](https://docs.fly.io/upstash/redis)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
