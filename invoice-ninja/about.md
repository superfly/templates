Send the invoice, get paid online, and stop chasing people for money. [Invoice Ninja](https://invoiceninja.com) is an invoicing app that you host yourself, and a self-hosted alternative to FreshBooks, Zoho Invoice and Wave. It covers the whole job: quotes, invoices, payments, reminders, expenses and billable time. People pick it because the self-hosted edition has the features of the paid plans, with no charge for each client or user.

This template runs Invoice Ninja on Fly.io with its own database, an HTTPS address and an admin account that is ready when the launch ends. You can send your first invoice today.

## What you can do with Invoice Ninja

- **Get paid from the invoice.** Connect Stripe, PayPal, Square, GoCardless, Mollie or another provider with your own account. Your client opens the link, sees the invoice and pays on the same page.
- **Let reminders do the chasing.** Set up a first, second and third reminder, and Invoice Ninja emails the client who is late, so you don't have to write that message again.
- **Bill a retainer once.** A recurring invoice goes out each week, month or year on its own, and it can charge a saved card.
- **Win the job, then bill it.** Send a quote, let the client approve and sign it online, and turn it into an invoice with one click.
- **Bill the hours you worked.** Start a timer on a task, plan the project on a board, and send the finished work to an invoice. Expenses can go on the same bill.
- **Give clients one place to look.** Each client has a portal with their invoices, quotes, payments and documents, in their own language and currency.

## Invoice Ninja compared with other tools

### Invoice Ninja vs FreshBooks

FreshBooks is polished accounting software with double-entry reports, payroll as an extra, and phone support. Its smaller plans limit how many clients you can bill, and each extra team member adds to the monthly price. Invoice Ninja does the invoicing side in more depth and doesn't count clients or people when you host it. Pick FreshBooks if you want your books and your invoices in one hosted product. Pick Invoice Ninja if you have an accountant for the books and want invoicing that costs the same as you grow.

### Invoice Ninja vs Zoho Invoice

Zoho Invoice is free, hosted, and easy to start with. It is for small numbers: the free service limits users, projects and invoices for each year, and the next step up is a larger Zoho product. Invoice Ninja has none of those limits on your own server, and the data stays there. Pick Zoho Invoice if you send a few invoices a month and don't want to run anything. Pick Invoice Ninja if you have a team, many projects or a steady flow of invoices.

### Invoice Ninja vs InvoiceShelf

InvoiceShelf is a smaller invoicing app that you can also host yourself, and it is fully open source. It handles estimates, invoices, expenses and payments with a simple interface. Invoice Ninja adds time tracking, projects, purchase orders, a long list of payment providers, and apps for phones and computers. Pick InvoiceShelf if you want something small and open source. Pick Invoice Ninja if you bill for time, sell subscriptions or need a certain payment provider. Fly.io has a template for InvoiceShelf too.

## Invoice Ninja's hosted plans or self-hosting

Invoice Ninja's makers run a hosted service with a free plan for a handful of clients. The Pro plan lifts that limit, and the Enterprise plan adds more users, permissions and file uploads. They look after the server and the updates. See [Invoice Ninja's pricing](https://invoiceninja.com/pricing-plans/).

The self-hosted edition includes the Pro and Enterprise features. Two things need a yearly license from the makers: taking the Invoice Ninja name off PDFs and the client portal, and sending e-invoices over the Peppol network. Running it yourself normally means a web server, a database, a queue, a scheduler, a way to make PDFs, HTTPS and a set of secrets. This template sets them up.

## Hosting Invoice Ninja on Fly.io

This template runs Invoice Ninja on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, your logo and your files. Everything the app needs runs beside it: MariaDB for the data, a queue for outgoing email, a scheduler for reminders and recurring invoices, and a service that makes the PDFs. None of those answers from outside the Machine. The launch makes your admin account and its password, the encryption key and the HTTPS address. You type your email, and that is all.

## Why run Invoice Ninja on Fly.io

- **Reminders and recurring invoices go out on time.** The Machine never sleeps, so the invoice for the first of the month leaves on the first of the month.
- **A restart doesn't lose an email.** Messages that wait to be sent are saved on the disk, and they go out when the app is back.
- **Clients get a real address.** The link in your email opens over HTTPS from the first minute, and you can put it on your own domain.
- **It is closed to strangers.** Nobody can sign up, and the setup page is shut when the launch ends. You add each person yourself.
- **Your client list stays yours.** Names, amounts and payment history are in your own database, on a disk that is encrypted at rest.

## After you deploy

1. Copy the admin password from the first step. The launch shows it once.
2. Sign in, set your time zone, and add your company name and logo.
3. Connect your mail server, and add a payment provider under Online Payments.
4. Add a client and send the first invoice.

The deploy notes below cover email, updates, backups, your own domain and a lost password.

## Questions

### Is Invoice Ninja free?

Hosting it yourself has no license fee, and clients, users and invoices aren't limited. The code is public under the Elastic License, which lets you run it for your business but not resell it as a service. An optional yearly license removes the Invoice Ninja name from what your clients see, and lets your server send e-invoices over Peppol. Fly.io bills the Machine and the Volume, and your payment provider takes its usual fee.

### How much does it cost to self-host Invoice Ninja?

{cost} The price covers one Machine that runs the app, its database and everything beside it, and a Volume for your data. It is the same for one client and for hundreds.

### What are the alternatives to Invoice Ninja?

FreshBooks, Zoho Invoice, Wave and QuickBooks are the hosted ones most small businesses look at. To host your own, InvoiceShelf is smaller and open source, Kimai suits people who bill by the hour, and Odoo is a full business system with accounting.

### Can I move from FreshBooks, Wave or Zoho?

Yes. Invoice Ninja has importers for files from FreshBooks, Wave, Zoho, Invoicely and Invoice2go, and it reads CSV files from other tools. Import your clients first, check a few of them, and then bring in the invoices.

### Which payment providers work with Invoice Ninja?

Stripe, PayPal, Square, GoCardless, Mollie, Authorize.net, Braintree, Razorpay and others. You use your own account with the provider, so the money goes straight to you and Invoice Ninja takes no share of it.

### Is there an Invoice Ninja app for my phone?

Yes, for iPhone and Android, and there are apps for computers too. Choose the self-hosted option when you sign in, and type your app's address. The website also works in a phone's browser.

### Does Invoice Ninja support e-invoices?

Yes. It makes e-invoices in formats such as ZUGFeRD and Facturae, and you download the file from a normal invoice. To send them over the Peppol network, a self-hosted server needs the makers' yearly license and a registration with them.

### Is my financial data safe?

Your data is on a Volume that is encrypted at rest, and the database takes no connection from outside the Machine. The keys for your payment provider are encrypted again by the app. Fly.io takes a snapshot each day and keeps it for five days, so download a copy of the database now and then.

## Deploy Invoice Ninja on Fly.io

Choose Deploy, enter your email and pick a region. Fly.io creates the Machine, the database, the Volume and the HTTPS address, and shows your admin password. Sign in, connect your mail server, add a client, and send the invoice you have been putting off.

## Links

- [Invoice Ninja website](https://invoiceninja.com)
- [Invoice Ninja source on GitHub](https://github.com/invoiceninja/invoiceninja)
- [Invoice Ninja docs](https://invoiceninja.github.io)
- [Invoice Ninja pricing](https://invoiceninja.com/pricing-plans/)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
