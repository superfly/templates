Find out where your money goes, and keep the answer to yourself. Firefly III is a free, open source personal finance manager that you host yourself, and it tracks every account, bill and transfer. People pick it as a self-hosted alternative to Monarch and YNAB, or as the place to go after Mint closed, because the records stay with them. There is no subscription, and it sends nothing to other servers unless you tell it to.

This template runs Firefly III on Fly.io with HTTPS, a database and an encrypted disk already set up, ready for your first account a few minutes after you choose Deploy.

## What you can do with Firefly III

- **See everything in one place.** Checking, savings, credit cards, cash and loans each have a balance, and the front page shows how they changed.
- **Set budgets that fit your life.** Give groceries a monthly amount, and watch how much of it is left as you spend.
- **Teach it once.** Write a rule such as "anything from this shop is Groceries", and every new transaction follows it.
- **Save toward something.** Piggy banks set money aside for a holiday or a new laptop, and show how far along you are.
- **Handle more than one currency.** Keep euros and dollars side by side if you live, work or travel across borders.
- **Look back over years.** Reports split income and spending by budget, category or tag for any period you choose.

## Firefly III compared with other tools

### Firefly III vs Monarch

Monarch links to your banks, adds investments and gives you a polished dashboard and phone apps, for a yearly or monthly subscription. Firefly III costs nothing, you own the database, and its small server can fit in Fly.io's Free plan. You bring the data in yourself, by hand or with its importer. Pick Monarch if automatic bank connections matter most. Pick Firefly III if you want full control of your records, with no company holding them.

### Firefly III vs YNAB

YNAB teaches one method: give every dollar a job before you spend it. Firefly III doesn't insist on a method. It records what happened in detail and lets you add budgets on top. Pick YNAB if you want a system to follow and are happy to subscribe. Pick Firefly III if you want a complete record that you can shape your own way.

### Firefly III vs Actual Budget

Both are free and self-hosted. Actual Budget is an envelope budgeting app that is quick to learn and works offline. Firefly III is closer to real bookkeeping: double-entry records, many currencies, rules and an API. Pick Actual Budget to plan this month. Pick Firefly III to understand the last five years. Fly.io has a template for each.

## Hosting Firefly III on Fly.io

A usual Firefly III install means PHP, a web server, a database and a certificate. This template puts all of it in one place. It runs Firefly III on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the receipts you attach. The first visit after a pause starts it again. The launch generates the app's encryption key and sets its HTTPS address, so there is nothing to edit first.

## Why run Firefly III on Fly.io

- **You pay for the time you use it.** Most people open their finances a few times a week. The Machine stops in between and starts when you come back.
- **Open it anywhere.** Check a balance from your phone in a shop, on an HTTPS address, with no VPN into your home network.
- **Private by design, on a private disk.** Firefly III doesn't call home, and its database sits on a Volume that is encrypted at rest.
- **Sign-up closes itself.** After your account exists, a stranger who finds the address can't register.
- **Room to go back.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## After you deploy

1. Open the app and register right away. The first account is the owner, and sign-up closes behind you.
2. Follow the short setup: your bank account, your currency and today's balance.
3. Add a few transactions and one budget, and see the charts fill in.
4. Turn on two-factor authentication in your profile.

The deploy notes below cover updates, backups and the daily job for recurring transactions.

## Questions

### Is Firefly III free?

Yes. It is open source under the AGPL-3.0, with no paid edition and no charge per user or account. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Firefly III?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The Machine stops when nobody uses it, which lowers the bill. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Firefly III?

Actual Budget, for simpler self-hosted envelope budgeting. YNAB, for the same envelope idea as a paid service. Monarch, for bank connections and investments in one dashboard.

### Can Firefly III import from my bank?

Yes, with its companion app, the Data Importer, which you run separately. It reads CSV and CAMT.053 files from your bank, and it can connect through SimpleFIN or Enable Banking. You can also type transactions in, and rules fill in the rest.

### Is there a Firefly III mobile app?

The web page works on a phone. The community also makes apps that connect to your own server, such as Waterfly III and Abacus.

### Is Firefly III hard to set up?

On your own server it takes some work: PHP or Docker, a database, a certificate and a key. This template sets all of that up. You choose a name, open the page and create your account.

### Can my partner use it too?

Yes. Invite them from the administration pages, and they get their own sign-in. Each person has separate books, so a couple who want one shared picture often use a single account.

### Is my financial data safe?

The page uses HTTPS, the disk is encrypted at rest, and Firefly III supports two-factor sign-in. It contacts no outside service until you connect one. Use a long password, since the page is on the internet.

## Deploy Firefly III on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you register, add your first account and start to see where the money goes.

## Links

- [Firefly III source on GitHub](https://github.com/firefly-iii/firefly-iii)
- [Firefly III docs on GitHub](https://github.com/firefly-iii/docs)
- [Data Importer](https://github.com/firefly-iii/data-importer)
- [Waterfly III for Android](https://github.com/dreautall/waterfly-iii)
- [Stop and start on demand](https://docs.fly.io/launch/autostop-autostart)
