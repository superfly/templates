Know every customer, follow every deal and stop paying more each time someone joins the team. [Twenty](https://twenty.com) is an open source CRM with the parts a growing company needs: contacts, companies, a sales pipeline, notes, tasks, email and reports. It works more like a modern spreadsheet than like the CRMs that need a consultant. You add your own fields and objects in the settings, so it fits a law firm, a wholesaler or a startup without custom code.

Host Twenty on Fly.io and your customer list lives in a database you own. This template sets up the app, its background worker, Postgres, Redis, file storage and HTTPS, so you start with a workspace and not with a server.

## What you can do with Twenty

- **Run your sales pipeline.** Drag deals across a board from first call to signed, and see what each stage is worth before Monday's meeting.
- **Add your own kinds of records.** Create a "Property" object with an address, a price and an owner if you sell houses, or "Shipments" if you move freight.
- **Automate the follow-up.** Build a workflow that makes a follow-up task when a deal sits still for two weeks, or that posts a won deal to your team's chat.
- **See the whole conversation.** Connect Gmail or Outlook, and each contact shows its emails and meetings beside the notes.
- **Ask in plain words.** Bring a key from OpenAI or Anthropic, and Twenty's AI chat finds, sums up and updates records for you.
- **Build on it.** Every object you make gets its own REST and GraphQL API, and webhooks tell your product when a record changes.

## Twenty compared with other tools

Most CRMs charge for each person each month, and the features you want often sit one plan higher. Twenty's software is free when you host it yourself.

### Twenty vs HubSpot

HubSpot joins a CRM with email marketing, landing pages, ads and support, and has a very large marketplace. Its free plan is small, and the price climbs with seats and contacts. Pick HubSpot if marketing runs your growth and you want one vendor for all of it. Pick Twenty if you want a fast sales CRM, no contact limit, and a bill that doesn't follow your headcount.

### Twenty vs Salesforce

Salesforce can model nearly any process, and there is an app or a consultant for each need. That reach is also why many teams hire an admin for it. Pick Salesforce if you have complex territories, strict approval chains and the people to run it. Pick Twenty if you want your team to change the CRM without a ticket.

### Twenty vs Attio

Attio looks and works a lot like Twenty: flexible objects, clean tables, and records that fill themselves in from your email. It is a hosted service with a price for each seat. Pick Attio if you want that automatic enrichment and no server. Pick Twenty if you want the source code, your own database and unlimited seats.

### Twenty vs EspoCRM

EspoCRM is a self-hosted CRM with a long record, and it is light enough for a very small server. Its interface and its way of customizing are older. Pick EspoCRM for a small, settled setup. Pick Twenty for boards, workflows, AI features and an API that covers your own objects.

## Twenty Cloud or self-hosting

Twenty's own cloud service is billed for each user, and Twenty runs it for you. Hosting it yourself gives you the same objects, views, workflows, API and AI tools with no fee for each user. A paid plan from Twenty adds single sign-on, custom roles with rules for fields and records, SCIM, audit logs and IP allowlists, on either one.

## Hosting Twenty on Fly.io

This template runs Twenty from its official Docker image on one VM that stays on, which Fly.io calls a Machine. The web app and the background worker run side by side on it. The launch creates a Managed Postgres database for your records, an Upstash Redis database for the job queue and a Tigris bucket for attachments. The app reaches both databases over your organization's private network. It also generates the encryption key and gives the app an HTTPS address. You choose a name and a region.

## Why run Twenty on Fly.io

- **Add the whole company.** You pay for the server and its databases, so the tenth or fiftieth colleague adds nothing to a license bill.
- **Workflows run at night too.** The worker is always on beside the app, so email sync and scheduled steps don't wait for someone to open a tab.
- **Your customer data is encrypted.** Managed Postgres encrypts records at rest and in transit and makes a daily backup, and Fly.io keeps your encryption key in an encrypted vault.
- **No disk to fill up.** Contracts and photos go to Tigris storage, which has no fixed size.
- **Close to your team.** Pick a region near the people who live in the CRM all day.

## After you deploy

1. Open the app as soon as it's ready, and sign up with your email address and a password.
2. Name your workspace. You are its admin, and nobody else can create one.
3. Import your contacts from a CSV file, or start with the example records.
4. Copy the invite link in the member settings and send it to your team.
5. Add your mail server, so password resets reach people.

The deploy notes below cover email, Google and Microsoft sign-in, updates, backups and your own domain.

## Questions

### Is Twenty CRM free?

The self-hosted version is free, with no limit on users or records. Most of the code is under the AGPL-3.0 license. Features for larger companies, such as single sign-on and custom roles, need a paid plan.

### How much does it cost to self-host Twenty?

{cost} The price covers the app, the worker, the database and Redis, for as many users as you invite.

### Is Twenty a good alternative to HubSpot or Salesforce?

For contacts, companies, deals and workflows, yes, and it is easier to change. It doesn't replace HubSpot's marketing tools or Salesforce's app marketplace. If your team mostly tracks deals, you'll miss little. Attio is the closest hosted tool, and EspoCRM is a lighter one to host yourself.

### Can I import my data from another CRM?

Yes. Export companies, people and deals as CSV files and import them one object at a time. Import companies first, so that people and deals can link to them.

### Does Twenty sync with Gmail and Outlook?

Yes, for email and calendar. On your own server you first create an OAuth app at Google or Microsoft and add its keys to the settings. The setup guide in the links walks you through it.

### Does Twenty have an API?

Yes. It has REST and GraphQL APIs that include your custom objects, and webhooks for changes. Create a key in the settings, and use it from n8n, your website's contact form or your own code.

### Can I use AI with Twenty?

Yes. Add a key from OpenAI or Anthropic, and the AI chat and the agents in workflows can use your records. An MCP server also lets assistants such as Claude work with your CRM. The AI company bills you for what you use.

### Is Twenty ready for a real team?

Yes. It is one of the most popular open source CRMs on GitHub, with frequent releases. Make a backup before each update, because new versions change the database.

## Deploy Twenty on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the app, its worker, both databases, file storage and an HTTPS address. The first start takes a few minutes. Then you name your workspace and import your first contacts.

## Links

- [Twenty website](https://twenty.com)
- [Twenty source on GitHub](https://github.com/twentyhq/twenty)
- [Twenty user guide](https://docs.twenty.com/user-guide/introduction)
- [Setup guide for self-hosting](https://docs.twenty.com/developers/self-host/capabilities/setup)
- [Twenty pricing and paid features](https://twenty.com/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris storage on Fly.io](https://docs.fly.io/tigris)
