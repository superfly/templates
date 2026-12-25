Send a proper invoice in two minutes, and stop paying a monthly fee for the privilege. InvoiceShelf is free, open source invoicing software for freelancers and small businesses, and a self-hosted alternative to FreshBooks and Invoice Ninja. It handles estimates, invoices, payments and expenses, keeps your customer list, and makes clean PDFs with your logo on them. There is no limit on clients or invoices, no charge per user, and no paid tier waiting behind a button.

This template runs InvoiceShelf on Fly.io at a private address, with its database included. Finish the setup wizard and your first invoice can go out today.

## What you can do with InvoiceShelf

- **Go from quote to paid.** Send an estimate, turn it into an invoice when the client says yes, and record the payment when it arrives.
- **Bill the same client every month.** Set up a recurring invoice for a retainer once, and InvoiceShelf makes the next ones.
- **Know who owes you.** The dashboard shows what's due, what's overdue and what came in, without a spreadsheet.
- **Keep the receipts together.** Record expenses with a photo or a PDF of the receipt, and sort them by category for tax time.
- **Look professional.** Add your logo, your own fields and your tax rates, and choose an invoice template.
- **Run more than one business.** Keep separate companies in one place, each with its own branding, currency and customers.

## InvoiceShelf compared with other tools

### InvoiceShelf vs FreshBooks

FreshBooks is a hosted accounting service with time tracking, card payments, phone apps and support. Its lower plans limit how many clients you can bill, and the price goes up as you grow. InvoiceShelf does invoicing and expenses without those limits, on a server small enough to fit in Fly.io's Free plan. Pick FreshBooks if you want full accounting and someone to call. Pick InvoiceShelf if you need good invoices and would like to stop renting them.

### InvoiceShelf vs Invoice Ninja

Invoice Ninja does more. It has projects, time tracking and many ways to take payments online, and it offers a hosted version with a free plan for a few clients. It also has more to learn and set up. InvoiceShelf is simpler, and it's open source under the AGPL, while Invoice Ninja's license is source-available. Pick Invoice Ninja if you bill by the hour or need online payments. Pick InvoiceShelf if you want a clear, small tool that does invoicing well.

### InvoiceShelf vs Crater

InvoiceShelf began as a community fork of Crater, which is no longer maintained. If you liked Crater, you'll feel at home: the ideas and most of the screens are the same, and InvoiceShelf still gets fixes. For a new start, there is no reason to choose Crater today.

## Hosting InvoiceShelf on Fly.io

InvoiceShelf is a PHP app, and it needs the right PHP extensions, a database, a background scheduler and an HTTPS address. It also saves some settings in a file next to the app, which a plain container forgets when it restarts.

This template installs it on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup adds PHP, downloads InvoiceShelf, prepares a SQLite database and starts the scheduler. The address is private to your Fly.io organization, so nobody else can reach the setup wizard before you do, or your customer list after.

## Why run InvoiceShelf on Fly.io

- **Your books aren't on the open internet.** Fly.io asks for a sign-in before anyone sees InvoiceShelf's own sign-in page.
- **It costs what a small business tool should.** You open an invoicing app for a few minutes at a time. The Sprite sleeps the rest of the day, and then it costs only its stored data.
- **Settings survive.** Mail and PDF settings live in a file on the Sprite's disk, so they're still there after every sleep and update.
- **No database server to run.** Everything is in one place, which also makes it easy to back up.

## After you deploy

1. Open the app and follow the setup wizard. Choose SQLite and keep the path it shows.
2. Enter your own email address and a strong password for the admin account, in place of the example ones.
3. Add your company's details and logo.
4. Create a customer and an invoice, and download the PDF to see how it looks.

To send invoices straight from the app, add your email provider's SMTP details under Settings > Mail Configuration, and turn on Send invoices as attachments under Settings > Customization > Invoices. The deploy notes below cover updates, backups and access for your team.

## Questions

### Is InvoiceShelf free?

Yes. InvoiceShelf is open source under the AGPL-3.0 license, and every feature is included. There are no paid plans, client limits or charges for each user.

### How much does it cost to self-host InvoiceShelf?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and an app you open for a few minutes a day can fit in it.

### What are the alternatives to InvoiceShelf?

FreshBooks, if you want hosted accounting. Invoice Ninja, if you need time tracking or online payments. Akaunting, if you want bookkeeping around your invoices.

### Can my customers see their invoices online?

They get a PDF, by email or however you like to send it. When you email from the app, send the invoice as an attachment, because the address here is private and customers can't open a link to it. InvoiceShelf also has a customer portal, which they can use if you make the address public. The deploy notes explain both.

### Do recurring invoices work if the server sleeps?

Yes, with one difference. InvoiceShelf makes them while the Sprite is awake, so an invoice that came due overnight appears when you next open the app. If you send retainers on the first of the month, open it that morning.

### Is my financial data safe?

It's on your own server, behind two sign-ins, and it isn't shared with a billing company. Take a copy regularly, because an invoice history is hard to rebuild. The deploy notes have the commands.

### Is InvoiceShelf good for freelancers?

Yes, it suits them well. A freelancer needs estimates, invoices, a few recurring ones and a record of expenses, and that's what it does. If you also need to track hours, use a time tracker next to it.

## Deploy InvoiceShelf on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs InvoiceShelf and gives it a private HTTPS address. A few minutes later you finish the wizard, add your logo and make your first invoice.

## Links

- [InvoiceShelf website](https://invoiceshelf.com)
- [InvoiceShelf source on GitHub](https://github.com/InvoiceShelf/InvoiceShelf)
- [InvoiceShelf docs](https://invoiceshelf.com/docs/v2/)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
