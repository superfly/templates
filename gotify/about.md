Send yourself a push notification from any script with one REST call, on a small server of your own. [Gotify](https://gotify.net) is a free, open source notification server that you host yourself, and a simple self-hosted alternative to Pushover for Android users. Your scripts and services send it messages over HTTP, and they show up at once in the Gotify Android app and on its web page, where they stay until you delete them. The Android app gets messages over its own connection, with no Google push service in between.

This template runs Gotify on Fly.io with a disk for its messages and an HTTPS address, and creates your admin account with a generated password.

## What you can do with Gotify

- **Hear from your servers.** Send a message from a cron job, a deploy script or a backup with one `curl` line.
- **Keep every sender apart.** Give each app or script its own token and message list, and clear one without touching the rest.
- **Decide how loud each message is.** Pick a priority per message, so a failed backup makes a sound and a finished one stays quiet.
- **Keep a history.** Messages stay on the server until you delete them, so nothing is lost while your phone is off.
- **Let your AI agent check in.** Gotify's built-in MCP endpoint lets an agent send you a message when it finishes or needs you.
- **Add your family or team.** The admin adds users, and each person sees only the messages from their own apps.

## Gotify compared with other tools

### Gotify vs Pushover

Pushover is a hosted service with apps for Android, iPhone and desktop, sold as a one-time purchase on each platform. Gotify and its app are free, your messages stay on your own server, and that server is small enough to fit in Fly.io's Free plan. Pick Pushover if you use an iPhone or want nothing to run. Pick Gotify for a free, private server for your Android phone and browser.

### Gotify vs ntfy

ntfy is also free and self-hosted, and adds an iPhone app, shared topics, action buttons and attachments. Gotify is simpler: each sender gets a token, each person gets their own messages, and every message stays until you delete it. Pick ntfy if anyone has an iPhone or you want topics a whole team subscribes to. Pick Gotify for the simplest Android setup. Fly.io has a template for each.

## Hosting Gotify on Fly.io

Gotify is one small Go program that keeps users, tokens and messages in a SQLite database. The Android app holds a WebSocket open to the server and gets each message over it. This template runs Gotify on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. An open WebSocket counts as use, so the Machine runs while a phone or browser is connected, and stops when none is. The launch generates the admin password, and the app gets an HTTPS address from the first deploy, so the WebSocket works with no proxy to set up.

## Why run Gotify on Fly.io

- **It costs little while it waits.** With no phone or browser connected, the Machine stops and you pay mostly for its small disk. The next request starts it again.
- **WebSockets work as they are.** Gotify's docs list proxy settings to let its WebSocket through. Fly.io passes it with no setup.
- **Your messages are protected.** Alerts name your servers and errors, and the Volume that holds them is encrypted at rest.
- **Reachable from anywhere.** Any script on any server can send to its HTTPS address.

## After you deploy

1. Save the admin password from the deploy's first step and sign in as `admin`.
2. Under Apps, create an app, set its default priority to 5 and copy its token, which Gotify shows once.
3. Send a test with one `curl` line, then sign in to the Android app with your server's address.

The deploy notes below cover backups, updates and a lost password.

## Questions

### Is Gotify free?

Yes. Gotify is open source under the MIT license, with a free Android app and no paid edition. On Fly.io you pay only for the Machine and its Volume, and the Machine stops when nothing is connected.

### How much does it cost to self-host Gotify?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Gotify?

ntfy, if you want a self-hosted server with an iPhone app. Pushover, if you want a hosted service with nothing to run.

### Is there an iPhone app?

Not an official one. Gotify's Android app stays connected in the background, which iPhones don't allow without Apple's push service. If anyone uses an iPhone, look at ntfy.

### Do I lose messages while my phone is offline?

No. Gotify stores each message on the server, and the Android app fetches the ones it missed when it reconnects.

### Why does my phone show no notification?

A new app's default priority is 0, and the Android app shows no notification for that. Raise it under Apps: from 4 a message makes a sound, and from 8 it also vibrates.

### Can my family or team use it?

Yes. The admin adds a user for each person under Users, and each person sees only the messages from their own apps. Nobody else can sign up.

### Can my AI agent send me messages?

Yes. Gotify has a built-in MCP endpoint, so an agent that supports MCP can send you a message with an app token.

## Deploy Gotify on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you sign in, create an app and send your first message to your phone.

## Links

- [Gotify website](https://gotify.net)
- [Gotify source on GitHub](https://github.com/gotify/server)
- [Gotify docs](https://gotify.net/docs/)
- [Gotify for Android](https://github.com/gotify/android)
- [MCP endpoint](https://gotify.net/docs/mcp)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)

The [Gotify logo](https://github.com/gotify/logo) is by the Gotify project, under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. The original Go gopher was designed by [Renee French](http://reneefrench.blogspot.com/).
