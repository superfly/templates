Send the quote, turn it into an order, and invoice it without typing anything twice. [Dolibarr](https://www.dolibarr.org) is an open source ERP and CRM for small businesses, freelancers and associations, and a self-hosted alternative to Odoo, QuickBooks and a folder full of spreadsheets. Customers, products, quotes, orders, invoices and bank accounts are in one web app. You start with the parts you need and turn on the rest later: stock, projects, expenses, a point of sale, accounting.

This template runs Dolibarr on Fly.io with its own database, an HTTPS address, scheduled jobs and an admin account in your company's name, so your first invoice can go out today.

## What you can do with Dolibarr

- **Go from quote to paid in one line.** Write a quote, mark it signed, and make the order and the invoice from it. Each step keeps the customer, the lines and the prices.
- **Send invoices that look like yours.** Dolibarr makes a PDF with your logo, address and tax numbers. It shows who has paid, who is late and by how many days.
- **Bill subscriptions by themselves.** Save an invoice as a template, choose how often it repeats, and let Dolibarr make the next one and email it to the customer.
- **Know your customers.** Contacts, notes, meetings, quotes and unpaid invoices are on one page for each company, so anybody can answer the phone.
- **Keep count of what you sell.** Turn on stock for warehouses, movements and low-stock warnings, or the point of sale for a shop counter.
- **Give each person the right view.** Permissions go down to single actions, so sales can write quotes without seeing the bank accounts.
- **Connect it to the rest.** Turn on the API to read and write customers, orders and invoices from your own scripts, or export any list to a spreadsheet.

## Dolibarr compared with other tools

### Dolibarr vs Odoo

Odoo has more apps, a more polished design and a large network of partners. One app is free on its cloud, and after that you pay for each user, each month. Its free Community edition leaves out parts such as the full accounting app. Dolibarr is smaller and quicker to learn, and every module that ships with it is free, for any number of people. Pick Odoo if you want a website, a store, marketing and manufacturing in one system, and have the budget or a partner to set it up. Pick Dolibarr if you want quotes, orders and invoices working this week.

### Dolibarr vs ERPNext

ERPNext is also open source and goes deeper in manufacturing, accounting and reports. It asks for more in return: more setup before the first invoice, and several services to run. Dolibarr is one PHP app and one database. Pick ERPNext if you run a factory or several companies and somebody can own the project. Pick Dolibarr for a small team where the owner is also the admin.

### Dolibarr vs QuickBooks Online

QuickBooks is accounting first. It connects to your bank, your accountant already knows it, and it is the safer choice for tax filing in the United States. Each plan has a limit on the number of users. Dolibarr is sales first: quotes, orders, contracts and customers, with invoices at the end and accounting as an extra module. Pick QuickBooks if your main job is the books. Pick Dolibarr if your main job is to win the work, deliver it and bill it, and export the numbers for your accountant.

## DoliCloud or self-hosting

DoliCloud hosts Dolibarr for you on servers in Europe, with updates, a free trial and a price for each user. You can move from it to your own server later. See [DoliCloud](https://www.dolicloud.com).

The software is the same when you host it yourself, with no paid edition and no locked modules. The marketplace, DoliStore, sells add-ons by other companies. This template is for the modules that ship with Dolibarr, and add-ons don't stay after a restart. Hosting Dolibarr yourself normally means a web server, PHP, a database, HTTPS, scheduled jobs and backups. This template sets them up.

## Hosting Dolibarr on Fly.io

This template runs Dolibarr on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, your PDFs and your uploads. The database is MariaDB. It runs next to Dolibarr in the same Machine and doesn't listen on the network. The launch installs Dolibarr, turns on the modules for customers, quotes, orders, invoices, products and banks, and makes your admin account. You give it your company's name and country, and that is all.

## Why run Dolibarr on Fly.io

- **The price doesn't grow with the team.** One Machine serves two people or twenty, so everybody gets their own account.
- **The installer is locked.** The setup pages close before the site goes online, so a stranger can't take over a half-finished install.
- **Recurring invoices go out on time.** The Machine stays on, and the scheduled jobs run every five minutes, also at night.
- **It runs close to your office.** Pick the region where your team works, so that lists and forms open fast.
- **Your books have a daily copy.** Fly.io takes a snapshot of the Volume each day and keeps it for five days.

## After you deploy

1. Copy the admin password from the first step. The launch shows it once.
2. Sign in, open Setup, Company/Organization, and set your address and logo. The currency is already your country's.
3. Add your mail server under Setup, Emails, so that quotes and invoices can go to customers.
4. Add a customer and a product, and write your first quote.
5. Add your team under Users & Groups, and give each person permissions.

The deploy notes below cover updates, backups, email and your own domain.

## Questions

### Is Dolibarr free?

Yes. Dolibarr is open source under the GPL license, with no limit on people, customers or invoices. Fly.io bills the Machine and the Volume. Add-ons from the marketplace and online payment services can cost money.

### How much does it cost to self-host Dolibarr?

{cost} The price covers one Machine that runs Dolibarr, its scheduled jobs and its database, and a Volume for your data. It is the same for one person and for a whole team.

### What are the alternatives to Dolibarr?

Odoo, if you want more apps and a partner to set them up. ERPNext, for manufacturing and larger companies. QuickBooks Online, if accounting is the main job. If you only write quotes and invoices, InvoiceShelf is simpler, and Fly.io has a template for it.

### Is Dolibarr hard to set up?

Not with this template. You type your company's name, choose a country and a region, and wait about two minutes. Then you add your address and logo. On a server of your own you would install PHP and a database, run the installer and add a scheduled job.

### Can I do my accounting in Dolibarr?

Yes, for the daily part. It records payments and bank accounts from the start, and a double-entry accounting module is included. Ask your accountant which export they want, and check your country's rules before you file taxes from it.

### Does Dolibarr work on a phone?

Yes, in the phone's browser. The menus fold to fit a small screen, and you can look up a customer or make an invoice on the road.

### Can I move my customers and products into it?

Yes. Turn on the import module and load them from a CSV or spreadsheet file. Dolibarr shows an example file for each kind of data.

### Is my data safe?

Your data is on a Volume that is encrypted at rest, and the database accepts no connection from outside the Machine. Snapshots go back five days, so download a copy now and then. The deploy notes have the commands.

## Deploy Dolibarr on Fly.io

Choose Deploy, enter your company's name and country, and pick a region. Fly.io creates the Machine, the database, the Volume and the HTTPS address, and shows your admin password. Sign in, add your logo and your mail server, and send your first quote.

## Links

- [Dolibarr website](https://www.dolibarr.org)
- [Dolibarr source on GitHub](https://github.com/Dolibarr/dolibarr)
- [Dolibarr documentation](https://wiki.dolibarr.org)
- [DoliCloud](https://www.dolicloud.com)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
