Read everything you follow in one quiet list, and get to the end of it. [Miniflux](https://miniflux.app) is an open source RSS reader that you host yourself, a self-hosted alternative to Feedly and Inoreader for people who want less in the way. New posts from blogs, news sites, YouTube channels and podcasts arrive in plain text on a plain page, with the trackers taken out. People pick it because it's fast, because the keyboard does everything, and because there is no feed limit, no ads and no paid tier to nudge you toward.

This template runs Miniflux on Fly.io with its own Postgres database and an HTTPS address, so you can sign in and add your first feed a few minutes from now.

## What you can do with Miniflux

- **Clear a morning's news before the coffee is cold.** Press `j` and `k` to move through articles, `v` to open the original, and `m` to mark one as read.
- **Read the whole article, not the teaser.** For a feed that sends two lines and a link, Miniflux can fetch the page and keep only the text.
- **Pick up on your phone where you stopped.** Connect NetNewsWire or Reeder Classic on an iPhone, or Capy Reader on Android. Your place stays in sync.
- **Follow YouTube without the algorithm.** Paste a channel's address and its new videos show up in your list, and play there.
- **Mute what you're tired of.** A filter rule can drop every post with "sponsored" in the title, for one feed or for all of them.
- **Send the good ones onward.** Save an article to linkding, Karakeep, Wallabag or Instapaper with one key, or have new posts from one feed pushed to your phone with ntfy.

## Miniflux compared with other tools

### Miniflux vs Feedly

Feedly is a polished hosted service with its own phone apps and AI features that sort the news for you. Its free plan has a limit on sources and folders, shows ads, and leaves out search. Miniflux has none of those limits and searches the full text of everything it has collected. Pick Feedly if you want software to choose what matters. Pick Miniflux if you'd rather choose the sources and read them in order.

### Miniflux vs Inoreader

Inoreader suits heavy readers who want newsletters, rules and feeds in one hosted app, and its free plan has a limit on feeds. Miniflux does filters and rewrite rules at no charge, but it won't take in your newsletters. Pick Inoreader if half of your reading arrives by email. Pick Miniflux if it comes from the web and you want it on a server of your own.

### Miniflux vs FreshRSS

FreshRSS is the other open source reader people weigh. It has themes, extensions and several ways to lay out your articles, and a small server with no separate database is enough for it. Miniflux has one layout and no plugins, on purpose, with a Postgres database behind it. Pick FreshRSS if you like to shape your tools, or want the smaller bill. Pick Miniflux if you want to open it, read and leave. Fly.io has a template for each.

## Miniflux Hosting or self-hosting

The developer of Miniflux runs a [hosted version](https://miniflux.app/hosting.html) with the same code, for a small yearly fee. If you want one account and nothing to run, take it: it costs less than a server, and it pays the person who writes the software.

Self-hosting is for when you want more than one reader's account. Your family or team can each have their own, with their own feeds. You decide how often feeds are checked and how long articles are kept, you can turn on sign-in through your own OpenID Connect provider, and the database is yours to query. Doing that by hand means a server, PostgreSQL, HTTPS and an admin account. This template sets up all of it.

## Hosting Miniflux on Fly.io

Miniflux is a single small program that keeps everything in PostgreSQL, so the database is most of the work of hosting it. This template creates one on Fly.io's Managed Postgres and connects it over your organization's private network. Miniflux itself runs from its official Docker image on one small VM that stays on, which Fly.io calls a Machine, with no disk of its own to look after.

The launch also makes your admin account with a generated password, and sets the reader's public address so links and phone apps work from the start. Nobody else can sign up, because Miniflux has no sign-up page. You add each person yourself.

## Why run Miniflux on Fly.io

- **Feeds are collected while you're away.** The Machine stays on, so Miniflux checks your sources through the day and night and the list is ready when you open it.
- **Years of articles in a real database.** Stars, read marks and full-text search live in Managed Postgres, which is encrypted at rest and backed up every day.
- **One address for every device.** Your browser, phone and tablet use the same HTTPS address, with no port to open at home.
- **Your reading list stays private.** What you follow says a lot about you. Here it sits in your own database, and the password and database address are kept encrypted in a vault as Fly.io secrets.

## After you deploy

1. Save the admin password that the launch shows you, and sign in as `admin`.
2. Add a site you like. Paste its address, and Miniflux finds the feed.
3. Coming from another reader? Import its OPML file and every feed arrives at once.
4. Reading on your phone? Turn on Google Reader or Fever under Integrations, and enter those details in the app.

The deploy notes below cover phone apps, new users, updates, backups and a lost password.

## Questions

### Is Miniflux free?

Yes. Miniflux is open source under the Apache 2.0 license, with every feature included and no limit on feeds or users. On Fly.io you pay for the Machine and the database it runs on.

### How much does it cost to self-host Miniflux?

{cost} That covers one very small Machine and a Managed Postgres database. Adding feeds or accounts for your family doesn't add a fee.

### What are the alternatives to Miniflux?

Feedly and Inoreader, if you want a hosted service with phone apps of its own. FreshRSS, if you want an open source reader with themes and extensions. Miniflux Hosting, if you want Miniflux itself with no server.

### Which phone apps work with Miniflux?

Many, through its own API, the Google Reader API or the Fever API. On iPhone and Mac, try NetNewsWire, Reeder Classic or Unread. On Android, try Capy Reader, Read You or Microflux. Miniflux also works well in a phone's browser, and you can add it to the home screen.

### Can I move from Feedly to Miniflux?

Yes. Export your feeds from Feedly as an OPML file and import it into Miniflux under Feeds. Your sources and folders come across. Read marks and saved articles stay behind.

### Can Miniflux follow a site that has no RSS feed?

Not on its own. Pair it with RSSHub, an open source tool that makes feeds for many sites that offer none, and paste the feed it gives you into Miniflux. Fly.io has a template for RSSHub too.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Miniflux's base address as the deploy notes show.

## Deploy Miniflux on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database and the HTTPS address. Then sign in with the password you're shown, add three sites you'd miss if they stopped, and let the reading come to you.

## Links

- [Miniflux website](https://miniflux.app)
- [Miniflux source on GitHub](https://github.com/miniflux/v2)
- [Miniflux documentation](https://miniflux.app/docs/)
- [Apps that work with Miniflux](https://miniflux.app/apps.html)
- [Miniflux Hosting](https://miniflux.app/hosting.html)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
