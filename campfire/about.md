Give your team a chat room without a bill for every person in it. [Campfire](https://once.com/campfire) is a free, open source group chat that you host yourself, and a simple self-hosted alternative to Slack. It's made by 37signals, the company behind Basecamp. You get rooms, direct messages, file sharing, search and bots, in an app that people understand in a minute. There are no seats to buy and no plan that hides your old messages.

This template runs Campfire on Fly.io with a disk for your messages and an HTTPS address. A few minutes after you choose Deploy, you create your account and send your team one link to join.

## What you can do with Campfire

- **Bring the whole team in with one link.** Copy the join link and send it. Each person picks a name and a password, and they're in.
- **Open a room for each topic.** Make rooms for everyone, private rooms for the people you pick, and direct messages for the rest.
- **Find what somebody said last year.** Search covers your whole history, with no cutoff.
- **Share files where you talk.** Drop in pictures, videos and documents, with previews in the chat.
- **Leave Slack with your history.** An admin can import a Slack export, or a Discord export made with DiscordChatExporter.
- **Let your tools speak up.** A script can post to a room over HTTP, and a bot can answer when someone mentions it.

## Campfire compared with other tools

### Campfire vs Slack

Slack has threads, huddles, workflows and a huge directory of app integrations, and it's the right tool for a company that lives in them. It's priced per person, and its free plan shows only the last 90 days of messages. Campfire has the parts that small teams use all day, keeps every message, and costs the same for five people or fifty. Pick Slack if you depend on its integrations or on chat with other companies. Pick Campfire if you want calm, quick chat that belongs to you, on a server small enough to fit in Fly.io's Free plan.

### Campfire vs Discord

Discord is free, with excellent voice and video, and it's made for public communities. Your team's talk sits on Discord's servers, next to everyone's gaming groups. Campfire is one private space for one team, with your own logo and address. Pick Discord for voice and an open community. Pick Campfire for work.

### Campfire vs Mattermost

Mattermost is another self-hosted chat, closer to Slack, with threads, channels, playbooks and paid editions for larger companies. It asks more of the person who runs it, starting with a PostgreSQL database. Campfire is one container with everything inside, and very little to set up. Pick Mattermost for a big organization with many rules. Pick Campfire when simple is the point.

## Hosting Campfire on Fly.io

Campfire comes as one container that holds the web app, its background jobs and a small Redis. Messages live in a SQLite database and uploads in a folder. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for both. It also gives Campfire each visitor's real address, so a ban or a sign-in limit applies to one network and not to every visitor.

## Why run Campfire on Fly.io

- **Messages arrive live.** Campfire sends them over WebSockets, and Fly.io's proxy passes them through and keeps quiet rooms connected.
- **Near your team.** Choose a region close to the people who chat.
- **A disk beside the app.** The Volume is on a fast drive in the same server as the Machine, which suits SQLite.
- **Private talk stays private.** Messages and files are encrypted at rest, on a Volume that only your app uses. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the address can.
2. Add your name, a picture and your team's logo in the account settings.
3. Copy the join link and send it to your team.
4. Create a room or two, such as one for work and one for lunch plans, and say hello.

The deploy notes below cover push notifications, email, updates and backups.

## Questions

### Is Campfire free?

Yes. 37signals once sold it, and it's now open source under the MIT license, with every feature included. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host Campfire?

{cost} The price covers one small Machine and a Volume, however many people chat. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Campfire?

Slack or Microsoft Teams, if you want a hosted service. Mattermost, if you want a self-hosted copy of the Slack way of working. Tuwunel, a server for the Matrix network, if you want end-to-end encryption or chat across organizations.

### Can I import my Slack history?

Yes. Export your workspace from Slack, then import the file as an admin. Slack decides what the export holds: on most plans, that's public channels only.

### Who can join?

Anyone with the join link, and members can see that link. If it gets out, an admin makes a new one in the account settings and removes the people who shouldn't be there.

### Is there a Campfire phone app?

It works in the phone's browser, and you can install it as a web app from there. Push notifications need a pair of keys on the server first, and the deploy notes show how to add them.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set the new address in the settings file, as the deploy notes show, so links in emails use it.

## Deploy Campfire on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later your team is in the same room, and nobody counts seats.

## Links

- [Campfire website](https://once.com/campfire)
- [Campfire source on GitHub](https://github.com/basecamp/once-campfire)
- [Campfire configuration](https://github.com/basecamp/once-campfire/blob/main/docs/configuration.md)
- [Email setup](https://github.com/basecamp/once-campfire/blob/main/docs/email.md)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
