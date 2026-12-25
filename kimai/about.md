Know where the hours went, and bill every one of them. [Kimai](https://www.kimai.org) is an open source time tracker that you host yourself, and a self-hosted alternative to Toggl Track, Harvest and Clockify. Start a clock when you start work, stop it when you're done, and Kimai turns the week into reports, timesheets and invoices. It is free for any number of people, customers and projects, and your team's hours stay in your own database.

This template runs Kimai on Fly.io with its own database, an HTTPS address and an admin account that is ready when the launch ends, so you can log your first hour a few minutes after you choose Deploy.

## What you can do with Kimai

- **Track time the way you work.** Start and stop a clock, type in the hours after the fact, or fill in a whole week on one page. The calendar shows the gaps.
- **Send the invoice while the work is fresh.** Pick a customer and a month, and Kimai makes a PDF from the hours that aren't billed yet. Upload your own Word or spreadsheet template to give invoices your look.
- **Charge the right rate.** Set an hourly rate for a customer, a project, an activity or a person, and Kimai uses the most specific one.
- **See a budget run out before it does.** Give a project a budget in money or in hours, and compare it with what your team has logged.
- **Answer "what did you do in March?"** Reports show hours by person, project and month, and you can export them to a spreadsheet, CSV or PDF.
- **Connect your other tools.** Kimai has an API with a separate token for each script, so a script can log time or fetch hours for payroll.

## Kimai compared with other tools

### Kimai vs Toggl Track

Toggl Track has polished apps for Windows, Mac, iPhone and Android, and it can record what you work on in the background. Its paid plans charge for each user, each month. Kimai runs in the browser, on a computer or a phone, and includes invoices and hourly rates for any number of people. Pick Toggl Track if you want apps on every device and automatic tracking. Pick Kimai if you want one fixed cost for the whole team, and your data on your own server.

### Kimai vs Harvest

Harvest is strong after the invoice is sent: customers can pay online, and it connects to accounting tools such as QuickBooks and Xero. Its free plan is for one person with two projects, and a team pays for each seat. Kimai makes the invoice and tracks if it is paid, but it doesn't collect the money. Pick Harvest if you want payments and accounting in the same place. Pick Kimai if you already have a way to get paid and don't want to pay for each seat.

### Kimai vs Clockify

Clockify is an easy free start for a handful of people, with apps for every device. After that, a team pays for each person, and invoices are part of a paid plan. Kimai has no limit on people, and rates, budgets and invoices are included from the first day. Pick Clockify for a small team that wants apps and no server. Pick Kimai if you bill customers from the hours, or if the team is growing.

### Kimai vs solidtime

solidtime is another open source time tracker that you can host yourself, newer than Kimai, with a clean interface and a desktop app. Kimai has years of use behind it, invoice templates that you design in Word, detailed roles, and sign-in through SAML or LDAP. Pick solidtime if a desktop app and a simple timer matter most. Pick Kimai if you bill customers by the hour or have a larger team with different roles.

## Kimai Cloud or self-hosting

Kimai's makers run Kimai Cloud, with servers in Germany, updates and support included, and a price for each user. Its larger plan adds vacation and sick leave, overtime accounts, expenses and custom fields. See [Kimai Cloud's pricing](https://www.kimai.org/en/pricing).

The self-hosted edition is the full open source app: time tracking, rates, budgets, invoices, reports, teams and the API, for any number of people. The extras from the larger cloud plan are plugins that you can add, and most of them are paid. They live on your disk, so they are still there after a restart or an update. Hosting Kimai yourself normally means a server, a MySQL or MariaDB database, HTTPS, secrets and backups. This template sets them up.

## Hosting Kimai on Fly.io

This template runs Kimai on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, your invoices, your invoice templates and your plugins. The database is MariaDB. It runs next to Kimai in the same Machine and doesn't listen on the network. The launch makes your admin account and its password, the key that signs sessions, and the HTTPS address, and it tells Kimai which address to answer on. You give it your email, and that is all.

## Why run Kimai on Fly.io

- **The price doesn't grow with the team.** One Machine serves two people or twenty, so nobody shares a login to save a seat.
- **It runs close to your team.** Pick the region where people work, and the clock starts when they press the button.
- **Nobody can sign up on their own.** You add each person, so customers' names and rates stay inside the company.
- **Password guessing gets stopped.** Kimai blocks a name after five wrong tries, and the template makes sure that it counts the visitor's real address.
- **Your hours have a daily copy.** Fly.io takes a snapshot of the Volume each day and keeps it for five days.

## After you deploy

1. Copy the admin password from the first step. The launch shows it once.
2. Sign in as `admin`, and choose your language and time zone.
3. Add a customer, a project and an activity, and start the clock.
4. Add your team under Users, and set hourly rates before the first invoice.

The deploy notes below cover updates, backups, email, your own domain and a lost password.

## Questions

### Is Kimai free?

Yes. Kimai is open source under the AGPL license, with no limit on people, customers or projects. Fly.io bills the Machine and the Volume. Some plugins and Kimai Cloud cost money, and you don't need them to track time and send invoices.

### How much does it cost to self-host Kimai?

{cost} The price covers one Machine that runs both Kimai and its database, and a Volume for your data. It is the same for one person and for a whole team.

### What are the alternatives to Kimai?

Toggl Track, Harvest and Clockify are hosted time trackers with apps for every device and a price for each user. solidtime is an open source one that you can also host yourself. If you only need to write invoices, InvoiceShelf does that without a clock, and Fly.io has a template for it.

### Is Kimai hard to set up?

Not with this template. You type your email, choose a region and wait a minute or two. On a server of your own you would install a database, set up HTTPS and keep both updated.

### Can my whole team use it?

Yes. Add each person with a role: users see their own hours, team leads see their team, and admins manage customers and projects. Each person can turn on two-factor sign-in.

### Does Kimai work on a phone?

Yes, in the phone's browser. The pages fit a small screen, and you can add Kimai to the home screen so that it opens like an app.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point the domain's DNS at the app, and add the domain to Kimai's list of allowed addresses. Until you do that last part, Kimai refuses to answer on it.

### Is my data safe?

Your hours and invoices are on a Volume that is encrypted at rest, and the database accepts no connection from outside the Machine. Snapshots go back five days, so download a copy of the database now and then. The deploy notes have the command.

## Deploy Kimai on Fly.io

Choose Deploy, enter your email and pick a region. Fly.io creates the Machine, the database, the Volume and the HTTPS address, and shows your admin password. Sign in, add your first project and start the clock.

## Links

- [Kimai website](https://www.kimai.org)
- [Kimai source on GitHub](https://github.com/kimai/kimai)
- [Kimai docs](https://www.kimai.org/documentation/)
- [Kimai Cloud pricing](https://www.kimai.org/en/pricing)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
