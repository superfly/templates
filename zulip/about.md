Come back from a day off and catch up in ten minutes. [Zulip](https://zulip.com) is team chat where every conversation has a topic, so you read the three threads that need you and skip the other forty. It is free, open source, and a self-hosted alternative to Slack that keeps your whole message history on your own server.

This template runs Zulip on Fly.io with its database, its cache and its job queue already connected, on an HTTPS address that your team can open from anywhere.

## What you can do with Zulip

- **Read by topic, not by scroll.** Each message in a channel belongs to a topic, such as "Friday launch" or "new laptop for Ana". Open one and you have the whole conversation, with nothing else in between.
- **Work across time zones.** Someone in Lisbon answers a topic hours after it began in Denver, and the answer lands where the question is. Nobody has to be online at the same moment.
- **Find the decision from last spring.** Search every message your team has written, by word, person, channel or date. Your history has no cut-off.
- **Talk like engineers do.** Code blocks with syntax colors, LaTeX math, tables, polls, to-do lists and quotes work in every message.
- **Bring your tools in.** GitHub, Jira, Grafana and many more services post into a topic of their own, and a simple API takes care of the rest.
- **Work with guests.** Invite a client or a contractor to one channel. They see that channel and none of the others.

## Zulip compared with other tools

### Zulip vs Slack

Slack is the one everybody knows, with a huge app directory and calls built in. Its free plan shows only the last 90 days of messages, and paid plans are priced per person. In Slack, a thread hides under one message in a busy channel. In Zulip, topics are the way you read. Pick Slack if you depend on its apps or share channels with other companies. Pick Zulip if your team drowns in channels, or if you want to keep everything you write.

### Zulip vs Mattermost

Mattermost looks and works much like Slack, on your own server, with playbooks for incidents in its paid plans. People feel at home in it on the first day. Zulip takes a day longer to learn, and pays that back each time somebody catches up. Pick Mattermost if you want Slack's layout. Pick Zulip if you want calmer reading. Fly.io has a template for each.

### Zulip vs Microsoft Teams

Teams comes with Microsoft 365 and is strong at meetings, calendars and Office files. Its chat is one part of a large suite. Zulip does chat, and starts a video call in the tool you choose. Pick Teams if your company lives in Outlook and Word. Pick Zulip if long written discussions are where your work happens.

### Zulip vs Campfire

Campfire, from the makers of Basecamp, is a small group chat with rooms, direct messages and little to set up. It has no topics. Pick Campfire for a handful of people who want one simple room. Pick Zulip when there are more conversations than one person can follow. Campfire is a Fly.io template too.

## Zulip Cloud or self-hosting

The company behind Zulip hosts it for you on Zulip Cloud, with updates, email and phone notifications done for you. Its free plan searches a limited number of messages, and paid plans are priced per person. See the [Zulip pricing page](https://zulip.com/plans/).

Self-hosted Zulip is the same software with every feature, and no limit on history. You look after the server, and you connect a mail service for invitations. You can also change your mind: Zulip has an export and an import for moving in both directions.

## Hosting Zulip on Fly.io

Zulip is more than one program, and that is the part that makes people give up on hosting it. This template runs Zulip's official server image together with the four services it needs, all on one VM that stays on, which Fly.io calls a Machine. Messages, accounts and uploaded files are on a disk of their own, a Volume, which grows when it fills up. The launch makes the passwords and prepares the database.

## Why run Zulip on Fly.io

- **Five services, one deploy.** The app, the database, the queue and two caches start together and find each other. There is no server to install them on.
- **The cache is closed.** Zulip's cache has to be kept private, because whoever can write to it can run code in Zulip. Here only Zulip itself can reach it.
- **Nobody else can claim your server.** The first organization needs a one-time link that only you can print.
- **Close to your team.** Pick one of many regions, and keep your conversations in the part of the world you choose.
- **A bill that doesn't count heads.** Fly.io charges for the server, not the number of people, so guests and part-timers add nothing to it.

## After you deploy

1. Run the command that the launch shows, and open the link it prints. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Name your organization and make your owner account.
3. Connect a mail service, so that people can confirm their address.
4. Invite the team, and start your first topic.

The deploy notes below cover email, phone notifications, updates and backups.

## Questions

### Is Zulip free?

Yes. Zulip is open source under the Apache 2.0 license, and a self-hosted server has all of its features. Phone notifications go through Zulip's own service, which is free for up to 10 users and for many communities, and paid for larger companies.

### How much does it cost to self-host Zulip?

{cost} The price covers the Machine and the disk that holds messages and files. It doesn't change when you invite more people, until they need a larger Machine. Two things are outside this price. One is a mail service, and many have a free plan that is enough for a small team. The other is phone notifications, which Zulip sells per person to companies with more than 10 users.

### Can I import my Slack history?

Yes. Zulip has import tools for Slack, Mattermost, Microsoft Teams and Rocket.Chat, which bring over channels, people and messages. Zulip's [help center](https://zulip.com/help/import-from-slack) explains the steps for Slack. Import first, on a new server, because an import makes its own organization.

### Does Zulip have apps for phones and computers?

Yes. There are [apps](https://zulip.com/apps/) for iPhone, Android, Windows, macOS and Linux. Type your own server's address when the app asks for the organization. It works in the browser too. Phones get notifications after you register the server with Zulip, and the deploy notes have the commands.

### Can Zulip make video calls?

It adds a button that starts a call in another tool, such as Jitsi, Zoom or BigBlueButton. The link appears in the topic, so the notes and the call stay together.

### Who can read the messages?

The messages are in your own database on an encrypted disk, and only people with an account in your organization can open Zulip. Private channels and direct messages show only to the people in them. Whoever runs the server can reach the database, as with any self-hosted app.

### What are the alternatives to Zulip?

Slack, for its app directory and shared channels. Mattermost, for Slack's layout on your own server. Microsoft Teams, for companies on Microsoft 365. Campfire, for one simple room with nothing to configure.

## Deploy Zulip on Fly.io

Choose Deploy, enter your email address, pick a region close to your team, and Fly.io starts Zulip with its database, its disk and an HTTPS address. Open your one-time link, name the organization, and give your first conversation a topic.

## Links

- [Zulip website](https://zulip.com)
- [Zulip help center](https://zulip.com/help/)
- [Server documentation](https://zulip.readthedocs.io/en/latest/production/index.html)
- [Zulip on GitHub](https://github.com/zulip/zulip)
- [Zulip pricing](https://zulip.com/plans/)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
