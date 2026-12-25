Shorten links from your own code, on your own domain, and see who opens them. Shlink is a free, open source URL shortener that you host yourself, built around a REST API. Your shop, your newsletter or a script can make a short link with one call. One link can even send iPhone users to the App Store and Android users to Google Play. It's a self-hosted alternative to Bitly for people who build things.

This template runs Shlink on Fly.io with a disk for your links, an HTTPS address and a ready-made API key. A few minutes after you choose Deploy, your first short link works.

## What you can do with Shlink

- **Make links from any program.** One API call returns a short link, with the ending, tags, end date or visit limit you choose.
- **Send each visitor to the right place.** Use one link for several phones or languages, and let Shlink pick the page.
- **Measure a campaign.** Tag your links, make their QR codes in the web client, then compare visits by date, browser, system and the site people came from.
- **Track a newsletter.** Shlink can serve a tracking image as well as links, so you can count opens.
- **Bring your links with you.** Import them from Bitly, YOURLS, Kutt or a CSV file.
- **Run several short domains.** One server can answer for all of them, each with its own links.

## Shlink compared with other tools

### Shlink vs Bitly

Bitly is a polished service for marketing teams, with landing pages and reports. Its free plan allows a handful of new links each month, and a domain of your own needs a paid plan. Shlink puts no limit on links or API calls, on a server small enough to fit in Fly.io's Free plan. Pick Bitly if your team wants reports with no server behind them. Pick Shlink if you want an API with no meter on it.

### Shlink vs Kutt

Kutt is an open source shortener with its own web page, accounts for several people and link passwords. Shlink has the deeper API, rules that choose where a link goes, tags, and support for several domains. Pick Kutt if your team will make links by hand. Pick Shlink if your code will make them. Fly.io has a template for both.

### Shlink vs Dub

Dub is a modern link platform for marketing, with conversion tracking and partner programs. Its code is open, but running it yourself takes accounts with several cloud services. Shlink is one app with one database. Pick Dub's hosted plan if you want to follow a click all the way to a sale. Pick Shlink if you want a shortener you can host by yourself.

## Hosting Shlink on Fly.io

A short link is only as good as the server behind it, so this one is always on. The template runs Shlink on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for the links and their visits. Data is in SQLite, a database in a single file, which suits a personal or small team shortener. For a very busy one, Shlink's docs recommend a separate database server.

Shlink itself has no page for managing links. You use the project's web client, which opens in your browser and talks to your server directly. The deploy shows the address and the key to enter there.

## Why run Shlink on Fly.io

- **Links answer at any hour.** The Machine stays on, so the first click of the day is as quick as the next.
- **The web client connects at once.** It needs a public HTTPS address, and your app has one from the first deploy.
- **Real visitor statistics.** The template is set up to see the visitor's own address behind Fly.io's network, so visits from ten countries show up as ten countries once you add the location key.
- **Your data on your disk.** Links and visits are on a Volume encrypted at rest. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Save the API key that the deploy shows.
2. Open [app.shlink.io](https://app.shlink.io), choose Add a server, and enter your app's address and the key.
3. Create a short link, open it on your phone, and watch the visit arrive.
4. Add your own short domain before you share links widely.

The deploy notes below cover your domain, visitor locations, updates, backups and new API keys.

## Questions

### Is Shlink free?

Yes. It's open source under the MIT license, with no limit on links, visits or API calls. On Fly.io you pay only for the server and its disk, and for your domain if you buy one.

### How much does it cost to self-host Shlink?

One very small Machine and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Shlink?

Bitly, Dub and Short.io, if you want a hosted service. Kutt and YOURLS, if you want another open source shortener.

### Is there a web page to manage links?

Yes, the web client at app.shlink.io. It keeps your server's address and key in your own browser. You can also host the client yourself, or use only the API and the command line.

### Can I import my links from Bitly?

Yes, along with links from YOURLS, Kutt and CSV files. A Bitly link itself stays on Bitly's domain, so a copy gets a new address on yours.

### Can I see where visitors are?

Yes, once you add a free license key from MaxMind, a company that maps addresses to places. The deploy notes show the setting.

### Does Shlink store visitors' IP addresses?

Only in part. By default it removes the last part of each address before it saves the visit.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set the domain as the deploy notes show. Links on the fly.dev address keep working.

## Deploy Shlink on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the API key and the HTTPS address. A few minutes later your own code can make short links on your own server.

## Links

- [Shlink website](https://getshlink.org)
- [Shlink source on GitHub](https://github.com/getshlink/shlink)
- [Shlink docs](https://getshlink.org/documentation/)
- [Import links into Shlink](https://getshlink.org/documentation/advanced/import-short-urls/)
- [Databases Shlink supports](https://getshlink.org/documentation/supported-db-engines/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
