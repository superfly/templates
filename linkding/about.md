Save a link in one click, and find it again years later. linkding is a free, open source bookmark manager that you host yourself: a fast, plain list of everything you've saved, with tags, notes and a search that works. It's a self-hosted alternative to Raindrop.io and Pinboard, and a new home for links from Pocket, which closed in 2025. It works from any browser and any phone, so your bookmarks no longer belong to one device.

This template runs linkding on Fly.io with a disk for its data and an HTTPS address. You choose a username and a password when you deploy, and the first link goes in a few minutes later.

## What you can do with linkding

- **Save the page you're on.** Click the extension in Firefox or Chrome, or a bookmarklet in any other browser. linkding fills in the title and the description.
- **Find a link by what you remember.** Search words and tags together, with `and`, `or` and `not`.
- **Save from your phone.** Install linkding from the browser on Android, and it shows up in the share menu. On an iPhone, use a shortcut or a community app.
- **Keep a reading list.** Mark a link to read later, and archive it when you're done.
- **Let tags add themselves.** A rule can tag every link from one site, so you don't have to.
- **Share what you want to share.** Show chosen bookmarks to other users, or on a public page with a feed of its own.

## linkding compared with other tools

### linkding vs Raindrop.io

Raindrop.io is a good-looking hosted app with collections, covers and phone apps, and its free plan has no limit on bookmarks. Searching inside saved pages and keeping copies of them need the Pro plan. linkding is plainer and quicker, and the list is on your own server, small enough to fit in Fly.io's Free plan. Pick Raindrop.io for a visual library and native apps. Pick linkding for a fast list of text that belongs to you.

### linkding vs Karakeep

Karakeep saves notes, images and PDFs as well as links, and fetches a readable copy of each page. It needs a bigger server, with a browser running inside it. linkding saves links, and does it with very little. Pick Karakeep to keep the content. Pick linkding to keep the address. Fly.io has a template for both.

### linkding vs your browser's bookmarks

Browser bookmarks are free and already there. They live in one brand of browser, they're hard to search, and folders fill up with links that nobody opens again. linkding works the same in every browser, with tags in place of folders, and it can import what you have. Stay with the browser for ten favorites. Use linkding when you've lost the same link twice.

## Hosting linkding on Fly.io

linkding is a small Python app that keeps everything in one folder, with its database in a single file. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. The deploy creates your account with the username and password you typed, and there is no sign-up page, so a stranger can't make an account. There's nothing left open for you to close.

## Why run linkding on Fly.io

- **You pay very little for a tool you open for seconds.** The Machine stops between uses, and a stopped Machine isn't billed for CPU or memory. The next save starts it again.
- **The same list everywhere.** Work laptop, home computer and phone all use one HTTPS address, which the extension and the share menu need.
- **Private from the start.** Your account exists before the site goes online.
- **Your links are safe on disk.** They're on a Volume encrypted at rest. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Sign in with the username and password from the deploy.
2. Install the browser extension from Settings > Integrations. Give it your app's address and the API token from the same page.
3. Export your bookmarks from the browser as an HTML file, and import it under Settings.
4. Save this page, tag it, and search for it.

The deploy notes below cover your own domain, updates, backups and a lost password.

## Questions

### Is linkding free?

Yes. It's open source under the MIT license, with no paid edition and no limit on bookmarks or users. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host linkding?

One small Machine that stops when you're not using it, and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to linkding?

Raindrop.io or Pinboard, if you want a hosted service. Karakeep or Linkwarden, if you want an open source tool that keeps copies of pages.

### Can I import my bookmarks from Chrome or Pocket?

Yes, from the HTML bookmarks file that Chrome, Firefox, Safari and most bookmark services export. If your old Pocket export is a CSV file, convert it to HTML first.

### Is there a phone app?

linkding installs from the browser and saves links from Android's share menu. Its community makes apps for iPhone and Android too, listed on linkding's site.

### Does linkding save a copy of the page?

It saves the link, title and description. To keep copies as well, use the SingleFile browser extension, which can send one to linkding, or turn on Internet Archive snapshots in the settings.

### Can other people see my bookmarks?

No, unless you turn on public sharing and share a bookmark yourself. You can add other people, and each gets a list of their own.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then add the domain to the trusted addresses, as the deploy notes show, or sign-in fails there.

## Deploy linkding on Fly.io

Choose Deploy, enter a username and a password, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later your links have one home, and you can find them in it.

## Links

- [linkding website and docs](https://linkding.link)
- [linkding source on GitHub](https://github.com/sissbruecker/linkding)
- [linkding browser extension](https://linkding.link/browser-extension/)
- [Phone apps and other community projects](https://linkding.link/community/)
- [linkding backups](https://linkding.link/backups/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
