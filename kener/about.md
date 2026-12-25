Keep your users informed when something breaks, without paying per subscriber. Kener is a free, open source status page and uptime monitor that you host yourself, and a self-hosted alternative to Atlassian Statuspage and Instatus. It checks your websites, APIs, DNS and servers on a schedule, shows their uptime on a public page, and gives you a dashboard to post incidents, plan maintenance and run separate pages for each product.

This template runs Kener on Fly.io with its database, the Redis queue it needs and an HTTPS address, ready for your first monitor a few minutes after you choose Deploy.

## What you can do with Kener

- **Show what's up at a glance.** Each monitor gets a bar of daily uptime, with up to 90 days of history and response times.
- **Tell the story of an outage.** Post an incident, add updates as you work on it, and mark it resolved, all on the public page.
- **Warn people before maintenance.** Schedule a window once or on a repeating schedule, so nobody mistakes planned work for an outage.
- **Run a page per product.** Give each product its own status page, with its own monitors and logo, from one install.
- **Let Kener open the incident.** When a service goes down, Kener can message Slack, Discord or a webhook and create the incident for you.
- **Show uptime anywhere.** Embed a monitor's badge in your README, docs or app.

## Kener compared with other tools

### Kener vs Atlassian Statuspage

Statuspage is the hosted status page many large companies use, with plans priced by subscribers and team members. It shows what you or your tools tell it, so it needs monitoring from somewhere else. Kener checks your services itself and puts the results on the page, with incidents and maintenance on top, for the cost of a small server and its Redis. Pick Statuspage for a large subscriber list and a formal incident process. Pick Kener for a branded page that monitors itself.

### Kener vs Instatus

Instatus is a hosted status page with built-in monitors and flat plans with no charge per seat, and its free plan covers a first page with a handful of monitors. A custom domain and more monitors come with its paid plans. Kener gives you custom domains, as many monitors as your server can run and as many pages as you like, with your data on your own server.

### Kener vs Uptime Kuma

Uptime Kuma is a monitor first: point-and-click checks, alerts to more than 90 services and simple status pages. Kener is a status page first, with an incident timeline, scheduled maintenance and a page for each product. If your main audience is you, Uptime Kuma fits. If it's your customers, Kener does. Fly.io has a template for each.

## Hosting Kener on Fly.io

Kener is a Node.js app that keeps monitors, results, incidents and accounts in a database, and runs every check through a queue in Redis. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database. It also creates the Redis database on Upstash, connected over your organization's private network, and generates the secret key that signs sessions and API keys. The app gets an HTTPS address from the first deploy, and the first person to open the sign-in page becomes the admin.

## Why run Kener on Fly.io

- **Redis comes with it.** The launch creates the queue that Kener needs and connects it privately, so there is nothing else to set up.
- **Your status page stays up when your product doesn't.** It runs apart from your own servers, so an outage there doesn't take down the page that explains it.
- **Pick a region away from your product.** Kener checks from the region you choose, so a problem in your product's region doesn't silence it.
- **Tokens stay protected.** The tokens you give monitors for private APIs sit on a Volume that is encrypted at rest.

## After you deploy

1. Open the sign-in page and create your admin account right away. Sign-up closes after the first account.
2. Add a monitor, set its type and URL, and show it on your home page.
3. Add a Slack, Discord or webhook trigger and an alert that uses it, so outages reach you.

The deploy notes below cover email, backups, updates and your own domain.

## Questions

### Is Kener free?

Yes. Kener is open source under the MIT license, with no paid edition, no subscriber limit and no charge per seat. On Fly.io you pay for the Machine, its Volume and the Redis database.

### How much does it cost to self-host Kener?

The software costs nothing, so the cost is the server, the disk and Redis, all billed by Fly.io. This page shows that monthly cost before you deploy. The template uses Upstash's fixed Redis plan, because Kener's queue sends Redis a steady stream of commands that would cost more on pay-as-you-go.

### What are the alternatives to Kener?

Atlassian Statuspage and Instatus, if you want a hosted status page. Uptime Kuma or Gatus, if you want a self-hosted monitor with a simpler page.

### Can people subscribe to updates?

Yes. Visitors can subscribe to incident and maintenance emails once you add your mail server's settings or a Resend key. Until then, Kener sends no email.

### Can I keep some monitors private?

Yes. Turn off a monitor's Visible switch, and it keeps checking and alerting without showing on any public page.

### Can the status page use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Kener's address in `fly.toml` and in its site settings. The deploy notes give the steps.

### Can my team help run it?

Yes. Once email is set up, invite teammates from the dashboard, and each gets an account of their own. Sign-up stays closed to everyone else.

## Deploy Kener on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, Redis and the HTTPS address. A few minutes later you create your admin account, add your first monitor and share a status page that is yours.

## Links

- [Kener website](https://kener.ing)
- [Kener source on GitHub](https://github.com/rajnandan1/kener)
- [Kener docs](https://kener.ing/docs/v4/getting-started/introduction)
- [Alerting in Kener](https://kener.ing/docs/v4/alerting/overview)
- [Upstash Redis on Fly.io](https://docs.fly.io/upstash/redis)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
