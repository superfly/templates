Search the web without the web keeping a file on you. SearXNG is a free, open source search engine that you run yourself. It asks Google, DuckDuckGo and many others for you, puts their answers on one page, and passes along none of your cookies and not your address. There are no ads, no accounts and no profile. It is a self-hosted alternative to Google and Kagi, and a favorite way to give AI apps web search without paying for a search API.

This template runs SearXNG on Fly.io on a private network, so it is yours alone from the first minute, with nothing to configure before you choose Deploy.

## What you can do with SearXNG

- **Ask many engines at once.** One search for "used road bike" brings back results from several engines, with the duplicates merged.
- **Give your AI web search.** Connect Open WebUI or an agent of your own, and it looks things up with no search API key.
- **Jump straight to a site.** Type `!gh` before your words to search GitHub, or use another shortcut for images, news or maps.
- **Choose who answers.** Turn engines on and off, and leave out the ones whose results you don't like.
- **Search more than pages.** Images, news, videos, maps, code and science papers each have a tab.

## SearXNG compared with other tools

### SearXNG vs Google

Google has the bigger index, instant answers, ads, and a record of what you searched for if you're signed in. SearXNG can use Google's results among others, but the request comes from your server and not from you. Pick Google for local shops and quick answers. Pick SearXNG when you'd rather not be profiled for asking.

### SearXNG vs Kagi

Kagi is a paid search engine with no ads and no tracking, and it is very good. After a short trial it is a subscription, and you trust one company with your searches. SearXNG has no subscription and no monthly quota, and the server is yours. It is small enough to fit in Fly.io's Free plan. Pick Kagi if you want polish and don't mind paying. Pick SearXNG if you want control, or search for your own apps.

### SearXNG vs DuckDuckGo

DuckDuckGo is private, free and needs no setup, with ads next to the results. SearXNG can include its results with those of other engines, and shows no ads. Pick DuckDuckGo if changing the default search engine is as far as you want to go. Pick SearXNG if you want several engines and your own rules.

### SearXNG vs Whoogle

Whoogle was the simple way to get Google results without Google. Its project ended in July 2026, because Google closed off the method it depended on. SearXNG doesn't depend on one engine: when one refuses, the others still answer. If you're looking for a Whoogle replacement, start here.

## Hosting SearXNG on Fly.io

A search page with no sign-in that is open to the internet soon fills up with bots, and then the search engines block it. That is the usual trouble with running SearXNG. This template avoids it by giving the app no public address at all: you reach it over your Fly.io organization's private network. It runs on one VM that stays on, which Fly.io calls a Machine, with no disk of its own, because there is nothing to keep. The launch generates the app's secret key, and the first search works with the settings as they are.

## Why run SearXNG on Fly.io

- **Private without a password.** Only people and apps in your Fly.io organization can reach it, so there is no login to manage and no bots to fight.
- **Your AI apps can call it directly.** An Open WebUI on Fly.io, which has a template too, reaches SearXNG at an internal address. The searches between them never cross the public internet.
- **Search engines don't see your home.** They see the server's address, not the one at your house or office.
- **Nothing to back up.** SearXNG stores no searches and no accounts. If you break it, deploy it again.

## After you deploy

1. Run the one `fly proxy` command from the deploy notes and leave it open.
2. Open `http://localhost:8080` in your browser and search for something.
3. Open Preferences and choose your engines, language and theme.
4. Add it as a search engine in your browser, so the address bar uses it.

The deploy notes below cover updates, settings, phones and Open WebUI.

## Questions

### Is SearXNG free?

Yes. It is open source under the AGPL-3.0, with no paid edition, no ads and no charge per search. On Fly.io you pay only for the Machine.

### How much does it cost to self-host SearXNG?

The software costs nothing, so the cost is the server: here, one small Machine, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to SearXNG?

Kagi, for a paid search engine without ads. DuckDuckGo or Startpage, for free private search with nothing to run. A public SearXNG instance, if you want to try it first and trust whoever runs it.

### Does SearXNG make my searches anonymous?

It hides you, not your words. The engines still receive what you typed, but from your server's address, with no cookie and no account attached. Your browser's history stays yours to clear.

### Can I use SearXNG with Open WebUI?

Yes, and it is one of the most popular uses. Turn on JSON results in SearXNG's settings, then enter its internal address in Open WebUI's web search settings. The deploy notes show both steps.

### Can I use SearXNG on my phone?

Yes. Connect the phone to your Fly.io private network with the WireGuard app, and open SearXNG in the browser. It has a layout for small screens.

### Why not use a public SearXNG instance?

You can, and it is a fine way to try it. But whoever runs that server could see your searches, and popular instances are often blocked by the big engines. With your own, there is nobody in between.

### Will search engines block my server?

Normal searching by a person or a small team is fine. Hundreds of searches in a minute will make an engine refuse for a while, and SearXNG then carries on with the others.

## Deploy SearXNG on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine on your private network. A few minutes later you open it from your own computer and run your first search that nobody else is counting.

## Links

- [SearXNG docs](https://docs.searxng.org)
- [SearXNG source on GitHub](https://github.com/searxng/searxng)
- [Why run your own instance](https://docs.searxng.org/own-instance.html)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
