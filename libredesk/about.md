Run your whole support desk from one light, free app. Libredesk is an open source help desk that brings customer email, live chat and Meta's WhatsApp into one shared inbox. It's a self-hosted alternative to Zendesk, Help Scout and Intercom, with no paid edition: SLAs, automation, single sign-on, reports and the AI assistant are all in the free version. Add as many agents as you like, and the price stays the same.

This template runs Libredesk on Fly.io with its database, Redis and file storage already connected. A few minutes after you choose Deploy, you sign in and connect your first mailbox.

## What you can do with Libredesk

- **Share one inbox.** Email, website chat and WhatsApp land in one list, sorted by team, tag and status, so two people don't answer the same customer.
- **Let customers help themselves.** Publish a help center that people can search, in more than one language.
- **Keep your promises.** Set response targets, and get a warning before one is missed.
- **Skip the repeated steps.** Rules tag, assign and route conversations, and a macro sends a saved reply and closes the ticket in one step.
- **Draft with AI.** Add a key from a provider such as OpenAI or Anthropic, and it drafts replies, sums up long threads or answers chats from your help articles.
- **See what customers think.** Send a rating request after each conversation, and follow response times by agent.

## Libredesk compared with other tools

### Libredesk vs Zendesk

Zendesk is a large hosted platform with phone support, a customer portal, an app marketplace and consultants who set it up for you. It's priced per agent, and the useful features climb with the plan. Libredesk has the parts that a small team opens every day, all in one free version. Pick Zendesk if you run a big support operation or need a phone line in it. Pick Libredesk if you want a clean help desk without counting agents.

### Libredesk vs Help Scout

Help Scout is loved for its simple shared inbox, and it has a free plan for a small team that helps a small number of customers each month. After that it's a price per user. Libredesk works in a similar way, with conversations that read like email, and has no cap on users or customers. Pick Help Scout if you want a polished hosted service. Pick Libredesk if you want the same calm inbox on your own server.

### Libredesk vs Chatwoot

Chatwoot is the better-known open source choice, with more channels, mobile apps and a big community. It runs as two processes, and it keeps some features, such as SLAs and single sign-on, for a paid license. Libredesk is one small program with everything included. Pick Chatwoot if you need Telegram, SMS or Instagram. Pick Libredesk for email, chat and WhatsApp on a smaller server. Fly.io has a template for both.

## Hosting Libredesk on Fly.io

Libredesk is one Go program that needs PostgreSQL, Redis and storage for attachments. This template sets up all of it. It runs Libredesk on one small VM that stays on, which Fly.io calls a Machine. The deploy creates a Managed Postgres database, a Redis database from Upstash and a private bucket from Tigris for attachments, and connects them. It also makes your first admin password, so the desk is closed to strangers from the start.

## Why run Libredesk on Fly.io

- **All the parts in one deploy.** Nothing to install, and no connection strings to copy between services.
- **Mail doesn't wait for someone to open the page.** The Machine stays on, so Libredesk checks your mailboxes and watches response targets day and night.
- **Nothing on the server to lose.** Conversations are in Managed Postgres, encrypted at rest, and attachments are in Tigris.
- **Ready for WhatsApp and chat.** Meta and your website's visitors both need a public HTTPS address, and the app has one from the first deploy.

## After you deploy

1. Sign in with the email `System` and the password that the deploy shows.
2. Go to Admin > General. Set Root URL to your app's address, then your timezone and business hours. Links in emails and the chat widget use that address.
3. Connect a mailbox or a live chat under Admin > Inboxes. Gmail works with an app password.
4. Add your agents, and send a test email to your support address.

The deploy notes below cover the mail server for invitations, updates, backups and a lost password.

## Questions

### Is Libredesk free?

Yes. It's open source under the AGPL-3.0 license, with every feature in the one free version and no limit on agents.

### How much does it cost to self-host Libredesk?

One small Machine and a database, plus a little for Redis and attachments as you use them. The price doesn't change when you add agents. This page shows the monthly cost before you deploy.

### What are the alternatives to Libredesk?

Zendesk, Help Scout and Intercom, if you want a hosted service. Chatwoot, if you want an open source tool with more channels.

### Do my customers need an account?

No. They write by email, chat or WhatsApp and get their answers in the same place. Anyone can read a help center article that you publish.

### Does the AI assistant cost extra?

Libredesk doesn't charge for it. You connect your own key, and pay the AI provider for what you use. It's still in beta, and you can leave it off.

### Can agents sign in with Google or Microsoft?

Yes, or with another OpenID Connect provider. An admin adds each agent first, so a stranger with a Google account can't get in.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Root URL under Admin > General. Then paste the live chat script into your website again, because it holds the address.

## Deploy Libredesk on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, Redis, the storage and the HTTPS address. A few minutes later you connect your support address and answer the first customer.

## Links

- [Libredesk website](https://libredesk.io)
- [Libredesk source on GitHub](https://github.com/abhinavxd/libredesk)
- [Connecting inboxes](https://docs.libredesk.io/configuration/connecting-inboxes)
- [WhatsApp setup](https://docs.libredesk.io/configuration/whatsapp)
- [Help center](https://docs.libredesk.io/configuration/help-center)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
