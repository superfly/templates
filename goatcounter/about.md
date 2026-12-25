Find out which pages people read and where they came from, with analytics that sets no cookies and costs little to run. GoatCounter is a free, open source web analytics tool that you host yourself, and a lightweight alternative to Google Analytics and Matomo. It shows your pages, referrers, campaigns, browsers, screen sizes and countries on one simple dashboard, without tracking people across sites. You add one small script to your site, or a tracking pixel for readers without JavaScript.

This template runs GoatCounter on Fly.io with a disk for its database and an HTTPS address, ready for your first site a few minutes after you choose Deploy.

## What you can do with GoatCounter

- **See what people read.** Find this week's most-read posts, and the site, search engine or newsletter that sent each reader.
- **Count clicks and downloads.** Count a download button or an outbound link with one HTML attribute.
- **Show view counts.** Put each page's view count on the page for your readers, once you allow it in the settings.
- **Count without a script.** Use the tracking pixel, or import your web server's logs.
- **Choose who sees the stats.** Keep the dashboard to yourself, share it with a secret link, or open it to everyone.
- **Track several sites.** Add each of your websites to one GoatCounter, each with its own dashboard.

## GoatCounter compared with other tools

### GoatCounter vs Google Analytics

Google Analytics is free and detailed, and connects to Google Ads, but it sets cookies, so many sites need a consent banner, and your visitors' data goes to Google. GoatCounter sets no cookies and keeps your data on your own server, with a dashboard you can read in a minute. Pick Google Analytics if you run Google Ads and need its reports. Pick GoatCounter for clear, private numbers, on a server small enough to fit in Fly.io's Free plan.

### GoatCounter vs Umami

Umami is a larger analytics tool with custom events, funnels, retention reports and teams, and it needs a Postgres database. GoatCounter is one program with a SQLite file, built to show what people read. Pick Umami if you want to see what visitors do in an app or a shop. Pick GoatCounter for a blog, docs or a small site.

### GoatCounter vs Plausible

Plausible is a privacy-friendly analytics service made and hosted in the EU, paid after a free trial. GoatCounter has a free hosted service supported by donations, and a self-hosted edition that runs on the smallest server. Pick Plausible if you want a paid service with support. Pick GoatCounter for the lowest cost.

## GoatCounter.com or self-hosting

GoatCounter's author runs goatcounter.com, a free hosted service supported by donations. See the [GoatCounter website](https://www.goatcounter.com) for its terms.

Self-hosting keeps your statistics on your own server, at an address you choose. The cost is one small server, and this template sets it up for you.

## Hosting GoatCounter on Fly.io

GoatCounter is one Go program with a SQLite database. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, so every visit is counted. The app gets an HTTPS address from the first deploy, and your sites send their counts there. GoatCounter also supports PostgreSQL, which its author recommends for sites with millions of page views.

## Why run GoatCounter on Fly.io

- **Visitors are counted one by one.** Fly.io passes on each visitor's address, and GoatCounter reads it to tell visitors and countries apart.
- **Nothing loads from goatcounter.com.** The script and every count use your app's address. Some ad blockers still block the count.
- **Your visit history is protected.** The database is on a Volume encrypted at rest, and Fly.io takes a snapshot of it every day.
- **It costs very little.** GoatCounter runs on the smallest Machine size.

## After you deploy

1. Open the app and create your site and account right away. Until you do, anyone who opens the address can.
2. Copy the script that the dashboard shows into every page of your site.
3. Open your site in another tab, then refresh the dashboard to see the visit.

The deploy notes below cover people, email, backups, updates, more sites and your own domain.

## Questions

### Is GoatCounter free?

Yes. GoatCounter is open source under a slightly modified EUPL 1.2 license, with no paid edition. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host GoatCounter?

The software costs nothing, so the cost is the server: here, the smallest Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to GoatCounter?

GoatCounter.com, if you want it hosted. Google Analytics, if you need Google Ads reports. Umami, for funnels and custom events. Plausible, for a paid hosted service.

### Does GoatCounter need a cookie banner?

It sets no cookies for your visitors. To count unique visits, it keeps each visitor's address and browser in memory until 8 hours after their last visit, then forgets them. Its author thinks it probably needs no GDPR consent notice, but advises you to ask a lawyer if you want to be sure.

### Can I count visits without JavaScript?

Yes. Use the tracking pixel, an image tag that counts the page, or import your web server's logs.

### Can I track more than one website?

Yes. Add a site under Settings > Sites. Each site needs its own domain pointed at the app, as the deploy notes show.

### How long does it keep statistics?

Forever, unless you set a limit under Settings > Tracking.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set the domain in GoatCounter's settings. Then update the script on your pages.

## Deploy GoatCounter on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account, add the script and see your first visit.

## Links

- [GoatCounter website](https://www.goatcounter.com)
- [GoatCounter source on GitHub](https://github.com/arp242/goatcounter)
- [GoatCounter help](https://www.goatcounter.com/help)
- [How GoatCounter counts visitors](https://www.goatcounter.com/help/sessions)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
