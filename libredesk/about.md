Libredesk is a help desk for teams that answer customers by email, live chat and Meta's WhatsApp. It has a shared inbox, a public help center and reports, all in one small program. It is open source under the AGPL-3.0 license, with no paid tier.

## What you can do with Libredesk

- Answer email and website chat in one inbox, sorted by team, tag and status.
- Publish a help center that customers can search, in more than one language.
- Set response targets, get a warning before one is missed, and collect customer ratings.
- Tag, assign and route conversations with rules, and send saved replies.
- Draft replies with AI, or let an assistant answer chats from your help articles, once you add a key from a provider such as OpenAI or Anthropic. The AI is in beta.

## Hosting Libredesk on Fly.io

Libredesk is one Go program that needs PostgreSQL, Redis and storage for attachments. The same process checks your mailboxes, tracks response targets and assigns conversations, so all of that stops when it stops.

This template runs Libredesk on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. The launch creates a Managed Postgres database, a Redis database from Upstash and a private Tigris bucket for attachments. Each deploy updates the database before the new version starts.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in with the email `System` and the password from the launch. To see it again, run `fly ssh console -C "printenv LIBREDESK_SYSTEM_USER_PASSWORD"`.
2. Under Admin > General, set Root URL to your app's address, the timezone, which starts as Asia/Kolkata, and the business hours. Until then, links in emails, the help center and the chat script point to `localhost`, and response targets don't work.
3. Add a mailbox or a live chat under Admin > Inboxes. Libredesk checks a mailbox every 5 minutes unless you change it, and Gmail works with an app password.
4. Invitations and password resets use their own mail server, under Admin > Notifications > Email. Save it, then run `fly apps restart <app>`. With no mail server, add the agent, then edit them and use Set password.
5. Before an update, run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID) and wait until `fly mpg backup list <cluster id>` shows it finished. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. On the plan the template starts with, Managed Postgres keeps its daily backup for one day, so keep your own copy: run `fly mpg proxy <cluster id>`, then `pg_dump` on your computer. Attachments stay in Tigris. Save the encryption key too, with `fly ssh console -C "printenv LIBREDESK_APP__ENCRYPTION_KEY"`. With another key, Libredesk can't read its saved mailbox passwords.

## Why run Libredesk on Fly.io

- **Mail doesn't wait for a visitor.** The Machine stays on, so Libredesk checks mailboxes with no page open.
- **Nothing on the Machine to lose.** Conversations live in Managed Postgres, encrypted at rest, and attachments in Tigris.
- **WhatsApp can reach it.** Meta delivers messages to a public HTTPS address, and the app has one from the first deploy.

## Questions

### Can customers sign in to see their tickets?

No. Libredesk has no customer portal: customers get answers by email, chat or WhatsApp. Anyone can read a published help center article without signing in.

### Who can sign in as an agent?

Only people whose account an admin made. Sign-in with Google, Microsoft or another OpenID Connect provider doesn't create accounts: it matches the email address to an agent you already added.

### How do I reset a lost System password?

Open `fly ssh console`, run `cd /libredesk && ./libredesk --set-system-user-password`, and type a new one.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Root URL under Admin > General. Then paste the live chat script into your website again, because it holds the address.

## Links

- [Libredesk website](https://libredesk.io)
- [Libredesk source on GitHub](https://github.com/abhinavxd/libredesk)
- [Connecting inboxes](https://docs.libredesk.io/configuration/connecting-inboxes)
- [WhatsApp setup](https://docs.libredesk.io/configuration/whatsapp)
- [Help center](https://docs.libredesk.io/configuration/help-center)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
