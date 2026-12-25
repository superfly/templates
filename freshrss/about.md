Read the sites you chose, in the order they were posted, with no algorithm in between. FreshRSS is a free, open source RSS reader that you host yourself, and a self-hosted alternative to Feedly and Inoreader. It collects new articles from blogs, news sites, podcasts and YouTube channels, and keeps your place in sync between the browser and your phone. There is no limit on feeds, no ads, and no plan to upgrade to.

This template runs FreshRSS on Fly.io with a disk for its data and an HTTPS address. It's installed for you, so a few minutes after you choose Deploy, you sign in and add your first site.

## What you can do with FreshRSS

- **Keep up without opening twenty tabs.** New posts from every site you follow arrive in one list, sorted by category.
- **Read on your phone.** Connect an app such as Capy Reader or Read You on Android, or Reeder Classic or lire on iPhone. What you read there is marked as read everywhere.
- **Move in one step.** Bring your subscriptions from Feedly, Inoreader or any other reader with an OPML file, and take them out the same way.
- **Follow a site with no feed.** Tell FreshRSS which part of the page holds the articles, and it makes a feed from it.
- **Find that article again.** Search everything you've collected, star what matters, and add labels.
- **Share the server.** Give family or teammates their own accounts, each with their own feeds.

## FreshRSS compared with other tools

### FreshRSS vs Feedly

Feedly is polished, with good phone apps and AI features that pick out topics for you. Its free plan has a limit on sources and folders, and search is a paid feature. FreshRSS has no limits to raise, and search is included, on a server small enough to fit in Fly.io's Free plan. Pick Feedly if you want AI to sort the news for you. Pick FreshRSS if you'd rather choose for yourself.

### FreshRSS vs Inoreader

Inoreader is a favorite of heavy readers, with rules, filters and newsletters in one hosted app. Its free plan has a limit on feeds, and the rules and filters need a paid plan. FreshRSS gives you filters, saved searches and extensions at no charge. Pick Inoreader if you want newsletters and phone apps from one company. Pick FreshRSS if you want no caps and a reader that can't change its prices.

### FreshRSS vs Miniflux

Miniflux is another open source reader, loved for doing very little, very fast. It has a plain page, few settings, and a PostgreSQL database behind it. FreshRSS has themes, extensions, several ways to view your articles, and its database in a single file. Pick Miniflux if you want the plainest reader there is. Pick FreshRSS if you want to shape it to your taste.

## Hosting FreshRSS on Fly.io

A feed reader should collect articles while you're doing something else, so it has to run all the time. This template runs FreshRSS on one small VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your accounts, settings and articles. The first start installs FreshRSS and makes your admin account with the password you chose, so there's no setup wizard for a stranger to find.

## Why run FreshRSS on Fly.io

- **Feeds arrive while you sleep.** The Machine stays on and looks for new posts through the day and night.
- **One address on every device.** Your phone app and every browser use the same HTTPS address, with no open port at home.
- **Some sites deliver in an instant.** With a public address, blogs that support WebSub can push new posts to you as they publish.
- **What you read is your business.** Subscriptions, stars and history are on your own Volume, encrypted at rest. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Sign in as `admin` with the password from the deploy.
2. Open Subscription management and paste the address of a site you like. FreshRSS finds the feed.
3. Coming from another reader? Load its OPML file under Import / export.
4. Set up your phone: turn on the API, choose an API password, and enter both in your app.

The deploy notes below cover phone apps, extensions, updates, backups and a lost password.

## Questions

### Is FreshRSS free?

Yes. It's open source under the AGPL-3.0 license, with no paid edition and no limit on feeds or accounts. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host an RSS reader?

FreshRSS needs one very small Machine and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to FreshRSS?

Feedly and Inoreader, if you want a hosted service. Miniflux, if you want a plainer open source reader.

### Which phone apps work with FreshRSS?

Apps that support the Google Reader API or Fever. On Android, try Capy Reader or Read You. On iPhone, try Reeder Classic or lire. FreshRSS also works in a phone's browser.

### How often does it check for new articles?

Up to about once an hour for each feed, unless you change it. You can set a different time for one feed, such as a news site that you follow closely.

### Can I follow YouTube channels and podcasts?

Yes. Paste a channel's address or a podcast's feed as you would for a blog. For sites that offer no feed, add RSSHub, which Fly.io has a template for too.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and follow the deploy notes to change the address inside FreshRSS.

## Deploy FreshRSS on Fly.io

Choose Deploy, set a password, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you add the sites you like, and the reading comes to you.

## Links

- [FreshRSS website](https://freshrss.org)
- [FreshRSS source on GitHub](https://github.com/FreshRSS/FreshRSS)
- [Phone apps and the API](https://freshrss.github.io/FreshRSS/en/users/06_Mobile_access.html)
- [Backup](https://freshrss.github.io/FreshRSS/en/admins/05_Backup.html)
- [WebSub](https://freshrss.github.io/FreshRSS/en/users/WebSub.html)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
