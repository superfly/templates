Chatwoot is a customer support desk, an open source alternative to Intercom and Zendesk. It puts your website's live chat, email, Telegram, SMS and Meta's WhatsApp in one inbox that a team answers together. The community edition, which this template runs, has an MIT license and no charge per agent.

## What you can do with Chatwoot

- Add a chat widget to your website and answer visitors as they write.
- Connect a mailbox over IMAP and SMTP, so email sits next to chat.
- Assign a conversation, label it, and leave private notes with `@` mentions.
- Publish a Help Center, and save canned responses for common questions.
- Route conversations with rules, and see customer ratings.

## Hosting Chatwoot on Fly.io

Chatwoot runs as two processes: a web server, and a worker that checks mailboxes and sends email. It needs PostgreSQL with the `vector` extension, Redis, and storage for attachments. Its docs ask for 4 GB of memory for up to 10,000 conversations a day. The template starts with less: raise `memory` in `fly.toml` as you grow.

This template runs Chatwoot on two VMs that stay on, which Fly.io calls Machines, one for each process. The launch creates a Managed Postgres database, a Redis database from Upstash and a private Tigris bucket for attachments. Each deploy updates the database first.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create your admin account right away. Until you do, anyone who opens the URL can. That account also opens the admin console at `/super_admin`.
2. Before you invite agents, set `SMTP_ADDRESS`, `SMTP_USERNAME`, `SMTP_PASSWORD` and `MAILER_SENDER_EMAIL` with `fly secrets set`. An invited agent must open an emailed link before they can sign in, and password resets need email too.
3. Add an inbox under Settings > Inboxes. For live chat, paste the script it shows into your website.
4. Save a copy of `ACTIVE_RECORD_ENCRYPTION_PRIMARY_KEY` with `fly ssh console -C "printenv ACTIVE_RECORD_ENCRYPTION_PRIMARY_KEY"`. Do the same for `ACTIVE_RECORD_ENCRYPTION_DETERMINISTIC_KEY` and `ACTIVE_RECORD_ENCRYPTION_KEY_DERIVATION_SALT`. Without them, Chatwoot can't read saved mailbox passwords or two-factor secrets.
5. Before an update, run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID) and wait until `fly mpg backup list <cluster id>` shows it finished. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, run `fly deploy`, and check `fly logs`: the worker has no health check.
6. On the plan the template starts with, Managed Postgres keeps its daily backup for one day. For your own copy, run `pg_dump "$DATABASE_URL" -Fc -f /tmp/chatwoot.dump` in `fly ssh console -g web`, then `fly ssh sftp get -g web /tmp/chatwoot.dump`. Attachments stay in the Tigris bucket, not in this copy.

## Why run Chatwoot on Fly.io

- **The worker has a Machine to itself,** as Chatwoot recommends, so a burst of email doesn't take memory from the page your agents work in.
- **Both Machines see every attachment,** because files go to the Tigris bucket.
- **Customer conversations are encrypted at rest** in Managed Postgres, which Chatwoot reaches over your private network.

## Questions

### Can strangers sign up on my Chatwoot?

No. Sign-up is off after the first admin, and an administrator adds each agent. Enable Account Signup, in `/super_admin`, lets people open accounts of their own, apart from yours.

### How do I add an agent without email?

Invite them under Settings > Agents. Then open Users in `/super_admin`, edit the person, and fill in Password and Confirmed at.

### Does it work with WhatsApp, Facebook and Instagram?

WhatsApp works once you enter credentials from Meta or Twilio in the inbox. Facebook and Instagram need a Meta app of your own, with its keys saved in `/super_admin`.

### What does the paid edition add?

The Captain AI agent, SAML sign-in, SLAs, audit logs and custom branding, among others. This template's community image leaves that code out.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `FRONTEND_URL` in `fly.toml` and deploy. Then paste the chat script into your website again, because it holds the address.

## Links

- [Chatwoot website](https://www.chatwoot.com)
- [Chatwoot source on GitHub](https://github.com/chatwoot/chatwoot)
- [Self-hosting docs](https://developers.chatwoot.com/self-hosted)
- [Environment variables](https://developers.chatwoot.com/self-hosted/configuration/environment-variables)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
