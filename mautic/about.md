Turn visitors into customers without paying more for every name on the list. [Mautic](https://www.mautic.org) is free, open source marketing automation that you host yourself, and a self-hosted alternative to HubSpot, ActiveCampaign and Mailchimp. It follows people from the first page they read to the email they open, scores their interest, and sends the right message when they are ready. People pick it because it does the work of the big marketing suites, has no contact limit, and keeps every lead in a database they own.

This template sets up Mautic on Fly.io with its own database, its scheduled jobs and its email queue already running, and an HTTPS address. Create your account, connect your email provider, and build the first campaign.

## What you can do with Mautic

- **Welcome new leads while you sleep.** Draw a campaign on a canvas: send an email, wait three days, then follow one path for people who clicked and another for people who didn't.
- **Know who is ready to buy.** Give points for opening an email, visiting the pricing page or downloading a guide. Your sales team calls the people at the top first.
- **Write to the right people.** Segments fill themselves from rules, such as visitors from Berlin who read about one product this month, and empty themselves when the rule no longer fits.
- **Collect leads from any site.** Build a form, paste it into WordPress or plain HTML, and each answer lands on a contact's record.
- **Publish a landing page today.** The drag-and-drop builder makes emails and pages, and an A/B test shows which version works.
- **See the whole story of a contact.** Each one has a timeline with every visit, form, email and download, so nobody asks a customer the same question twice.
- **Connect the tools you have.** A REST API and webhooks pass contacts and events to your CRM, your shop or your own app.

## Mautic compared with other tools

### Mautic vs HubSpot

HubSpot puts marketing, sales, service and a full CRM in one polished product, with a support team behind it. Its automation belongs to the paid plans, and the price grows with contacts and seats. Mautic does the marketing part: campaigns, forms, pages and scores, with every feature open from the first day. It has no sales pipeline, so it works next to a CRM. Pick HubSpot if sales and marketing should share one system that someone else runs. Pick Mautic if you want the automation without a bill that follows your list.

### Mautic vs ActiveCampaign

ActiveCampaign is a hosted service known for its automation builder and its library of ready-made recipes. Sending is included, and plans are priced by contacts. Mautic builds the same kind of journeys, with branches, waits and scores, on a server of your own. You start from a blank canvas and bring your own email provider. Pick ActiveCampaign to start from recipes with sending included. Pick Mautic if you have many contacts, or if their data has to stay with you.

### Mautic vs Mailchimp

Mailchimp is the easy way to send a newsletter, with good templates and very little to learn. It charges by contacts, and deeper journeys need a higher plan. Mautic takes longer to learn and does more with what people do on your site. Pick Mailchimp for a simple newsletter from one company. Pick Mautic when you want each message to depend on what a person did last.

### Mautic vs Listmonk

Listmonk is a small, fast newsletter tool. It keeps lists, sends campaigns and shows opens and clicks, on less memory than Mautic needs. It has no automated journeys, no visitor tracking and no lead scores. Pick Listmonk if the job is to write and send. Pick Mautic if a marketing team wants to follow up by itself.

## Hosting Mautic on Fly.io

Most of the trouble with self-hosting Mautic is what happens around it. Campaigns need scheduled jobs, sending needs queue workers, and both need a database. This template brings all of it, so segments fill, campaigns move and emails go out without a crontab to write.

Everything runs on one VM that stays on, which Fly.io calls a Machine. Mautic's website, its scheduler, its queue and a MariaDB database run there from their official images, each in a container of its own. Your contacts, settings and uploads live on a Volume, a disk that stays through restarts and updates.

The one thing you bring is an email provider. Mautic decides who gets which message and when, and a service such as Amazon SES, Postmark, Mailgun or Brevo delivers it over SMTP. You can change providers at any time and keep your contacts and campaigns.

## Why run Mautic on Fly.io

- **Campaigns that run on time.** The Machine stays on, so scheduled emails leave at night and every visit is counted.
- **No price per contact.** You pay for the server, not for the list. Import everyone, and let segments decide who hears from you.
- **Leads that stay yours.** The database answers only inside the Machine and has no public address. The Volume is encrypted, and Fly.io takes a snapshot of it every day.
- **Email that isn't lost.** If your mail server is down, Mautic tries again and then keeps the message, so you can send it when the server is back.
- **Close to your audience.** Pick the region nearest your readers, in Europe, the Americas, Asia or Australia, and your contacts are stored there.
- **Your own domain.** Use an address such as `go.example.com` with a free certificate, so links and forms carry your name.

## After you deploy

1. Copy the database password, open the installer and create your admin account right away.
2. Add your email provider in the settings and send yourself a test.
3. Paste the tracking code into your website, so Mautic can see visits.
4. Import your contacts from a CSV file and make your first segment.
5. Build a welcome campaign with one email, and add steps as you learn.

The deploy notes below cover each step, backups, updates and your own domain.

## Questions

### Is Mautic free?

Yes. It is open source under the GPL, with every feature included and no paid edition. You pay for the server and for the service that delivers your email. Mautic™ is a trademark of the Mautic project of the Open Source Collective.

### How much does it cost to self-host Mautic?

{cost} The software costs nothing, so the cost is one Machine and its Volume, billed by Fly.io. Your email provider bills separately, usually by the number of emails sent.

### Is Mautic a CRM?

Only a light one. It keeps contacts, companies and their history, but it has no deals or sales pipeline. Many teams run it next to a CRM and pass the best leads on.

### Can Mautic replace HubSpot?

For marketing, often. It covers email, automation, forms, landing pages, segments and lead scores. For a sales pipeline, a help desk or a hosted website, you need other tools next to it.

### Do I need to set up cron jobs for Mautic?

Not with this template. The jobs that fill segments, move campaigns, send scheduled emails and import contacts run from the start.

### Can Mautic send email by itself?

It needs an SMTP server to deliver mail. Amazon SES, Postmark, Mailgun, Brevo and your company's mail server all work. Good delivery depends on your provider and on the DNS records it asks you to add.

### How many contacts can Mautic handle?

Mautic sets no limit. The size in this template suits a small or medium list. When segments or sends get slow, give the Machine more memory.

### What are the alternatives to Mautic?

HubSpot, ActiveCampaign or Brevo, for a hosted service. Mailchimp, for simple newsletters. Listmonk, for a light open source newsletter tool.

## Deploy Mautic on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the passwords and the HTTPS address. A few minutes later you sign in, connect your email provider, and build a campaign that follows up for you.

## Links

- [Mautic website](https://www.mautic.org)
- [Mautic source on GitHub](https://github.com/mautic/mautic)
- [Mautic docs](https://docs.mautic.org)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
