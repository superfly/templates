Make short links that carry your name, not somebody else's. Kutt is a free, open source URL shortener that you host yourself, on your own domain. Paste a long address, choose the ending, and share something like `go.example.com/spring-sale`. You see how often each link is opened, and nobody puts a limit on how many you make. It's a self-hosted alternative to Bitly and TinyURL, with a clean page that your whole team can use.

This template runs Kutt on Fly.io with a disk for your links and an HTTPS address. A few minutes after you choose Deploy, you create your account and make the first short link.

## What you can do with Kutt

- **Give a campaign a name people remember.** Choose the ending yourself, and say it out loud on a podcast or print it on a poster.
- **Change where a link goes.** Point a printed link at a new page later, without printing again.
- **Protect or expire a link.** Put a password on a client's download, or let an offer end by itself.
- **See what works.** Check visits by day, week, month or year, with browsers, countries and the sites people came from.
- **Make links from your own tools.** Create them from a script or a build job with the API, or from the browser extension.
- **Share the shortener.** Give each teammate an account with their own links, while the admin sees them all.

## Kutt compared with other tools

### Kutt vs Bitly

Bitly is the best-known link shortener, with QR codes, landing pages and reports for marketing teams. Its free plan allows a handful of new links each month and shows an ad page before some links open. A domain of your own needs a paid plan. Kutt has no monthly limit and no ads, on a server small enough to fit in Fly.io's Free plan. Pick Bitly for campaign reports across a large team. Pick Kutt if you want your own domain and as many links as you like.

### Kutt vs Shlink

Shlink is another open source shortener, built around an API. It can send one link to different places by phone or language, and it's managed from a separate web client. Kutt has its own web page, accounts for several people, and link passwords. Pick Shlink if your code will make most of the links. Pick Kutt if people will. Fly.io has a template for both.

### Kutt vs YOURLS

YOURLS has been around the longest and has a large collection of plugins. It runs on PHP and needs a MySQL database beside it. Kutt is newer, keeps its data in one file, and comes with passwords and expiry dates built in. Pick YOURLS if there's a plugin you need. Pick Kutt for a modern page with less to set up.

## Kutt.to or self-hosting

The project also runs Kutt as a public service at [kutt.to](https://kutt.to). It's a good way to try the page before you host your own. On your own server the links are on your domain, you decide who can make them, and the list of what you shared stays with you. If short links are printed on things you can't change, it's worth owning the address they start with.

## Hosting Kutt on Fly.io

Every short link you've shared goes through your shortener, so it should always be awake. This template runs Kutt on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the links, accounts and visit counts. Kutt keeps them in a single database file, so there's no database server to run or pay for. Sign-up is closed from the start, so strangers can't use your domain for their links.

## Why run Kutt on Fly.io

- **Links open right away.** The Machine stays on, so nobody who clicks waits for a server to start.
- **Your domain, with HTTPS.** Add a short domain, and Fly.io gets its certificate and renews it for you.
- **Unannounced links stay private.** Links and accounts are on a Volume that's encrypted at rest.
- **A copy every day.** Fly.io takes a snapshot of the Volume daily and keeps it for 5 days.

## After you deploy

1. Open the app and create the admin account right away. Until you do, anyone who opens the address can.
2. Paste a long address, choose an ending, and open your first short link.
3. Add your own short domain before you share links widely. The deploy notes show the setting that goes with it.
4. Create accounts for your team under Admin.

The deploy notes below cover your domain, email, updates and backups.

## Questions

### Is Kutt free?

Yes. It's open source under the MIT license, with no limit on links, visits or users. On Fly.io you pay only for the server and its disk, and for your domain if you buy one.

### How much does it cost to self-host a URL shortener?

Kutt needs one small Machine and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Kutt?

Bitly, TinyURL and Dub, if you want a hosted service. Shlink and YOURLS, if you want another open source shortener.

### Can I use my own domain?

Yes, and you should: it's what makes a short link look like yours. Run `fly certs add <domain>`, point its DNS at the app, and set the domain in Kutt as the deploy notes show.

### Do my old links break when I add a domain?

No. Links on the fly.dev address keep working for as long as the app has that address.

### Who can create links?

Only people with an account, and the admin creates the accounts. Each person sees the statistics of their own links.

### Does Kutt store visitors' IP addresses?

No. It uses the address to find the country, then saves only counts by browser, system, country and site. Visits from known bots aren't counted.

### Can I make links with an API?

Yes. Every account can create an API key in Settings, and Kutt's docs show each call. There are browser extensions for Chrome and Firefox too.

## Deploy Kutt on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later, your next link is short, and it's yours.

## Links

- [Kutt website](https://kutt.to)
- [Kutt source on GitHub](https://github.com/thedevs-network/kutt)
- [Kutt API docs](https://docs.kutt.to)
- [Kutt settings](https://github.com/thedevs-network/kutt#configuration)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
