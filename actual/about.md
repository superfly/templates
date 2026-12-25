Know what you can spend before you spend it, without paying a subscription to find out. Actual Budget is a free, open source budgeting app and a self-hosted alternative to YNAB. You give every dollar a job, see what is left in each category, and carry the rest into next month. It is fast because your budget lives on your device and syncs through a server you own, so it opens at once and works offline. There is no subscription, no ads, and nobody else reading your spending.

This template gives you that server on Fly.io, with HTTPS and an encrypted disk, so your budget is on your laptop and your phone a few minutes after you choose Deploy.

## What you can do with Actual Budget

- **Know what you can spend today.** Put your income into envelopes such as rent, groceries and holidays, and each one shows what is left.
- **Bring your YNAB history with you.** Import a YNAB budget with its accounts, categories and past transactions, and carry on from there.
- **Budget from the couch and the checkout.** Open the same budget on a laptop and a phone. Add a purchase with no signal, and it syncs later.
- **Let the app do the sorting.** Rules rename payees and pick categories, so an import from your bank arrives mostly done.
- **See where the money went.** Build reports for net worth, cash flow and spending by category.
- **Plan as a couple.** Two people can open one budget, each on their own devices.

## Actual Budget compared with other tools

### Actual Budget vs YNAB

YNAB made envelope budgeting popular, and it comes with bank connections, polished phone apps and a lot of teaching. It is a yearly or monthly subscription. Actual Budget uses the same idea of giving each dollar a job, costs nothing, and keeps the data with you, on a server small enough to fit in Fly.io's Free plan. Pick YNAB if you want bank connections working on day one and classes to go with them. Pick Actual Budget if you know the method and would rather not pay a subscription to use it.

### Actual Budget vs Monarch

Monarch shows your whole financial life: every account, investments, and spending trends, fed by bank connections. It is a paid subscription with no free plan. Actual Budget is about deciding where money goes before you spend it. Pick Monarch to watch many accounts in one dashboard. Pick Actual Budget to run a hands-on budget on your own server.

### Actual Budget vs Firefly III

Firefly III is the other well-known self-hosted money app. It keeps double-entry books, handles many currencies and has deep reports. Actual Budget is quicker to learn, works offline and is built around the monthly budget. Pick Firefly III to record and study everything. Pick Actual Budget to keep this month's spending on plan. Fly.io has a template for each, so you can try both.

## Hosting Actual Budget on Fly.io

The app needs a server for one job: to keep your devices in step. Browsers also insist on HTTPS before they will run it. This template covers both. It runs Actual Budget on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your budget files. If only you use it, you can choose a Sprite instead: a Linux VM that sleeps between uses and keeps its disk. There is no database to set up and no configuration to write.

## Why run Actual Budget on Fly.io

- **Your phone and laptop always find the server.** It has a public HTTPS address, so they sync from anywhere, with no VPN and no port open at home.
- **Your finances stay yours.** The budget is on your own Volume, encrypted at rest. Turn on Actual's end-to-end encryption, and the synced file on the server can't be read without your password.
- **Two ways to run it.** Take the Machine for a household, or the Sprite if you budget alone and want it asleep the rest of the time.
- **A daily copy.** On the Machine, Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## After you deploy

1. Open the app and choose the server password right away. It is the key to every budget on the server, so make it a long one.
2. Start a new budget, or import your file from YNAB.
3. Add your accounts, then import a file from your bank or type in this month's transactions.
4. Open the same address on your phone and add it to the home screen.

The deploy notes below cover updates, backups and a forgotten password.

## Questions

### Is Actual Budget free?

Yes. It is open source under the MIT license, with no paid edition and no charge per user or account. On Fly.io you pay only for what the server uses.

### How much does it cost to self-host Actual Budget?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. A Sprite costs less when you open your budget only now and then. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Actual Budget?

YNAB, for the same method as a paid service. Monarch, for a dashboard of all your accounts. Firefly III, for detailed self-hosted bookkeeping. A spreadsheet also works, until you want it on two phones.

### Can I import my YNAB budget?

Yes. Actual Budget imports files from the current YNAB and from the older YNAB 4, including your accounts, categories and transactions. Check the balances afterward, and you can cancel the subscription when you're happy.

### Does Actual Budget sync with my bank?

It can, through a service that you sign up for: SimpleFIN in North America, or Enable Banking in Europe, for example. Without one, download a file from your bank and import it. It reads CSV, QIF, OFX, QFX and CAMT files, and your rules sort the entries.

### Is there a mobile app?

The web app is made for phones too. Open your server's address in the phone's browser and add it to the home screen. It then opens like an app and works offline.

### Is my data safe?

The connection uses HTTPS, the disk is encrypted at rest, and a password guards the server. For more, turn on end-to-end encryption in the settings, so only people with your encryption password can read the budget.

### Can two people share a budget?

Yes. Anyone with the server password can open the same budget on their own device, and changes sync between you. If you want separate sign-ins, connect an OpenID provider such as Pocket ID, which Fly.io also has a template for.

## Deploy Actual Budget on Fly.io

Choose Deploy, pick a Machine or a Sprite, and give the app a name. Fly.io creates the server, its disk and the HTTPS address. A few minutes later you set a password, bring in your YNAB file and put this month's money to work.

## Links

- [Actual Budget website](https://actualbudget.org)
- [Actual Budget docs](https://actualbudget.org/docs/)
- [Move from YNAB and other apps](https://actualbudget.org/docs/migration/)
- [Actual Budget source on GitHub](https://github.com/actualbudget/actual)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
