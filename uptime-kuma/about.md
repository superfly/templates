Find out that your site is down before your customers tell you. Uptime Kuma is a free, open source uptime monitor that you host yourself, and a popular self-hosted alternative to UptimeRobot and Better Stack. It checks your websites, APIs, servers and cron jobs on a schedule, alerts you on Slack, Telegram, Discord, email and more than 90 other services when one stops answering, and publishes status pages for your users. There are no plans, no per-monitor fees and no monitor limits: add as many as you need.

This template runs Uptime Kuma on Fly.io with a disk for its data and an HTTPS address, ready for your first monitor a few minutes after you choose Deploy.

## What you can do with Uptime Kuma

- **Know before your users do.** Check a site or an API every minute, or more often, with your own headers or token, and get a message when it returns a status you don't accept.
- **Catch a page that breaks quietly.** A keyword monitor alerts you when a word disappears from a page, even while the server still answers.
- **Notice the job that didn't run.** A cron job or a backup calls a push URL, and the monitor goes down when the calls stop.
- **Keep users informed.** Publish a status page on your own domain, with maintenance notices that also mute alerts.
- **Watch more than websites.** Check TCP ports, DNS records, and Postgres, MySQL and Redis servers, and get a warning before a TLS certificate expires.

## Uptime Kuma compared with other tools

### Uptime Kuma vs UptimeRobot

UptimeRobot is a hosted service, so there is nothing to run, and its paid plans can check from several regions, which catches outages that only part of the world sees. Its free plan checks every five minutes and caps the number of monitors, and shorter intervals and more monitors cost more. Uptime Kuma checks every minute by default, or more often, with no cap, from the region you run it in. Pick UptimeRobot for checks from around the world with nothing to look after. Pick Uptime Kuma for unlimited monitors, short intervals and your data on your own server.

### Uptime Kuma vs Better Stack

Better Stack combines uptime checks with incident management and on-call alerts, for teams that run production around the clock. Uptime Kuma is the simpler tool: monitors, alerts and status pages, with no seats to buy. If you need on-call rotas and phone calls, look at Better Stack. If you need to know when something is down and tell your users, Uptime Kuma does it for the cost of a small server.

### Uptime Kuma vs Gatus

Gatus is another self-hosted monitor. You describe its checks in a YAML file and keep it in Git, which suits teams that manage everything as code. Uptime Kuma is set up from its web page, with point-and-click monitors and notifications, which suits everyone else. Fly.io has a template for both.

## Hosting Uptime Kuma on Fly.io

Uptime Kuma is one Node.js server that keeps its SQLite database and uploads in one data folder, and it has to stay running to check anything. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. It chooses SQLite for you, so the first page you see is the one that creates your admin account. The app gets an HTTPS address from the first deploy, and Uptime Kuma's live dashboard works over it with no proxy to set up.

## Why run Uptime Kuma on Fly.io

- **The monitor never sleeps.** The Machine stays on, so checks run on schedule with no browser tab open.
- **Watch apps that aren't public.** Apps in one Fly.io organization share a private network, so Uptime Kuma can check internal services that have no public address.
- **Keep the monitor apart from what it watches.** Run it in a different region from your apps, and a problem in one region doesn't silence your alerts.
- **Your data is safe on disk.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can.
2. Add an alert channel, such as Slack or email, under Settings > Notifications. Turn on "Default enabled", so every monitor you add uses it.
3. Select Add New Monitor, enter a URL and save. The first check runs at once.
4. Create a status page and add the monitors you want your users to see.

The deploy notes below cover updates, backups and password resets.

## Questions

### Is Uptime Kuma free?

Yes. It is open source under the MIT license, with no paid edition and no limits on monitors or status pages. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Uptime Kuma?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Uptime Kuma?

UptimeRobot and Better Stack, if you want a hosted service. Gatus, if you want a self-hosted monitor configured in a file.

### How often can Uptime Kuma check my sites?

Every minute by default, and you can set a shorter interval for each monitor. To avoid an alert for a single slow response, set the monitor to retry two or three times before it reports a site down.

### Can the status page use my own domain?

Yes. Add the domain in the status page's settings, run `fly certs add <domain>`, and point its DNS at the app.

### Can my team use it?

Uptime Kuma has one admin account. Most teams share it, send alerts to a team channel, and give everyone else a status page.

### Is my data safe?

Your monitors, history and the tokens you give them stay on your own Volume, encrypted at rest, and only your admin account can sign in. Turn on two-factor sign-in under Settings > Security for more protection.

## Deploy Uptime Kuma on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your admin account and add your first monitor, on a server that is yours.

## Links

- [Uptime Kuma website](https://uptime.kuma.pet)
- [Uptime Kuma source on GitHub](https://github.com/louislam/uptime-kuma)
- [Uptime Kuma docs](https://uptime.kuma.pet/docs/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
