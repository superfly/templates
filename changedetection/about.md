Know the moment a price drops, a product is back in stock or a page you care about changes. changedetection.io is a free, open source website change monitor that you host yourself, and a self-hosted alternative to Visualping and Distill. It checks each page on a schedule, keeps every version, highlights what was added and removed, and alerts you on Slack, Discord, Telegram, email and dozens of other services. People use it for prices, job posts, software releases, government notices and competitors' pages.

This template runs changedetection.io on Fly.io with a disk for your watches and an HTTPS address, ready for your first page a few minutes after you choose Deploy.

## What you can do with changedetection.io

- **Buy at the right time.** Get an alert when a product is back in stock or its price drops, on shops that list them in the page's data.
- **Watch only the part that matters.** Pick one section of a page with a CSS or XPath filter, and ignore the ads and the footer.
- **Wait for one word.** Get an alert only when a word you choose appears, such as "available" or "hiring".
- **Watch more than web pages.** Follow a JSON API or a PDF file for changes.
- **Get the summary, not the diff.** Have a model from OpenAI, Anthropic or Google summarize each change, with your own API key.
- **Follow changes in your reader.** Every watch can feed into an RSS reader.

## changedetection.io compared with other tools

### changedetection.io vs Visualping

Visualping is a hosted service known for visual comparisons of a page, with team features and plans sold by the number of checks a month. changedetection.io compares the text of the page, so it can show exactly which words changed, and when you host it yourself there is no check quota, on a server small enough to fit in Fly.io's Free plan. Pick Visualping if you want visual comparisons and nothing to run. Pick changedetection.io for many watches at a flat cost.

### changedetection.io vs Distill

Distill is a browser extension with a cloud service. Its free plan runs most checks in your own browser, so they stop when your computer does, with a few in its cloud. changedetection.io runs on a server around the clock, with as many watches as you add.

## Hosted changedetection.io or self-hosting

The makers of changedetection.io sell a hosted subscription with thousands of page watches included. It runs pages in real Chrome browsers, so it handles pages that need JavaScript, and there is nothing to install. See [changedetection.io](https://changedetection.io) for the plan.

Self-hosting is free under the Apache 2.0 license, and your watches, your history and your notification settings stay on your own server. This template fetches pages as plain HTML, which covers most shops, news and documentation pages. Pages that only load with JavaScript need a browser service added, which the hosted plan includes.

## Hosting changedetection.io on Fly.io

changedetection.io is one Python program with its own scheduler. It needs no database: your settings, watches and saved versions are files in one folder. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder, so your history survives restarts and updates. The launch sets the app's address, so the links in your alerts open the right page, and the app gets an HTTPS address from the first deploy.

## Why run changedetection.io on Fly.io

- **Checks run while your computer is off.** The Machine stays on for the scheduler, around the clock.
- **Your history is kept.** Every saved version sits on a Volume, and Fly.io takes a snapshot of it every day.
- **Your notification tokens are protected.** Slack, Telegram and mail settings hold tokens and passwords, and their Volume is encrypted at rest.
- **Feeds work from anywhere.** A hosted RSS reader can subscribe to your watches at the app's HTTPS address.

## After you deploy

1. Open Settings and set a password right away. Until you do, anyone who opens the address can see and change your watches.
2. Paste the address of a page you want to watch on the home page and choose Watch.
3. Add a notification service, such as Slack, Telegram or Discord, and send a test.

The deploy notes below cover backups, updates, a forgotten password and your own domain.

## Questions

### Is changedetection.io free?

Yes. It is open source under the Apache 2.0 license, with no paid edition to self-host and no limit on watches. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host changedetection.io?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to changedetection.io?

The hosted changedetection.io subscription, if you want browsers included and nothing to run. Visualping, if you want screenshot comparisons. Distill, if you want a browser extension.

### Can it track prices and restocks?

Yes, on shops that put the price and stock in the page's data, as most large shops do. Set the watch to its restock and price mode, and choose which changes alert you.

### Can it watch pages that need JavaScript?

Not as launched. Those pages need a separate Chrome browser service, and its address in the settings. Browser steps, such as logging in or clicking before a check, need it too.

### How often does it check?

Every three hours unless you set another time, for all watches or for each one. Shorter times mean faster alerts and more requests to the site you watch.

### Can several people use it?

Everyone shares one password and the same watches. For a small team that follows the same pages, that is often enough.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the app's address in `fly.toml`, so links in alerts use the new one.

## Deploy changedetection.io on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you set a password, paste in your first page and get an alert the next time it changes.

## Links

- [changedetection.io website](https://changedetection.io)
- [changedetection.io source on GitHub](https://github.com/dgtlmoon/changedetection.io)
- [changedetection.io wiki](https://github.com/dgtlmoon/changedetection.io/wiki)
- [Notification services (Apprise)](https://github.com/caronc/apprise/wiki)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
