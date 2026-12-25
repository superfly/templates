Answer every customer from one inbox, and stop paying for each person who answers. Chatwoot is an open source customer support platform, and a popular self-hosted alternative to Intercom and Zendesk. It brings your website's live chat, email, Meta's WhatsApp, Telegram and SMS into one place, where your team replies, assigns and leaves notes together. The community edition is free, with no charge per agent and no limit on conversations.

This template runs Chatwoot on Fly.io with its database, Redis and file storage already connected. Choose Deploy, create your account, and paste a chat widget into your website.

## What you can do with Chatwoot

- **Talk to visitors while they're on your site.** Add a chat widget in your own colors, and answer as people write.
- **Bring every channel together.** Email, WhatsApp, Telegram and SMS conversations sit in the same list as chat, with each customer's history beside them.
- **Work as a team.** Assign a conversation, label it, and leave a private note that mentions a colleague.
- **Answer common questions once.** Publish a help center for customers, and save canned responses for your agents.
- **Send the right chat to the right person.** Automation rules and auto-assignment route conversations, and business hours set what people see at night.
- **Know how you're doing.** Reports show response times by agent and inbox, and customers can rate each conversation.

## Chatwoot compared with other tools

### Chatwoot vs Intercom

Intercom has a polished messenger, product tours and Fin, an AI agent that answers customers by itself. It charges for each seat, and again for each conversation that the AI resolves. Chatwoot covers the shared inbox, live chat and help center with no charge for either. Pick Intercom if you want its AI agent to handle much of your support. Pick Chatwoot if people answer your customers and you'd like to add more of them without a bigger bill.

### Chatwoot vs Zendesk

Zendesk is built for large support departments, with deep ticket workflows, a big app marketplace and reports for everything. That takes time to set up, and it's priced per agent. Chatwoot is ready in an afternoon and feels like a chat app. Pick Zendesk for a call center with strict processes. Pick Chatwoot for a team that wants to answer people quickly.

### Chatwoot vs Libredesk

Libredesk is a newer open source help desk for email, live chat and WhatsApp. It's one small program, so it costs less to run, and it has no paid edition. Chatwoot has more channels, mobile apps and a much larger community. Pick Libredesk for a small, light help desk. Pick Chatwoot for more ways to reach customers. Fly.io has a template for both.

## Chatwoot Cloud or self-hosting

Chatwoot Cloud is run by the company that makes Chatwoot. There is nothing to maintain, and its paid plans include Captain, Chatwoot's AI agent. It has a free plan for a very small team that only needs live chat, and the other plans charge for each agent. Chatwoot's [pricing page](https://www.chatwoot.com/pricing) has the details.

Self-hosting the community edition puts no price on agents, inboxes or conversations, and your customers' data stays in your own database for as long as you want to keep it. It leaves out Captain, single sign-on and SLAs, which need a paid license. For two people and one website, Cloud's free plan may be enough. Once a team shares the inbox, self-hosting usually costs less.

## Hosting Chatwoot on Fly.io

Chatwoot has several parts: a web server, a worker that sends and receives messages, a PostgreSQL database, Redis, and storage for attachments. Putting those together by hand is most of the work of self-hosting it. This template does it for you. It runs two VMs that stay on, which Fly.io calls Machines, one for the web server and one for the worker. The deploy also creates a Managed Postgres database, a Redis database from Upstash and a private bucket from Tigris for attachments, and connects them all.

## Why run Chatwoot on Fly.io

- **All the parts in one deploy.** Database, Redis, storage and secrets are created and connected before you open the page.
- **The inbox stays quick on a busy day.** The worker has a Machine to itself, so a burst of email doesn't slow the page your agents work in.
- **Live chat stays connected.** Both Machines are always on, so a customer's first message doesn't wait for a server to start.
- **Room to grow.** Give each Machine more memory as your team and traffic grow, without moving anything.
- **Customer conversations are protected.** Managed Postgres encrypts them at rest, and Chatwoot reaches it over a private network.

## After you deploy

1. Open the app and create your admin account right away. Until you do, anyone who opens the address can.
2. Go to Settings > Inboxes, add a website inbox, and paste its script into your site.
3. Open your site in another window and send yourself a message.
4. Connect a mail server before you invite agents, because invitations and password resets arrive by email.

The deploy notes below cover email, updates, backups and the encryption keys to keep.

## Questions

### Is Chatwoot free?

The community edition is, under the MIT license, with unlimited agents. A paid license adds Captain, single sign-on, SLAs, audit logs and custom branding. This template runs the community edition.

### How much does it cost to self-host Chatwoot?

You pay for two Machines, the database and Redis, plus attachments if you store many. It's the same for two agents or twenty. This page shows the monthly cost before you deploy.

### What are the alternatives to Chatwoot?

Intercom and Zendesk, if you want a hosted service with a large feature list. Libredesk, if you want an open source help desk that runs on less.

### Does it work with WhatsApp, Facebook and Instagram?

Yes. WhatsApp needs credentials from Meta or Twilio, which you enter in the inbox. Facebook and Instagram need a Meta app of your own.

### Is there a mobile app?

Yes. Chatwoot has apps for iPhone and Android, and you sign in with your own server's address.

### Can strangers sign up on my Chatwoot?

No. Sign-up closes after the first admin, and an administrator adds each agent.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and follow the deploy notes to change the address in the settings. Then paste the chat script into your website again, because it holds the address.

## Deploy Chatwoot on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the two Machines, the database, Redis, the storage and the HTTPS address. A few minutes later you create your account and add live chat to your website.

## Links

- [Chatwoot website](https://www.chatwoot.com)
- [Chatwoot source on GitHub](https://github.com/chatwoot/chatwoot)
- [Self-hosting docs](https://developers.chatwoot.com/self-hosted)
- [Environment variables](https://developers.chatwoot.com/self-hosted/configuration/environment-variables)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
