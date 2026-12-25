Run your whole business from one screen instead of six subscriptions that don't talk to each other. [Odoo](https://www.odoo.com) is an open source ERP and CRM: sales, invoices, stock, purchasing, projects, a website and an online shop, all on one set of customers and products. People pick it because a quote becomes an order, a delivery and an invoice without anyone typing it twice.

This template runs Odoo Community on Fly.io, always on, with its own Postgres database and an HTTPS address. Add as many users as you like. There is no fee for each one.

## What you can do with Odoo

- **Turn a quote into cash.** Send a quotation, confirm it, ship the goods and post the invoice. Each step starts from the one before it, so the numbers agree.
- **Know what is on the shelf.** Sales, purchases and returns change the stock count by themselves, across one warehouse or several, and Odoo can reorder when you run low.
- **Follow every lead.** The CRM shows each deal in a pipeline, with its emails, calls and next step in one place. When you win it, the quotation is one click away.
- **Sell online from the same stock.** Build a website by dragging blocks, add a shop, and take orders that land beside the ones from your sales team.
- **Run the shop floor and the counter.** Manufacturing orders, repairs and a point of sale for a store or a restaurant are all in the free edition.
- **Look after the team.** Time off, expenses, recruitment and projects use the same accounts, so there is one login to give and one to take away.

## Odoo compared with other tools

### Odoo vs ERPNext

These are the two big open source ERPs. ERPNext gives you everything in one free edition, with full accounting in it. Odoo Community has more apps, a much stronger website and shop builder, and a very large market of add-ons, but keeps full accounting for its paid edition. Pick ERPNext if the ledger is the center of your business. Pick Odoo if sales, stock and the website are.

### Odoo vs Zoho One

Zoho One is a hosted bundle of many separate apps, billed for each employee. You get phone apps and support with it. Odoo is one application with one database, so the parts fit together more tightly, and the free edition has no price for each person. Zoho suits a team that wants nothing to run. Odoo suits one that wants to own the system and change it.

### Odoo vs Shopify

Shopify is the easier way to open a shop, and its checkout and app store are hard to beat. Behind the shop you still need something for purchasing, stock in several places and invoices to companies. Odoo starts from that side and adds a shop to it. A store with a warehouse and wholesale customers gets more from Odoo.

### Odoo vs QuickBooks

QuickBooks is bookkeeping first, and accountants know it well. Odoo Community makes invoices and records payments, but the general ledger reports and bank matching are in the paid edition. Many small companies run sales and stock in Odoo and keep their books in QuickBooks. If you only need to send invoices, InvoiceShelf is smaller, and Fly.io has a template for it too.

## Odoo Online or self-hosting

Odoo's own hosting gives you the Enterprise edition: full accounting, phone apps, e-signatures, a helpdesk, support, and upgrades done for you. One app is free there, and all the apps together are billed for each user. [Odoo's pricing page](https://www.odoo.com/pricing) has the plans, and the [edition list](https://www.odoo.com/page/editions) shows what each one has.

Self-hosting gives you Community for as many people as you like, your own modules, and the API with no plan to buy first. You look after updates and backups. The more people you have, the bigger the difference.

## Hosting Odoo on Fly.io

You don't set up a server, a database or a web proxy. The template starts one Machine with three parts in it: Odoo from its official image, a Postgres database that only Odoo can reach, and a small nginx in front, which is how Odoo's own guide says to run it. A disk that grows as you need it holds the database and your files.

It also makes a strong master password, which guards the page that creates, copies and deletes databases. Many Odoo servers start with a public default there, or with "admin" as both the name and the password. This one never does.

## Why run Odoo on Fly.io

- **The whole team stays quick.** Odoo and its database share one Machine, so a page that asks the database a hundred small questions doesn't cross a network for each one.
- **Scheduled work happens on time.** The Machine stays on, so reminders, reorders and mailings go out at night and on weekends.
- **Links that work.** Odoo knows its own HTTPS address, so the invoice links, payment pages and sign-in with other services point to the right place.
- **Close to your team.** Pick the region nearest to the office. That is where your customer data stays.
- **Room to grow.** Start small, then add memory or processors with one command when more people join.

## After you deploy

1. Copy the master password that the launch shows, and keep it in a password manager.
2. Open the address, enter the master password, and choose a name for your database, your email and your own password. Odoo is ready in less than a minute.
3. Activate the apps you need. Start with CRM or Sales, and add Inventory and Website later.
4. Add your company name and logo, then invite a colleague.

The deploy notes below cover email, backups, updates and your own modules.

## Questions

### Is Odoo really free?

Odoo Community is free and open source under the LGPL license, for any number of users, and you can use it in a business. Odoo Enterprise is a paid edition on top of it. This template runs Community. You can move the same database to Enterprise later.

### What is missing from Odoo Community?

Full accounting, the Android and iPhone apps, Documents, Sign, Helpdesk, Subscriptions, barcode scanning and Studio are the big ones. In the app list they have an **Upgrade** button. CRM, Sales, Invoicing, Inventory, Purchase, Manufacturing, Point of Sale, Website, eCommerce and Project are all in Community. Odoo also works in the browser on a phone.

### How much does it cost to self-host Odoo?

{cost} The price covers one Machine that stays on, with Odoo and its database on it, and the disk. It doesn't rise when you add users. A mail service for your quotes and invoices is separate, and many have a free tier.

### What are the alternatives to Odoo?

ERPNext, for an open source ERP with full accounting. Dolibarr, for a lighter one. Zoho One, for a hosted bundle with support. NetSuite or SAP Business One, for a larger company with a budget for consultants.

### Can Odoo run my online shop?

Yes. Activate eCommerce, and your products get public pages, a cart and a checkout. Stripe, PayPal and other payment providers connect in the settings. Orders use the same stock as the rest of the company.

### Can I add modules from the Odoo app store?

Yes. Copy a module made for this version onto the disk, update the apps list, and activate it. The [Odoo Community Association](https://github.com/OCA) publishes many free ones. The deploy notes have the commands.

### Is my business data safe?

It is in your own database on an encrypted disk, and the internet can't reach that database. Fly.io takes a snapshot of the disk each day. Odoo can also give you one file with everything in it, which you can restore on any other Odoo server of the same version.

### Can I use my own domain?

Yes. Add the domain in the Fly.io dashboard, point your DNS to it, and the certificate arrives by itself. Sign in once at the new address, and Odoo uses it in emails and invoices from then on.

## Deploy Odoo on Fly.io

Click **Deploy on Fly.io**, pick a region and a name, copy the master password, and create your database. In a few minutes you can send your first quotation, with the rest of the business ready to follow it.

## Links

- [Odoo website](https://www.odoo.com)
- [Odoo source code](https://github.com/odoo/odoo)
- [Odoo documentation](https://www.odoo.com/documentation/20.0/)
- [Odoo pricing](https://www.odoo.com/pricing)
- [Community and Enterprise compared](https://www.odoo.com/page/editions)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)
