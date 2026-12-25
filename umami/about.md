Know where your visitors come from and what they do, without cookies or handing your data to Google. Umami is a free, open source web analytics tool that you host yourself, and a privacy-friendly alternative to Google Analytics. One small script on your site records page views, visitors, referrers, devices and countries, and the events you choose to track. Funnels, goals, journeys and retention reports show what people do after they arrive, on a dashboard that anyone on your team can read.

This template runs Umami on Fly.io with a Managed Postgres database, generated keys and an HTTPS address, ready to track your first site a few minutes after you choose Deploy.

## What you can do with Umami

- **See which campaign works.** Read the UTM tags in your links, and see which newsletter, ad or post brought each visitor.
- **Count the clicks that matter.** Add a `data-umami-event` attribute to a button or link, and Umami counts every click on it.
- **Find where people leave.** Build a funnel from landing page to checkout, and see the step where visitors drop off.
- **Share stats without an account.** Send a client a share link to one site's dashboard.
- **Track all your sites.** Add every website and app to one Umami, and switch between them on the dashboard.
- **Ask your agent.** Let an AI agent read your traffic through Umami's read-only MCP server, with an API key.

## Umami compared with other tools

### Umami vs Google Analytics

Google Analytics is free and detailed, and connects to Google Ads, but it sets cookies, so many sites need a consent banner, and your visitors' data goes to Google. Umami sets no cookies, stores no IP addresses, and keeps the data in your own database, with a dashboard that fits on one screen. Pick Google Analytics if you run Google Ads and need its reports. Pick Umami for clear numbers and data you own.

### Umami vs Plausible

Plausible is a privacy-friendly analytics service made and hosted in the EU, paid after a free trial, with a self-hosted community edition. Umami has a free hosted plan and a self-hosted edition that needs only Postgres, with funnels, journeys and retention reports included. Plausible's self-hosted edition leaves funnels and journeys out. Pick Plausible if you want a paid hosted service in the EU. Pick Umami for product reports and free self-hosting.

### Umami vs GoatCounter

GoatCounter is even smaller: one program and a SQLite file that count pages, referrers and countries. Umami adds custom events, funnels, goals, teams and share links. Pick GoatCounter for the simplest count of what people read. Pick Umami when you want to know what visitors do.

## Umami Cloud or self-hosting

The makers of Umami run Umami Cloud, with a free Hobby plan for small sites and paid plans for more events and websites. See [Umami's pricing page](https://umami.is/pricing) for its plans.

Self-hosting is free under the MIT license, with no event limit, and your visitors' data stays in your own database. The cost is the server and the database. This template sets up both.

## Hosting Umami on Fly.io

Umami is a Node.js app that keeps everything in PostgreSQL. This template runs it on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. The launch creates a Managed Postgres database, connects Umami to it, and generates the keys for sessions and two-factor sign-in. The database starts on the Developer plan, which pauses when nothing is connected, so the first page view after a quiet time waits while it wakes. Umami's script loads in the background, so your visitors never wait for it.

## Why run Umami on Fly.io

- **Umami sees the visitor, not the proxy.** Fly.io passes on each visitor's address, and the template tells Umami which header holds it, so countries are right.
- **Room for years of page views.** Move the database to a larger plan from the dashboard, and Umami's connection stays the same.
- **Your visitors' data is protected.** Managed Postgres encrypts it at rest and in transit, and takes a backup every day.
- **Pick a region near you.** Run Umami in one of Fly.io's regions around the world, close to where you and your team read the dashboard.

## After you deploy

1. Sign in as `admin` with the password `umami`, and change it right away. Until you do, anyone who knows this default can get in.
2. Under Websites, add your site, then select Edit and copy the tracking code into the `<head>` of every page.
3. Open your site in another tab and watch the visit arrive in Realtime.

The deploy notes below cover people, backups, updates, ad blockers, a lost password and your own domain.

## Questions

### Is Umami free?

Yes. Umami is open source under the MIT license, with no paid edition to self-host and no event limit. On Fly.io you pay for the Machine and the database.

### How much does it cost to self-host Umami?

The software costs nothing, so the cost is the server and the database: here, one small Machine and a Managed Postgres database, billed by Fly.io. This page shows that monthly cost before you deploy. A busy site moves to a larger database plan.

### What are the alternatives to Umami?

Umami Cloud, if you want it hosted. Google Analytics, if you need Google Ads reports. Plausible, for a paid hosted service in the EU. GoatCounter, for the smallest setup.

### Does Umami need a cookie banner?

Umami's tracker sets no cookies, and Umami doesn't store IP addresses. Whether your site needs a notice depends on what else it uses and on your local law.

### Do ad blockers block self-hosted Umami?

Some do, by the script's name or address. Pick a domain that doesn't start with `umami.`, and rename the script and its endpoint, as the deploy notes show.

### Can I track more than one website?

Yes. Add each site under Websites, and each gets its own tracking code and dashboard.

### How long does Umami keep data?

Until you delete it. Move a busy site to a larger database plan before the Developer plan's storage fills.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and open Umami there. Then copy the tracking code again and replace the old one on your sites.

## Deploy Umami on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database and the HTTPS address. A few minutes later you change the password, add your site and watch your first visitor arrive.

## Links

- [Umami website](https://umami.is)
- [Umami source on GitHub](https://github.com/umami-software/umami)
- [Umami docs](https://docs.umami.is/docs)
- [Track events](https://docs.umami.is/docs/track-events)
- [Avoid ad blockers](https://docs.umami.is/docs/bypass-ad-blockers)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
