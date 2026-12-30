Get a notification on your phone from any script, with one line of code and no account anywhere else. [ntfy](https://ntfy.sh) (said "notify") is a free, open source push notification server that you host yourself, and a self-hosted alternative to Pushover and Pushbullet. A script, a cron job or a server sends one HTTP request to a topic, such as `/backups`, and every phone and browser subscribed to that topic shows the message. There are ntfy apps for Android and iPhone, and a web app for your browser.

This template runs ntfy on Fly.io with a disk for its users and messages and an HTTPS address, locked so that only the users you create can send or read.

## What you can do with ntfy

- **Know when the job is done.** Add one `curl` line to a backup, a build or a long download, and your phone tells you when it finishes.
- **Route alerts from your other tools.** Uptime Kuma, Healthchecks, Home Assistant, GitHub Actions and many more can send to ntfy.
- **Make urgent things loud.** Set a message's priority, so a failed backup buzzes and a finished one stays quiet.
- **Act from the notification.** Add buttons that open a link or call an API, such as "Restart service".
- **Send more than text.** Attach a log file or a camera snapshot, add tags and emoji, or schedule a message for later.
- **Share a topic with your team.** Everyone who subscribes gets the same alerts on their own phone.

## ntfy compared with other tools

### ntfy vs Pushover

Pushover is a hosted service with its own apps, sold as a one-time purchase on each platform where you receive notifications. ntfy's apps are free on every platform, your messages and topics stay on your own server, and that server is small enough to fit in Fly.io's Free plan. Pick Pushover for a hosted service with nothing to run. Pick ntfy for a server you control, open source apps and no purchase per device.

### ntfy vs Gotify

Gotify is also free and self-hosted, with an Android app and a web page, and it keeps each message until you delete it. ntfy adds an iPhone app, topics that many people can subscribe to, action buttons, attachments and scheduled messages. Pick Gotify for the simplest Android-only setup. Pick ntfy if anyone on your team has an iPhone. Fly.io has a template for each.

## ntfy.sh or self-hosting

ntfy.sh is the public server run by ntfy's maker. You can use it without signing up, where a topic's name works like a password, and its paid plans add reserved topics, more messages and bigger attachments.

Self-hosting is free. You decide who can send and read, how long messages stay and how big attachments can be, and your messages stay on your own server. Running it yourself means a server that stays on, a disk for users and messages, and HTTPS for the phone apps. This template sets them up for you, with sign-in required from the start.

## Hosting ntfy on Fly.io

ntfy is one small Go program with three SQLite databases: users and tokens, recent messages and attachments, and the browsers that get background notifications. Android phones and browsers hold a connection open to it, so it has to keep running. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the databases and attachments. Nobody can send or read a message until you create a user, and the template has ntfy read each visitor's real address, so its rate limits slow down a noisy sender without blocking everyone else. The app gets an HTTPS address from the first deploy.

## Why run ntfy on Fly.io

- **Alerts come from outside your own network.** When your home or office connection fails, ntfy still runs, so a monitor somewhere else can still reach your phone.
- **Private from the start.** The template denies all access until you create users, so a stranger who guesses a topic gets nothing.
- **Rate limits count the real sender.** Fly.io passes each sender's address to ntfy, so one runaway script doesn't block the rest.
- **Messages and tokens are protected.** They sit on a Volume that is encrypted at rest.

## After you deploy

1. Create your admin user and a token for your scripts with the commands in the deploy's steps.
2. Send a test with one `curl` line, using that token.
3. Install the ntfy app on your phone, add your server's address and subscribe to your topic. On a computer, turn on background notifications in the web app, and messages show with its tab closed.

The deploy notes below cover iPhone delivery, backups, updates and your own domain.

## Questions

### Is ntfy free?

Yes. ntfy is open source under the Apache 2.0 and GPLv2 licenses, with free apps and no paid edition to self-host. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host ntfy?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to ntfy?

ntfy.sh, if you want the same service hosted. Pushover, if you want a hosted service with paid apps. Gotify, if everyone uses Android.

### Does it work on an iPhone?

Yes, with one setting in `fly.toml` that lets ntfy.sh wake the iPhone app through Apple's push service. Only a message ID and a hash of the topic pass through ntfy.sh, and the phone fetches the message itself from your server.

### What can send messages to ntfy?

Anything that can make an HTTP request: `curl`, a script in any language, a CI pipeline, or tools such as Uptime Kuma, Healthchecks and Home Assistant that support ntfy directly.

### Can I keep topics private?

Yes. Give each user or token access to the topics it needs, to read, to send, or both. A token for a backup script can send to one topic and nothing else.

### What happens while my phone is offline?

ntfy keeps each message for 12 hours, and the app fetches the ones it missed when it reconnects. You can make that longer.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change ntfy's address in `fly.toml`.

## Deploy ntfy on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your user, send a test from your terminal and watch it arrive on your phone.

## Links

- [ntfy website](https://ntfy.sh)
- [ntfy source on GitHub](https://github.com/binwiederhier/ntfy)
- [ntfy docs](https://docs.ntfy.sh)
- [Tools that work with ntfy](https://docs.ntfy.sh/integrations/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
