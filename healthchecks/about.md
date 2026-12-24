Find out the night your backup doesn't run, not the day you need it. Healthchecks is a free, open source monitor for cron jobs and scheduled tasks, and the self-hosted version of Healthchecks.io, a popular alternative to Cronitor. Each job calls its own ping URL when it runs, and Healthchecks alerts you on Slack, Microsoft Teams, PagerDuty, ntfy or a webhook when a call doesn't come on time. People use it for backups, reports, certificate renewals and anything else that fails silently.

This template runs Healthchecks on Fly.io with a disk for its database and an HTTPS address, ready for your first check a few minutes after you choose Deploy.

## What you can do with Healthchecks

- **Catch the job that never ran.** Give each check a schedule, and Healthchecks alerts you when its ping is late.
- **Catch the job that failed.** Add the script's exit status to the ping URL, and a failure alerts you at once.
- **See how long each run takes.** Send a start ping too, and Healthchecks records the run time, or tells you the job never finished.
- **Read the error without logging in to the server.** Send the end of a script's output with its ping, and it sits next to the alert.
- **Use the schedule you already have.** Paste a cron expression, set its time zone and a grace time for jobs that run late.
- **Keep teams apart.** Group checks into projects, each with its own members and alert channels.

## Healthchecks compared with other tools

### Healthchecks vs Cronitor

Cronitor, now called Monitor.io, is a hosted monitor for cron jobs, websites and APIs in one place. Its free plan covers a handful of monitors, and paid plans are billed per monitor. Self-hosted Healthchecks has no charge per check, so a hundred jobs cost the same as one, on a server small enough to fit in Fly.io's Free plan. Pick Cronitor for one hosted tool that also watches your websites. Pick Healthchecks for many jobs at a flat cost, with the data on your own server.

### Healthchecks vs Uptime Kuma

Uptime Kuma can also watch a job through a push URL, next to its website checks. Healthchecks is built for jobs: cron schedules with time zones, grace times, start and failure pings, run times and the script's output with each ping. If you have many websites and a few jobs, Uptime Kuma covers both. If the jobs are what matter, Healthchecks does more for them. Fly.io has a template for each.

## Healthchecks.io or self-hosting

Healthchecks.io is the hosted service from the makers of Healthchecks. Its free plan covers 20 jobs, and its paid plans add more checks, team members, and SMS and WhatsApp alerts. It also sends email for you. See its [pricing page](https://healthchecks.io/pricing/).

Self-hosting is free under the BSD license, with no limit on checks, projects or team members, and your job names, schedules and output stay on your own server. Chat and webhook alerts work right away; email alerts need a mail server of your own. Running it yourself means a web app, a background process that sends the alerts, a database and HTTPS. This template sets them up for you.

## Hosting Healthchecks on Fly.io

Healthchecks is a Python web app with a second process, `sendalerts`, that looks for late jobs and sends the alerts. This template runs both on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database. The launch generates the secret key, sets the app's address so every ping URL points to it, and closes sign-up, so only the accounts you create can get in. The app gets an HTTPS address from the first deploy, so any job, anywhere, can reach its ping URL.

## Why run Healthchecks on Fly.io

- **It isn't on the server that runs the jobs.** When that server dies, Healthchecks is still up to tell you.
- **It never sleeps.** The Machine stays on, so a missed ping turns into an alert on time.
- **Any job can reach it.** A laptop, a server behind a firewall or a CI pipeline can call its public HTTPS ping URL.
- **Your job output is protected.** The output your scripts send sits on a Volume that is encrypted at rest.

## After you deploy

1. Create your admin account with the command from the deploy's steps, then sign in.
2. Add a check, set its schedule, and add its ping URL to the end of your job.
3. Under Integrations, add Slack, Microsoft Teams, PagerDuty, ntfy or a webhook, and remove your email address until a mail server is set up.

The deploy notes below cover email, backups, updates and your own domain.

## Questions

### Is Healthchecks free?

Yes. Healthchecks is open source under the BSD 3-clause license, and the self-hosted version has no limit on checks or team members. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Healthchecks?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Healthchecks?

Healthchecks.io, if you want the same tool hosted. Cronitor, if you want one hosted tool for jobs and websites. Uptime Kuma, if you mostly watch websites and have a few jobs.

### How does a job report in?

With one HTTP request at the end of the script, such as `curl -fsS -m 10 --retry 5 https://<app>.fly.dev/ping/<uuid>`. Healthchecks shows the exact line for each check, and its docs have examples for shell, Python, Node.js, PowerShell and more.

### Can it check that my website is up?

No, it waits for pings from your jobs. For websites, use an uptime monitor such as Uptime Kuma or Gatus, which Fly.io also has templates for.

### Do I need a mail server?

Not to start. Slack, Teams, PagerDuty, ntfy and webhook alerts work right away. Email alerts, monthly reports and team invites need your mail server's settings.

### Can my team use it?

Yes. Create a project for each team and invite people to it once email is set up, or create their accounts from a shell.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and add the new address to `fly.toml`. The deploy notes give the steps.

## Deploy Healthchecks on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account, add your first check and put its ping URL at the end of your backup script.

## Links

- [Healthchecks website](https://healthchecks.io)
- [Healthchecks source on GitHub](https://github.com/healthchecks/healthchecks)
- [Healthchecks.io pricing](https://healthchecks.io/pricing/)
- [Monitoring cron jobs](https://healthchecks.io/docs/monitoring_cron_jobs/)
- [Settings for self-hosting](https://healthchecks.io/docs/self_hosted_configuration/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
