See who visits your website and what they do there, and keep the numbers on your own server. [Matomo](https://matomo.org) is open source web analytics, and people choose it as a self-hosted Google Analytics alternative. It counts visits, pages, campaigns, goals and sales, and it shows each visit as a timeline you can read. Nobody samples the data, and nobody else gets a copy of it.

This template runs your own Matomo on Fly.io with its database next to it. You open the address, make your account and paste one piece of code into your site. It suits a shop, a public body or an agency with a list of client sites, and anyone who has to answer the question "where does the visitor data go?"

## What you can do with Matomo

- **See what brings people in.** Compare search, social posts, other sites and your own campaigns, and see which of them lead to a sale.
- **Follow a single visit.** The visits log shows the pages, clicks and searches of one visitor in order. It can explain a drop in sign-ups that a chart only shows.
- **Set goals and track orders.** Count sign-ups and downloads, or connect a shop to see revenue for each channel.
- **Manage tags without a developer.** Matomo has its own tag manager for the scripts you would otherwise add by hand.
- **Watch many sites in one place.** Give each client or colleague access to their own sites only.
- **Respect your visitors.** Matomo hides part of each IP address from the start. It can also run without cookies, and it has an opt-out form for your privacy page.

## Matomo compared with other tools

The choice is mostly between depth and simplicity, and who holds the data.

### Matomo vs Google Analytics

Google Analytics is free, runs on Google's servers and works closely with Google Ads. Your visitors' data goes to Google. Matomo has the reports that people knew from the older Google Analytics, and it runs on a server you control. Pick Google Analytics if Google Ads is the center of your marketing. Pick Matomo if you want to own the data, or if your legal team asks where it is stored.

### Matomo vs Umami

Umami is small and quick to read, with one clean dashboard and no cookies. Matomo goes much deeper, with visitor timelines, shop reports, a tag manager and a marketplace of plugins. Pick Umami if you want a few clear numbers. Pick Matomo if marketing people will work in it every day. Fly.io has a template for each.

### Matomo vs Plausible

Plausible is a light, privacy-friendly service from the EU, and it shows the main numbers on one page. You can host its community edition too. Matomo asks for more of your time and gives you more to work with, such as single visits and a full e-commerce report. Pick Plausible for a blog or a simple product site. Pick Matomo when you need to know why people leave the checkout.

## Matomo Cloud or self-hosting

The company behind Matomo sells a hosted version, Matomo Cloud. Its price follows your traffic, and it includes updates, backups and the paid features. It is a good fit if nobody on the team wants to look after a server.

Your own copy is free to use, with no limit on sites, people or visits except the size of the server. You add the paid plugins one by one if you need them. Many teams start here, because the data stays in their own database from the first visit.

## Hosting Matomo on Fly.io

Matomo needs PHP, a web server and a MySQL or MariaDB database. This template runs all of it on one VM that stays on, which Fly.io calls a Machine. The database runs beside Matomo, and both keep their data on a disk of their own, which Fly.io calls a Volume. The setup page already has the database details in it. The template also passes on each visitor's real address, so locations and unique visitors are correct.

## Why run Matomo on Fly.io

- **Your visitors' data stays with you.** It lives in your own database on an encrypted disk, and only Matomo can reach that database.
- **Choose where the data is.** Pick a region in Europe, North America or somewhere else when you deploy, and tell your legal team its name.
- **Always there to count.** Your site can send a visit at any hour, so the app stays on.
- **Your own address.** Use a name such as stats.example.com, and Fly.io takes care of the certificate.
- **One price for all your sites.** Add another site or another colleague, and the server costs the same.

## After you deploy

1. Open the address and finish the setup right away, before you share it. Press **Continue to Matomo** on the last page to close it.
2. Copy the tracking code into your site, or use the plugin for WordPress.
3. Visit your site once and find yourself in the visits log.

The deploy notes below cover email, reports on a schedule, updates and backups.

## Questions

### Is Matomo free?

The version you host yourself is free and open source under the GPL. You pay for the server. Some extra features, such as heatmaps and A/B tests, are paid plugins from Matomo's makers.

### How much does it cost to self-host Matomo?

{cost} The price covers every site you track on that server.

### Is Matomo GDPR compliant?

It gives you the tools for it: data on your own server, shortened IP addresses, tracking without cookies, an opt-out form, and a way to find or delete one person's data. How you set it up and what you tell visitors still decide the answer, so ask your own adviser about consent.

### Can I import my Google Analytics data?

Yes. Matomo has a free importer plugin for Google Analytics 4. It copies reports for past days, so your history doesn't start from zero.

### Does it work with WordPress and Shopify?

Yes. Matomo lists plugins and guides for WordPress, Shopify and many other site builders. For anything else, you paste the tracking code into the page.

### How much traffic can it handle?

The size in this template fits a small site. When reports get slow, make them on a schedule, which the deploy notes explain. For a busier site, give the Machine more memory: Matomo's [sizing guide](https://matomo.org/faq/on-premise/matomo-requirements/) says how much.

### How do updates work?

Matomo tells you when a new version is out. You update it in the browser, with one button for the new files and one for the database when the version needs it. Take a snapshot of the disk before you do.

### What are the alternatives to Matomo?

Google Analytics, if Google Ads is the center of your marketing. Umami or Plausible, for a few clear numbers on one page. Matomo Cloud, for the same reports with no server to look after.

## Deploy Matomo on Fly.io

Deploy the template, finish the setup, and add the code to one site. Leave your current analytics in place for a week and compare the two. When the numbers make sense to you, switch the rest of your sites over.

## Links

- [Matomo website](https://matomo.org)
- [User guides](https://matomo.org/guides/)
- [Integrations](https://matomo.org/integrate/)
- [Source code](https://github.com/matomo-org/matomo)
