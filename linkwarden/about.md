Save a link today and still be able to read it in ten years. [Linkwarden](https://linkwarden.app) is an open source bookmark manager that you host yourself, and a self-hosted alternative to Raindrop.io and to Pocket, which Mozilla shut down in 2025. Every time you save a page, it keeps a screenshot, a PDF, a clean reading copy and the page itself as one HTML file, so your bookmark still works after the site changes, moves behind a paywall or disappears. Hosting it yourself is free, for as many people as you like.

This template runs Linkwarden on Fly.io with its own Postgres database, a disk for the saved pages and an HTTPS address, ready for your first link a few minutes after you choose Deploy.

## What you can do with Linkwarden

- **Beat link rot.** Save the article you cite in a paper, and the copy is still yours when the original turns into a 404.
- **Read without the clutter.** Open a long read in the reader view, highlight the good parts and add notes in the margin.
- **Save from wherever you are.** One click in the browser extension, or the share menu in the iPhone and Android apps, and the page is in your library.
- **Research as a group.** Share a collection with colleagues for a project, and choose who can add links and who can only look.
- **Publish a reading list.** Make a collection public, and send one address to your class, your team or your readers.
- **Let the news come to you.** Follow a blog's RSS feed, and each new post is saved to a collection like any other link.

## Linkwarden compared with other tools

### Linkwarden vs Raindrop.io

Raindrop.io is a polished hosted bookmark manager with apps for every device and a generous free plan. Permanent copies of pages and search inside them are part of its paid plan, and everything is kept on its servers. Linkwarden keeps a copy of every page you save, in several formats, on a server you control. Search here covers titles, descriptions and tags. To search the saved text too, connect Meilisearch, which has a Fly.io template of its own. Pick Raindrop.io if you want nothing to run. Pick Linkwarden if the saved copy matters as much as the link.

### Linkwarden vs Karakeep

Karakeep is the other popular bookmark app to host yourself. It is built for hoarding: links, notes and images go into one stream, and AI can tag them for you. Linkwarden is more like a library, with collections inside collections, roles for each member, and a PDF and a screenshot of each page. Pick Karakeep for a quick personal inbox. Pick Linkwarden for organized collections that you share with other people. Fly.io has a template for each.

### Linkwarden vs linkding

linkding is small, fast and made for one person who wants tags, search and nothing in the way. It runs on very little memory. Linkwarden needs a larger server, because it opens each page in a real browser to save it, and gives you the reader view, highlights and shared collections in return. Pick linkding for a plain list of links. Pick Linkwarden to keep the pages too. Fly.io has a template for both.

## Linkwarden Cloud or self-hosting

Linkwarden's makers also sell a hosted version, Linkwarden Cloud. It needs no server, the updates are handled for you, and the subscription pays for the project's development. Self-hosting gives you the same app with your library on your own disk, for as many people as you like, and sign-in through providers such as Google, GitHub or Authentik. See Linkwarden's [pricing](https://linkwarden.app/#pricing) for the hosted plans.

Running it yourself usually means a server, a database, a browser that can take the screenshots, HTTPS and a secret key. This template sets all of them up on Fly.io.

## Hosting Linkwarden on Fly.io

This template runs Linkwarden on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the saved pages. The official image already holds the headless browser that takes the screenshots and PDFs, and the Machine has the memory that browser needs. Your links, tags and highlights go into a Postgres database on Fly.io's Managed Postgres, reached over your organization's private network. The launch generates the secret key and sets the app's HTTPS address, so the browser extension and the phone apps can connect from the first minute.

## Why run Linkwarden on Fly.io

- **Pages are saved while you do something else.** The Machine stays on, so the worker captures each link and checks your RSS feeds with no tab open.
- **The server does the heavy work.** A busy news page takes a real browser to capture. That happens on Fly.io, not on your laptop or your phone.
- **A copy every day.** The Volume with your saved pages gets a daily snapshot, and the database gets a daily backup.
- **Your reading stays private.** What you save says a lot about you. The Volume and the database are encrypted at rest, and Fly.io keeps the secret key encrypted in a vault.
- **Space that keeps up.** The Volume grows by itself as your library does, up to a limit you can change.

## After you deploy

1. Open the app and create your account right away. The first account is the admin.
2. Close sign-ups with the command in the second step, so nobody else can join on their own.
3. Install the browser extension, enter your app's address and save your first page.
4. Import what you have from Settings: a browser's bookmarks file, or an export from Pocket, Wallabag or Omnivore.

The deploy notes below cover updates, backups, adding people and AI tags.

## Questions

### Is Linkwarden free?

Yes. It is open source under the AGPL-3.0, and the self-hosted version has no license key, no paid tier and no price per person. On Fly.io you pay only for the server, its disk and the database.

### How much does it cost to self-host Linkwarden?

{cost} The software costs nothing. You pay for one Machine, a Volume for the saved pages and a Managed Postgres database, and the price doesn't change when you add people.

### What are the alternatives to Linkwarden?

Raindrop.io, if you want a hosted service. Karakeep, if you want one quick inbox for links, notes and images. linkding, if you only need a fast list of links with tags.

### Can I import my Pocket bookmarks?

Yes, if you saved your Pocket export before the service closed. Linkwarden reads Pocket's file directly, and also imports from Wallabag, Omnivore and the bookmarks file that every browser and most bookmark services can export.

### Does Linkwarden have a phone app?

Yes, there are official apps for iPhone, iPad and Android. Sign in with your own server's address and your account, and save pages from the share menu of any app.

### Can it save pages behind a login?

The server opens each page as a visitor, so it sees what a visitor sees. For a page that only you can open, use the browser extension, which can upload a screenshot of the page from your own browser.

### Can my team or family use it?

Yes. Add an account for each person from the admin page, then share collections and choose what each member may do: view, add, edit or delete.

### Is my data safe?

Your links are in Managed Postgres and the saved pages are on a Volume, both encrypted at rest and copied every day. Collections are private until you share one, and with sign-ups closed only you can add people.

## Deploy Linkwarden on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the database and the HTTPS address. A few minutes later you create your account, save your first page and have a copy that nobody else can take down.

## Links

- [Linkwarden website](https://linkwarden.app)
- [Linkwarden source on GitHub](https://github.com/linkwarden/linkwarden)
- [Linkwarden docs](https://docs.linkwarden.app)
- [Linkwarden Cloud pricing](https://linkwarden.app/#pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
