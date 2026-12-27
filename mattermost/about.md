Give your team one place to talk, and keep every word of it. [Mattermost®](https://mattermost.com) is open source team chat that you host yourself, a self-hosted alternative to Slack and Microsoft Teams. It has the channels, threads, reactions and file sharing you already know, with apps for desktop and phone. Teams switch because old messages never disappear behind an upgrade, because nobody charges for each new person, and because the conversations sit in a database that belongs to them.

This template gives you Mattermost on Fly.io with its database, its file storage and an HTTPS address. A few minutes after you choose Deploy, you're the admin of your own chat server, ready to send the first invite.

## What you can do with Mattermost

- **Find the decision from two years ago.** Search the whole history, because a free server keeps every message.
- **Keep the noise in threads.** Replies stay under the message they answer, so a long talk about the invoice bug doesn't bury the channel.
- **Let your tools speak up.** Point your build server, your shop or your monitoring at an incoming webhook, and failed deploys show up where people will see them.
- **Post code that looks like code.** Messages take Markdown, with highlighted code blocks and tables, which is why engineers tend to like it.
- **Share files in the conversation.** Drop in a design, a PDF or a log file, and it stays next to the talk about it.
- **Separate your groups.** Run a team for the company, one for the volunteers and one for a side project, all on one server.
- **Build a small helper.** Bots, slash commands and an open API let you add a `/deploy` or a daily reminder of your own.

## Mattermost compared with other tools

### Mattermost vs Slack

Slack has the bigger app directory, calls built in and nothing to run. Its free plan hides messages after 90 days and has a limit on connected apps, and the paid plans charge for each person. Mattermost keeps everything and charges for no one, but you look after a server, and this template has no calls. Pick Slack if you depend on its apps or meet in huddles all day. Pick Mattermost if you want the full history and a bill that stays put when you hire.

### Mattermost vs Microsoft Teams

Teams makes sense when a company already pays for Microsoft 365, because chat, meetings and Office files come together. It is a lot of software if chat is all you need. Pick Teams for video meetings and shared Word documents. Pick Mattermost if you want a quick chat app that keeps its data on your side.

### Mattermost vs Rocket.Chat

Rocket.Chat is the other well-known chat server you can host. It can bring in messages from customers, through a chat box on your site or WhatsApp, and it needs MongoDB. Its free plan has a limit on users. Pick Rocket.Chat if you talk to customers from the same window. Pick Mattermost for a team talking to itself, on plain PostgreSQL.

### Mattermost vs Zulip

Zulip gives every conversation a topic, so you can read a busy channel by subject after a day away. It's fully open source, and some teams swear by it. It does take some getting used to. Pick Zulip if your team is spread across time zones and reads later. Pick Mattermost if you want people to feel at home on the first day.

## Mattermost's paid plans or self-hosting

Mattermost, the company, sells plans for large and regulated organizations ([pricing](https://mattermost.com/pricing/)). They add single sign-on, guest accounts, compliance exports, group calls, playbooks and support. If an auditor has a list for you, start there.

This template runs Team Edition, the free, open source build. It is meant for teams of up to 250 people, and everyone signs in with an email and a password. That's enough for a startup, a club or an open source project. As it gets busier, you can move the database to a larger plan and keep every message. Hosting it yourself usually means a server, PostgreSQL, storage for uploads and HTTPS. The launch creates those for you.

## Hosting Mattermost on Fly.io

The template runs Mattermost from its official Docker image on one VM that stays on, which Fly.io calls a Machine. Messages, accounts and the server's own settings go into a Postgres database on Fly.io's Managed Postgres. Uploads go into a private Tigris bucket.

Nothing you care about lives on the Machine itself. Change a setting in the System Console, restart or update the server, and it's still there. The first person to open the address becomes the admin, so make your account right after the deploy. From then on, people can join only with an invite.

## Why run Mattermost on Fly.io

- **Chat that is there when people look.** The Machine stays on, and Fly.io's proxy holds an open connection to every desktop, browser and phone, so messages arrive as they're sent.
- **Private talk stays private.** Messages are encrypted at rest in Managed Postgres, which the server reaches over your organization's private network. Its address and the storage keys are secrets, encrypted in a vault.
- **Uploads that don't fill a disk.** Ten years of screenshots go to object storage, where there's no volume to resize.
- **A backup every day.** Managed Postgres backs up your messages and accounts on its own.
- **Near your team.** Choose the region closest to where most of you work.

## After you deploy

1. Open the address and create your account. It becomes the admin.
2. Name your team and make a channel or two.
3. Send people the invite link from the team menu.
4. Install the desktop app or the phone app, and enter your server's address.

The deploy notes below cover email, phone notifications, updates, backups and a lost password.

## Questions

### Is Mattermost free?

Team Edition is free and open source, at work too, with no charge for each person and no limit on message history. The company's other free option, Entry, adds single sign-on but has a limit on message history, and this template doesn't use it. On Fly.io you pay for the server, the database and any large amount of file storage. Mattermost is a trademark of Mattermost, Inc.

### How much does it cost to self-host Mattermost?

{cost} The price covers one small Machine and a Managed Postgres database for the whole team, where hosted chat is priced for each person. Uploads cost nothing until you store more than Tigris's free allowance.

### What are the alternatives to Mattermost?

Slack and Microsoft Teams, if you want a hosted service. Rocket.Chat, for talking with customers in the same place. Zulip, for conversations sorted by topic. Element, if you want encrypted chat between separate servers.

### Can I import my Slack history into Mattermost?

Yes. Export your workspace from Slack, turn the export into an import file with Mattermost's `mmetl` tool, and load it with `mmctl`. Mattermost's guide goes through it. Try it on a fresh server first if your history is long.

### Does Mattermost have mobile and desktop apps?

Yes, for iPhone, Android, Windows, Mac and Linux, and they work with your own server. Messages reach the phone app when you open it. Notifications on a locked phone need a push service, which you turn on in the System Console.

### Can Mattermost do voice and video calls?

Calls aren't part of this template. Many teams paste a Jitsi or Zoom link in the channel instead. If calls inside the chat matter most, Slack or Microsoft Teams is the easier choice.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the site address as the deploy notes show. A name like chat.example.com is easier for the team to remember.

## Deploy Mattermost on Fly.io

Choose Deploy, pick a name and the region nearest your team, and Fly.io creates the Machine, the database, the bucket and the HTTPS address. Create your account, start a channel, and invite the person you message most.

## Links

- [Mattermost website](https://mattermost.com)
- [Mattermost source on GitHub](https://github.com/mattermost/mattermost)
- [Mattermost documentation](https://docs.mattermost.com)
- [Mattermost apps for desktop and phone](https://mattermost.com/apps/)
- [Editions and plans compared](https://docs.mattermost.com/product-overview/editions-and-offerings.html)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
