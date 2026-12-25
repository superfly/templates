Follow almost anything from your feed reader, even the sites that stopped offering RSS. RSSHub is a free, open source RSS feed generator that you host yourself. It turns pages, social accounts, release lists and forums into feeds, with ready-made routes for thousands of sites that its community looks after. Put a short path after your server's address, and your reader gets a normal feed. It's a self-hosted alternative to paid services such as RSS.app.

This template runs RSSHub on Fly.io behind an access key, with an HTTPS address that any feed reader can use. A few minutes after you choose Deploy, you add your first route.

## What you can do with RSSHub

- **Follow sites with no feed.** Get Hacker News lists, GitHub issues, Bilibili channels, V2EX topics or package releases in the reader you already use.
- **Bring social accounts into one place.** There are routes for YouTube, Telegram, Bluesky, Instagram and X. Some need a key or a cookie from your own account.
- **Cut the noise.** Add `filter_title=AI` to an address to keep only matching items, or `limit=10` to get fewer.
- **Feed your automations.** Ask for JSON in place of RSS, and use it in a script, an n8n workflow or an AI agent.
- **Find feeds as you browse.** RSSHub Radar, the project's browser extension, tells you when the page you're on has a route.

## RSSHub compared with other tools

### RSSHub vs RSS.app

RSS.app is a hosted service that builds a feed from a page you point at, with widgets for your website and bots for Slack and Discord. It's a subscription, and each plan has a limit on feeds. RSSHub has routes that people already wrote and tested, and no limit on how many you follow, on a server small enough to fit in Fly.io's Free plan. Pick RSS.app for one unusual page, or for a widget with no setup. Pick RSSHub to follow many known sites at no cost per feed.

### RSSHub vs the public RSSHub servers

The project and its fans run public servers that anyone can use. They're a good way to try a route. Popular sites often block them, because so many people ask from one address, and they can be slow. Your own server has your traffic only, and your own keys for the sites that need them. Try a route on a public server, then run your own for the feeds you depend on.

### RSSHub vs RSS-Bridge

RSS-Bridge does a similar job in PHP, with several hundred bridges and a simple page for filling in the options. RSSHub covers many more sites, with a strong choice of Chinese ones, a browser extension and filters in the address. Pick RSS-Bridge if it has the site you need and you like its forms. Pick RSSHub for the wider choice.

## Hosting RSSHub on Fly.io

RSSHub is one Node.js server with no accounts and no database. When your reader asks for a feed, it reads the site, builds the feed, and remembers it for a few minutes. This template runs it on one VM that stays on, which Fly.io calls a Machine. The deploy makes an access key and turns it on, so your server answers only the feed addresses that carry your key. Without that, strangers would find it and use it up.

## Why run RSSHub on Fly.io

- **Your reader can check at any hour.** The Machine stays on, and hosted readers such as Feedly or Inoreader can reach its public HTTPS address.
- **It's yours alone.** Every feed needs your key, so strangers can't use your server or slow your feeds down.
- **Your keys are kept safe.** Tokens and cookies for the sites that need them go in Fly.io's encrypted secrets vault, not in a file.
- **Nothing to back up.** There's no data on the server. Save your access key and your settings, and you can make it again in minutes.

## After you deploy

1. Save the access key that the deploy shows.
2. Find a site in the [route list](https://docs.rsshub.app/routes/), and copy its path.
3. Put the path after your app's address, with your key at the end: `https://<app>.fly.dev/hackernews/best?key=<key>`.
4. Paste that address into your feed reader. New items arrive like any other feed.

The deploy notes below cover routes that need an account, sharing a feed safely, and updates.

## Questions

### Is RSSHub free?

Yes. It's open source under the AGPL-3.0 license, with every route included. On Fly.io you pay only for the server.

### How much does it cost to self-host RSSHub?

One small Machine, with no disk to pay for. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to RSSHub?

RSS.app, if you want a hosted service. RSS-Bridge, if you want another open source generator. Some readers, FreshRSS among them, can also build a feed from a simple page.

### Do I still need a feed reader?

Yes. RSSHub makes feeds, and a reader shows them. FreshRSS is a good match, and Fly.io has a template for it.

### Can I follow X, Instagram or YouTube?

There are routes for all three. Several need a key or a cookie from an account of yours, and RSSHub's docs say which. Social networks change often, so those routes break more than the others. Instagram and X can also restrict an account that a program reads with, so don't use one that you can't lose.

### Why does a route return an error?

Most often, the key is missing from the address, the route needs a setting, or the site refuses requests from servers. Open the feed in a browser to read the reason. Updating RSSHub often fixes a route that worked before.

### Can I share one feed with a friend?

Yes, without giving away your key. The deploy notes show how to make a code that opens a single feed.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. There is nothing to change in RSSHub.

## Deploy RSSHub on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the access key and the HTTPS address. A few minutes later the site that never had a feed is in your reader.

## Links

- [RSSHub docs](https://docs.rsshub.app)
- [RSSHub source on GitHub](https://github.com/DIYgod/RSSHub)
- [Feed options: filter, limit and format](https://docs.rsshub.app/guide/parameters)
- [RSSHub Radar](https://github.com/DIYgod/RSSHub-Radar)
- [Image tags](https://hub.docker.com/r/diygod/rsshub/tags)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
