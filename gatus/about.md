Know the moment a site or API breaks, and give your users a status page that updates itself. Gatus is a free, open source uptime monitor and status page that you set up in one YAML file, and a self-hosted alternative to UptimeRobot and Atlassian Statuspage for developers who keep their setup in Git. It checks your websites, APIs, DNS records and TCP ports on a schedule, tests each answer against the conditions you write, alerts you on Slack, Discord, PagerDuty, Telegram and more, and shows the results on a public page.

This template runs Gatus on Fly.io with a disk for its history and an HTTPS address, already checking the website you name at launch.

## What you can do with Gatus

- **Test the answer, not just the ping.** Check the status code, the response time or a field in a JSON reply, so a site that answers with an error page still counts as down.
- **Renew before it expires.** Get a warning before a TLS certificate or a domain name runs out.
- **Give customers a status page.** It updates itself from your checks, with announcements for outages and maintenance at the top.
- **Alert the right people.** Send failures to Slack, Discord, PagerDuty, Telegram, email or a webhook, each with its own threshold.
- **Catch the job that didn't run.** A nightly job reports to Gatus when it finishes, and Gatus alerts you when the reports stop.
- **Review monitoring like code.** Every check lives in `config.yaml`, so a new one can go through a pull request.

## Gatus compared with other tools

### Gatus vs UptimeRobot

UptimeRobot is a hosted monitor with a point-and-click dashboard, and its paid plans check from several regions. Its free plan checks every five minutes and caps the number of monitors. Gatus checks as often as you set, with no cap, and tests each answer against conditions you write, on a server small enough to fit in Fly.io's Free plan. Pick UptimeRobot for checks from around the world with nothing to run. Pick Gatus for detailed checks, short intervals and monitoring you keep in Git.

### Gatus vs Atlassian Statuspage

Statuspage is a hosted status page with a full incident workflow and email subscribers, priced by subscribers and team members. Someone, or another tool, has to tell it when something breaks. Gatus builds its page from its own checks, so the page turns red the moment a check fails, with nobody to post the update. Pick Statuspage for a large audience and a formal incident process. Pick Gatus for a page that runs itself.

### Gatus vs Uptime Kuma

Both are free and self-hosted. Uptime Kuma is set up from its web page, with point-and-click monitors, which suits people who would rather not edit a file. Gatus has no web editor: everything is in YAML, which suits teams that manage their setup as code. Fly.io has a template for each.

## Gatus.io or self-hosting

The makers of Gatus also sell it as a hosted service at [gatus.io](https://gatus.io), with a free trial. There is no server to run, and status pages are ready to share.

Self-hosting is free under the Apache 2.0 license. Your checks and their history stay on your own server, and your checks can reach services on your private network. Running it yourself usually means a server, a disk for the history, HTTPS and a place for your config. This template sets them up for you.

## Hosting Gatus on Fly.io

Gatus is one small Go program with no accounts and no database to manage: every check and alert lives in `config.yaml`. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the check history in SQLite, so the history survives restarts and deploys. The launch asks for one website and writes a starter `config.yaml` that checks it every minute, along with the status page itself. The app gets an HTTPS address from the first deploy, so the status page is ready to share.

## Why run Gatus on Fly.io

- **Your status page stays up when your servers don't.** It runs at its own address, apart from the services it reports on.
- **Check what isn't public.** Apps in one Fly.io organization share a private network, so Gatus can check internal services that have no public address.
- **Alert keys stay out of the file.** Webhook URLs go in Fly.io secrets, encrypted in a vault, and `config.yaml` holds only their names.
- **A new check is one deploy.** Edit the file, run `fly deploy`, and the new check runs on the next start.

## After you deploy

1. Open the app. Your site's first result shows within a minute.
2. Add your other sites and an alert channel to `config.yaml`, then run `fly deploy`.
3. Share the status page with your users, or put it on your own domain.

The deploy notes below cover the config after a dashboard launch, alerts, a password for the page, updates and backups.

## Questions

### Is Gatus free?

Yes. Gatus is open source under the Apache 2.0 license, with no paid edition to self-host and no limit on the number of checks. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Gatus?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Gatus?

UptimeRobot, if you want a hosted monitor. Atlassian Statuspage, if you want a hosted status page for a large audience. Uptime Kuma, if you want a self-hosted monitor that you set up in a web page.

### Can I put a password on the status page?

Yes. Add a username and a password hash under `security` in `config.yaml` and deploy. The deploy notes give the commands. Without one, anyone with the URL can see the page.

### Can Gatus check services that aren't public?

Yes. Apps in the same Fly.io organization share a private network, so Gatus can check their private addresses. A job on any server can also report to Gatus over HTTPS when it runs.

### Where do the checks run from?

From the region you choose at launch. Pick one away from the services you watch. Gatus can also test its own connection first and skip its checks while that connection is down, so a network problem doesn't look like an outage.

### Can Gatus alert me by email?

Yes, with your own mail server's settings under `alerting.email`. Slack, Discord, Telegram, PagerDuty and webhooks need only a URL or a token.

### Can the status page use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Gatus needs no change.

## Deploy Gatus on Fly.io

Choose Deploy, enter the website to watch and pick a region. Fly.io creates the Machine, the Volume and the HTTPS address, and Gatus starts checking your site right away. Then add the rest of your sites to one file.

## Links

- [Gatus website](https://gatus.io)
- [Gatus source on GitHub](https://github.com/TwiN/gatus)
- [Configuration reference](https://github.com/TwiN/gatus#configuration)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
