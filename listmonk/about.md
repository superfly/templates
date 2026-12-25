Send your newsletter to everyone who signed up, and stop paying more each time the list grows. [Listmonk](https://listmonk.app) is a free, open source newsletter and mailing list manager that you host yourself, and a self-hosted alternative to Mailchimp. It keeps your subscribers in your own database, sends campaigns through the email provider you choose, and shows who opened and clicked. People pick it because it is quick to learn, runs on a small server, and never charges by the contact.

This template sets up Listmonk on Fly.io with a managed database, an HTTPS address and a generated admin password. Connect your email provider, send yourself a test, and write the first issue.

## What you can do with Listmonk

- **Write a newsletter people read.** Build it with the drag-and-drop editor, in Markdown or in raw HTML, preview it, and send yourself a test first.
- **Schedule a launch announcement.** Pick the date and time, and Listmonk sends it at the rate your provider allows.
- **Collect subscribers from your own site.** Share the public sign-up page or paste its form into your site, with double opt-in, so only people who confirm get your mail.
- **Write to the right people.** Store anything about a subscriber, such as a city or a plan. Then find everyone in Lisbon on the free plan with one query, and put them on a list of their own.
- **Send receipts and alerts from your app.** One API call sends a transactional email from a template, so newsletters and product mail share one tool.
- **Keep a public archive.** Past issues get a page of their own with an RSS feed, so new readers can catch up.

## Listmonk compared with other tools

### Listmonk vs Mailchimp

Mailchimp is a complete marketing service: automated email journeys, landing pages, ads, surveys and hundreds of integrations, with sending included. It charges by the number of contacts, so a list that doubles costs more even if you send no more mail. Listmonk does the newsletter part and does it on your own server, with no limit on contacts, lists or users. Pick Mailchimp if you need automated journeys and want one company to run everything. Pick Listmonk if you send newsletters and announcements and would rather pay for a server than for a list.

### Listmonk vs Mautic

Mautic is open source marketing automation: lead scores, multi-step campaigns that react to what people do, landing pages and CRM links. That takes a bigger server, scheduled jobs and more time to learn. Listmonk has no automated sequences, so there is much less to set up and learn. Pick Mautic if a marketing team will build journeys. Pick Listmonk if the job is to write, send and see the results.

### Listmonk vs Ghost

Ghost is a publishing platform. Your newsletter is also a website with posts, members and paid subscriptions. Listmonk has no blog and no payments, but it keeps as many separate lists as you like and sends the receipts and alerts of your own app. Pick Ghost if you are starting a publication. Pick Listmonk if you already have a site and need to email its users. Fly.io has a template for each.

## Hosting Listmonk on Fly.io

This template runs Listmonk from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the images you upload. Your subscribers, campaigns and settings live in Fly.io's Managed Postgres, a database that Fly.io runs and backs up. The first deploy creates the tables and the admin account, and later deploys update them.

The one thing you bring is an email provider. Listmonk writes and schedules the mail, and a service such as Amazon SES, Postmark, Mailgun or your own mail server delivers it over SMTP. The provider works on getting your mail into inboxes, and you can change providers without moving your list.

## Why run Listmonk on Fly.io

- **Links that answer at any hour.** Every email you send carries links back to Listmonk to unsubscribe, count clicks and show images. Readers open mail days later and at night, and the Machine stays on for them.
- **A subscriber list with backups.** The list is the part you can't rebuild. Managed Postgres makes a backup every day, and you can download a copy whenever you like.
- **Your database stays private.** Listmonk reaches Postgres over your organization's private network, and the database has no public address. The subscriber list is encrypted at rest, and Fly.io keeps the generated admin password and the database password encrypted in a vault.
- **No price per contact.** The cost follows the server and database you pick, not the size of the list. When Listmonk needs more memory, change one line in `fly.toml`.
- **Links on your own domain.** Add an address such as `news.example.com` with a free certificate, so readers see your name when they click.

## After you deploy

1. Save the admin password and sign in.
2. Set the Root URL to your app's address, so links in your emails lead to it.
3. Add your email provider under SMTP and send yourself a test.
4. Import your subscribers from a CSV file, and send your first campaign.

The deploy notes below cover each step, updates, backups and your own domain.

## Questions

### Is Listmonk free?

Yes. It is open source under the AGPL-3.0 license, with every feature included and no paid edition. You pay for the server and for the service that delivers your mail.

### How much does it cost to self-host Listmonk?

{cost} The software costs nothing, so the cost is one small Machine with a Volume and a Managed Postgres database, billed by Fly.io. Your email provider bills separately, usually by the number of emails sent.

### Can Listmonk send email without an SMTP provider?

No. Listmonk needs an SMTP server to deliver mail. Amazon SES, Postmark, Mailgun, SendGrid and your company's mail server all work. You enter the server name, username and password in the settings, and you can add more than one.

### Can I move from Mailchimp to Listmonk?

Yes. Export your audience from Mailchimp as a CSV file and import it into Listmonk, with extra columns kept as subscriber attributes. Import the unsubscribed people to the blocklist too, so nobody who left hears from you again.

### Does Listmonk have automation or drip campaigns?

No. It sends campaigns that you write and schedule, and transactional emails that your app asks for. For a welcome series, trigger the emails from your own code or from a tool such as n8n, or choose Mautic.

### How many subscribers can Listmonk handle?

Listmonk is built for large lists, and its website shows one server sending a campaign to millions of addresses. The size in this template suits a small or medium list. For a big one, give the Machine and the database more memory.

### Does it handle bounces and unsubscribes?

Yes. Each campaign has an unsubscribe link and the one-click unsubscribe header that Gmail and Yahoo ask of bulk senders. Listmonk can read bounces from a mailbox or from providers such as Amazon SES, SendGrid and Postmark, and block bad addresses for you.

### What are the alternatives to Listmonk?

Mailchimp or Brevo, for a hosted service with automation. Mautic, for open source automation. Ghost, for a publication with paid members. Keila, for another open source newsletter tool.

## Deploy Listmonk on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the admin password and the HTTPS address. A few minutes later you sign in, connect your email provider and write to your readers from a list that belongs to you.

## Links

- [Listmonk website](https://listmonk.app)
- [Listmonk source on GitHub](https://github.com/knadh/listmonk)
- [Listmonk docs](https://listmonk.app/docs/)
- [Managed Postgres on Fly.io](https://docs.fly.io/mpg)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
