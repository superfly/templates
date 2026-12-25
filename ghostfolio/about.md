See everything you own in one place, and know if it is really growing. [Ghostfolio](https://ghostfol.io) is an open source portfolio tracker that you host yourself, for stocks, ETFs, funds and crypto. People pick it over services such as Sharesight because it has no limit on holdings. Record what you bought at each broker and exchange, and it shows what the whole portfolio is worth today, how it has performed since you started, and where your money is concentrated.

This template runs Ghostfolio on Fly.io, always on, with its own database and an HTTPS address, so your portfolio is one tap away on your phone and nobody sells what is in it.

## What you can do with Ghostfolio

- **Put every broker on one page.** Add an account for each broker, bank and exchange, and see the total.
- **Measure your real return.** Performance counts dividends and fees, for today, this year, five years or the whole time.
- **Compare yourself with the market.** Put your chart next to an index such as the S&P 500, or next to gold.
- **Find the hidden risks.** X-ray checks your portfolio for too much in one currency, account or holding.
- **Plan the day you can stop working.** The FIRE calculator shows how your savings could grow to the amount you need.
- **Stay calm in a crash.** Zen Mode hides the daily numbers, for people who buy and hold.

## Ghostfolio compared with other tools

### Ghostfolio vs a spreadsheet

A spreadsheet is free and bends to any idea you have. Then a price formula breaks, a stock splits, and Sunday evening is gone. Ghostfolio fetches the prices, keeps the history and calculates returns the same way each time. Pick the spreadsheet for a handful of holdings. Pick Ghostfolio when you want the answer without the upkeep.

### Ghostfolio vs Sharesight

Sharesight is a hosted portfolio tracker that is strong on tax reports and on trades that arrive from your broker by themselves. Its free plan covers a small portfolio, and larger ones need a subscription. Ghostfolio has no limit on holdings or accounts, and your trades stay in your own database. Pick Sharesight for tax season. Pick Ghostfolio for privacy and an unlimited portfolio.

### Ghostfolio vs Portfolio Performance

Portfolio Performance is a respected open source program for your desktop, with very deep reports. It keeps a file on one computer. Ghostfolio is a web app, so the same portfolio opens on your phone, your laptop and your partner's tablet. Pick Portfolio Performance for detailed analysis at a desk. Pick Ghostfolio for a clear view from anywhere.

### Ghostfolio vs Firefly III and Actual Budget

Those two follow the money you spend. Ghostfolio follows the money you invest. Many people run one of each, a budget for the month and a portfolio for the decade. Fly.io has a template for both.

## Ghostfolio Premium or self-hosting

The makers of Ghostfolio run a cloud version. Its Basic plan is free, and Premium is a yearly plan with the allocation charts, the benchmarks, a professional price source and support. It is the easy choice, and it pays for the project.

Self-hosting gives you those features without a plan, for as many people as you like, with your holdings in a database that only you can open. In return, you do the updates, and prices come from free sources unless you add a paid one.

## Hosting Ghostfolio on Fly.io

Ghostfolio needs a web server, a Postgres database and a cache, and it has to stay up to collect prices. This template sets up all three. Ghostfolio and its cache run together on one VM that stays on, which Fly.io calls a Machine. The database is Managed Postgres, which Fly.io runs and backs up. The keys that protect your sign-in are made during the launch, and the app has an HTTPS address from the first minute.

## Why run Ghostfolio on Fly.io

- **Private by design.** Your net worth is in your own database, not in a company's list of customers.
- **Prices arrive while you sleep.** The Machine stays on, so the history has no holes from a laptop that was closed.
- **On your phone in a minute.** Open the address, add it to your home screen, and it works like an app.
- **The database is looked after.** Fly.io backs it up every day.
- **Sign-up closes with one switch.** After your own account, nobody else gets in unless you let them.

## After you deploy

1. Create your account right away. The first one is the admin, and until you make it, anyone who opens the URL can.
2. Save the security token. Ghostfolio uses it in place of a password, and shows it once.
3. Turn off sign-up under Admin Control.
4. Add your accounts, then your purchases, or import them from a file.
5. Add the page to your phone's home screen.

The deploy notes below cover price sources, updates and backups.

## Questions

### Is Ghostfolio free?

Yes. The software is open source under the AGPL-3.0 license, and the self-hosted version has no paid tier. Ghostfolio Premium is the makers' own hosted version. Fly.io bills for the server and the database.

### How much does it cost to self-host Ghostfolio?

{cost} The price covers one small Machine that stays on and a Managed Postgres database. It stays the same when you add accounts, holdings or family members.

### Does Ghostfolio connect to my broker?

No. You type your trades, import a CSV or JSON file, or send them through Ghostfolio's API. That also means you never give it your broker's password.

### What are the alternatives to Ghostfolio?

Sharesight, for tax reports. Portfolio Performance, for deep analysis on the desktop. Firefly III or Actual Budget, for spending in place of investments. A spreadsheet, for a very small portfolio.

### Which assets can I track?

Stocks, ETFs, funds and cryptocurrencies get their prices from Yahoo Finance and CoinGecko. You can also add your own items, such as a house, a watch or a private bond, and set the price yourself.

### Is my financial data safe?

Only someone with your security token can open your portfolio. Traffic is encrypted, and so is the database's disk. Ghostfolio sends symbols such as AAPL to the price sources, and never how much you own.

### Can my family use the same server?

Yes. Each person has their own account and token, and sees only their own portfolio. You can also share a view of yours with someone you trust.

## Deploy Ghostfolio on Fly.io

Click **Deploy on Fly.io**, pick a region and a name, and create your account when the app is up. Your first holding shows its value a minute later.

## Links

- [Ghostfolio website](https://ghostfol.io)
- [Features](https://ghostfol.io/en/features)
- [Source code on GitHub](https://github.com/ghostfolio/ghostfolio)
- [Self-hosting questions](https://ghostfol.io/en/faq/self-hosting)
- [Settings and API](https://github.com/ghostfolio/ghostfolio#self-hosting)
