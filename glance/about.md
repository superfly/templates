Open one page in the morning and know what's going on. Glance is a free, open source dashboard and start page that puts your feeds, YouTube channels, Hacker News, the weather, markets and new software releases side by side. It loads quickly, looks good on a phone, and shows only what you picked. It's a self-hosted alternative to start.me and to a browser window full of pinned tabs.

This template runs Glance on Fly.io behind a password, with an HTTPS address. You type your city for the weather, choose Deploy, and a few minutes later you have a start page to make your own.

## What you can do with Glance

- **Read the headlines you care about.** Blogs, Hacker News and Lobsters sit next to each other, without ads or suggestions.
- **See new videos without the homepage.** Follow the YouTube channels you like, and skip the recommendations.
- **Know when your tools have a new version.** Track releases from GitHub, GitLab, Codeberg or Docker Hub.
- **Make a page for each part of your day.** Keep one for work, one for home and one for the markets.
- **Start searching at once.** Put a search box at the top of the page, with shortcuts for the sites you search most.
- **Show anything with an API.** A custom widget can display data from any JSON address, and the community shares many ready-made ones.

## Glance compared with other tools

### Glance vs start.me

start.me is a hosted start page that you build with the mouse, with bookmarks, widgets and pages you can share with a team. Its free version shows ads, and removing them takes a subscription. Glance has no ads and no account with another company, on a server small enough to fit in Fly.io's Free plan. You set it up in a text file. Pick start.me to drag widgets around. Pick Glance for a clean, fast page that you can keep in Git.

### Glance vs Homarr

Homarr is a dashboard for the apps you run, with a drag-and-drop editor, user accounts and live data from tools such as Jellyfin and Home Assistant. Glance is closer to a morning paper: news, videos, weather and releases. Pick Homarr to open and watch your services. Pick Glance to read. Fly.io has a template for both.

### Glance vs an RSS reader

A reader such as FreshRSS keeps every article until you've read it, and counts what's left. Glance shows the newest few and lets the rest go by. Pick a reader if you don't want to miss anything. Pick Glance if an inbox of unread articles makes you tired. Plenty of people use Glance for the overview and a reader for the few blogs they love.

## Hosting Glance on Fly.io

Glance is one small program with no database. The whole page, with its columns, widgets and colors, is described in a file called `glance.yml`, which comes with the template and is easy to change. This template runs Glance on one VM that stops when nobody uses it, which Fly.io calls a Machine. The next visit starts it again in a few seconds. A password protects the page from the first minute.

## Why run Glance on Fly.io

- **It costs almost nothing when you're not looking.** The Machine stops between visits, and a stopped Machine isn't billed for CPU or memory.
- **The same page on every screen.** Set one address as the start page at work, at home and on your phone.
- **Your layout is a file.** Keep it in Git, change it, and run one command to publish it. If you break something, go back to the last version.
- **Tokens stay secret.** Keys for GitHub and other services go in Fly.io's encrypted vault, and the file holds only their names.

## After you deploy

1. Sign in as `admin` with the password from the deploy.
2. Look at the starter page, and decide what you'd change: your blogs, your channels, your projects.
3. Edit `glance.yml` and deploy again. The deploy notes show where the file is.
4. Set the address as your browser's start page.

The deploy notes below cover widgets that need a token, your own domain, updates and password changes.

## Questions

### Is Glance free?

Yes. It's open source under the AGPL-3.0 license, with every widget included. On Fly.io you pay only for the server.

### How much does it cost to self-host Glance?

Very little: one very small Machine that stops when nobody looks at it, and no disk. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Glance?

start.me, if you want a hosted page. Homarr or Homepage, if you want a dashboard for your own apps. FreshRSS, if you mostly want to read feeds.

### Do I need to know how to code?

No, but you edit a text file. Each widget is a few lines, such as a type and a list of sites, and Glance's guide has examples to copy.

### Can I add Reddit?

Reddit blocks requests from servers that don't sign in, so that widget needs a Reddit app that's already approved. Many subreddits are easier to follow in a feed reader.

### Can Glance watch my home server?

Only if the server has a public address, because Glance runs on Fly.io and not in your home. To be told when a site goes down, use Uptime Kuma, which Fly.io also has a template for.

### Can several people use it?

Yes. You can add more sign-ins, and everyone sees the same pages. For a different page for each person, deploy one for each: they cost little.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. There is nothing to change in Glance.

## Deploy Glance on Fly.io

Choose Deploy, enter your city and a password, and Fly.io creates the Machine and the HTTPS address. A few minutes later your browser opens on a page that shows only what you asked for.

## Links

- [Glance source on GitHub](https://github.com/glanceapp/glance)
- [Configuration guide](https://github.com/glanceapp/glance/blob/main/docs/configuration.md)
- [Example pages](https://github.com/glanceapp/glance/blob/main/docs/preconfigured-pages.md)
- [Community widgets](https://github.com/glanceapp/community-widgets)
- [Autostop on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
