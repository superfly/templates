Save the whole page, so you can still read it after the site is gone. Karakeep, once called Hoarder, is a free, open source app for keeping links, notes, images and PDFs in one place. When you save a link, it opens the page in a real browser and keeps the title, a screenshot and the readable text. It's a self-hosted alternative to Raindrop.io and mymind, and a good place to go after Pocket, which closed in 2025.

This template runs Karakeep on Fly.io together with the Chrome browser it needs, with a disk for what you save and an HTTPS address. A few minutes after you choose Deploy, you save your first page.

## What you can do with Karakeep

- **Save from anywhere.** Use the extension for Chrome, Firefox or Safari, or the apps for iPhone and Android.
- **Read later, even offline.** The phone apps keep your saved articles for the train or the plane.
- **Keep what might disappear.** Store a full copy of a page, so a deleted article or an old recipe stays readable.
- **Collect more than links.** Add a note, a photo or a PDF next to the pages that belong with it.
- **Plan together.** Share a list with somebody else who has an account, or publish it as a page that anyone can read.
- **Let it sort itself.** Follow RSS feeds, and let rules put new items in the right list.

## Karakeep compared with other tools

### Karakeep vs Pocket

Pocket was the reading list that many people used until Mozilla closed it in 2025. Karakeep does the same job: save with one click, read a clean copy later, on the phone or the computer. It imports a Pocket export file, if you still have yours. This time the server is yours, so nobody can switch it off.

### Karakeep vs Raindrop.io

Raindrop.io is a polished hosted bookmark manager with a free plan and no limit on bookmarks. Permanent copies of pages are part of its paid plan. Karakeep keeps the text and a screenshot of every page by default, and takes notes and images too. Pick Raindrop.io if you want nothing to run. Pick Karakeep if the copies matter to you and you'd like them on your own disk.

### Karakeep vs linkding

linkding is a fast, plain list of links with tags and search. It needs very little server and stops when you're not using it. Karakeep does much more with each page, and stays on to do it. Pick linkding if you only need to find the address again. Pick Karakeep if you want to keep what was on the page. Fly.io has a template for both.

## Karakeep Cloud or self-hosting

Karakeep Cloud is run by the people who make Karakeep. It includes search and AI tags with no setup. It has a small free plan to try and a paid plan for bigger collections, and Karakeep's [pricing page](https://karakeep.com/pricing/) lists both.

Self-hosting has no limit on bookmarks, and your reading history stays with you. This template starts with the parts that most people need first: saving, reading, lists, notes, highlights and copies of pages. Search and AI tags are left out to keep the server small. You can add AI tags with your own OpenAI key. If search across thousands of pages is what you're after, begin with Karakeep Cloud.

## Hosting Karakeep on Fly.io

Karakeep needs a browser on the server, because many pages show nothing until their scripts run. Setting that up safely is the hard part, and this template does it for you. Karakeep and Chrome run as two containers on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your bookmarks and saved pages.

## Why run Karakeep on Fly.io

- **Pages are saved while you do something else.** The Machine stays on, so a link from your phone is fetched at once.
- **The browser is out of reach.** Chrome runs beside Karakeep in the same Machine, with no public address of its own.
- **One address for every device.** The extension, the phone apps and the web page all use the same HTTPS address.
- **Your collection is on your own disk.** The Volume is encrypted at rest and can grow with your archive. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Open the app and create your account right away. The first account is the admin, and until you close sign-up, anyone who opens the address can make one.
2. Turn off sign-ups with the one line in the deploy notes.
3. Install the browser extension or the phone app, and give it your app's address.
4. Save a long article, wait a moment, and open the readable copy.

The deploy notes below cover AI tags, full copies of pages, updates and backups.

## Questions

### Is Karakeep free?

Yes. The self-hosted version is open source under the AGPL-3.0 license, with no limit on bookmarks. On Fly.io you pay for the server and its disk.

### How much does it cost to self-host Karakeep?

One Machine with room for a browser, which stays on, and a Volume. It costs more than a plain bookmark list, because it does more. This page shows the monthly cost before you deploy.

### What are the alternatives to Karakeep?

Raindrop.io, if you want a hosted service. linkding, if you want only links. Linkwarden, if you want another open source tool that keeps copies of pages.

### Can I import from Pocket, Omnivore or Chrome?

Yes. Karakeep imports Pocket, Omnivore and Linkwarden exports, and the bookmarks file from Chrome or Firefox.

### Does it keep a full copy of every page?

It keeps the readable text and a screenshot of each one. Choose Save a copy on a bookmark for the full page, or change one setting to do that for every new link.

### Can I use AI to tag my bookmarks?

Yes, with your own key from OpenAI, and OpenAI bills you for what you use. The deploy notes show where the key goes.

### Can my family use it too?

Yes. Each person gets an account with their own bookmarks, and you can share lists. Give accounts to people you trust, because your server opens every page they save.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set the new address in the settings file, as the deploy notes show, so shared lists use it.

## Deploy Karakeep on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine with both containers, the Volume and the HTTPS address. A few minutes later the next good article you find is yours to keep.

## Links

- [Karakeep website](https://karakeep.com)
- [Karakeep source on GitHub](https://github.com/karakeep-app/karakeep)
- [Karakeep docs](https://docs.karakeep.com)
- [Reset a lost password](https://docs.karakeep.com/administration/FAQ)
- [Karakeep settings](https://docs.karakeep.com/configuration/environment-variables)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
