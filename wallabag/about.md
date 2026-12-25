You open an article at breakfast, the train arrives, and by evening the tab is gone. [Wallabag](https://wallabag.org) is a free, open source read-it-later app that you host yourself. Save a page with one click, and Wallabag keeps the text and drops the menus, pop-ups and ads around it. Read it later on your phone, your computer or your e-reader. It's a self-hosted alternative to Instapaper and Pocket, which closed in 2025, and this time the reading list is in your hands.

This template puts Wallabag on Fly.io with a disk for your articles and an HTTPS address that your phone can reach from anywhere. Deploy it, set your password, and save the first page a few minutes from now.

## What you can do with Wallabag

- **Empty the forty open tabs.** The extension for Firefox and Chrome saves the page you're on, and you can close it with a clear conscience.
- **Read without a connection.** The Android and iPhone apps keep your articles on the phone, for the plane or the metro.
- **Send a week of reading to an e-reader.** Export articles as an ePub or a PDF, or use one of the apps for Kobo and PocketBook.
- **Mark the good parts.** Highlight a sentence, write a note next to it, and find both again a year later.
- **Let the tags sort themselves.** Write a rule once, such as "reading time under five minutes", and every new article that fits gets its tag.
- **Share one article, not the whole list.** Make a public link for a friend who doesn't have an account.

## Wallabag compared with other tools

### Wallabag vs Pocket

Pocket was where many people kept their reading until Mozilla closed it in 2025. Wallabag does the part they miss: one click to save, a clean page to read, and apps on the phone. If you still have your Pocket export file, Wallabag imports it. There are no recommended stories and no sponsored ones. And because the server is yours, nobody can send you an email that says it's closing.

### Wallabag vs Instapaper

Instapaper is a lovely hosted reader with very good phone apps, and its free plan saves as many articles as you like. Searching the full text and keeping a permanent copy are part of Premium. Wallabag stores the text of each article and searches it from the first day. Its apps are plainer. Pick Instapaper if the reading experience on the phone comes first. Pick Wallabag if the archive does.

### Wallabag vs Karakeep

Karakeep keeps everything: links, notes, images and PDFs, with a screenshot of each page, and it runs a browser on the server to do so. Wallabag does one thing, articles, and needs a much smaller server. Pick Karakeep if you want one drawer for all you find online. Pick Wallabag if you want to read. Fly.io has a template for both.

## wallabag.it or self-hosting

The people behind Wallabag run a hosted version, wallabag.it, on servers in Europe. It has a free trial, a low yearly price and nothing for you to update ([pricing](https://wallabag.it/en/pricing/)). If you want one account and no server, it's a good deal, and it pays for the work on the app.

Host it yourself if you want the archive on your own disk, accounts for the whole family on one server, or the settings that only an admin can change. You also choose the region, so your articles are stored close to you. The app is the same open source one.

## Hosting Wallabag on Fly.io

Wallabag is light. The template runs its official Docker image on one small VM, which Fly.io calls a Machine, and keeps the database on a disk of its own, called a Volume. There is no separate database to run or pay for.

The Machine stays on, so a page you save from your phone at midnight is fetched right then. Sign-up is closed from the start. You add the people you want, and nobody else can make an account.

## Why run Wallabag on Fly.io

- **Your phone can always reach it.** A read-it-later app at home stops working when you leave the house. This one has a public HTTPS address from the first minute.
- **Small app, small price.** One of the smallest Machines is enough, with no database server beside it.
- **The archive is a file you can copy.** Everything you save is in one SQLite database on your Volume. It's encrypted at rest, and Fly.io takes a snapshot every day.
- **Close to where you read.** Pick a region near you, and the list opens fast on the phone too.
- **Your own name on it.** Point a domain such as read.example.com at the app, and Fly.io handles the certificate.

## After you deploy

1. Sign in with the default login that the first step shows, and change the password right away. Until you do, anyone who finds the address can use it.
2. Install the browser extension or the phone app. Under API clients management, make a key for it, then type your app's address.
3. Save a long article and open it. That's the page you'll read on the train.
4. Import your old list from Pocket, Instapaper, Pinboard, Omnivore or your browser's bookmarks.

The deploy notes below cover paywalled sites, email, updates and backups.

## Questions

### Is Wallabag free?

Yes. Wallabag is open source under the MIT license, with every feature included and no limit on articles. On Fly.io you pay for the server and its disk.

### How much does it cost to self-host Wallabag?

{cost} The price covers one small Machine and a Volume. It stays the same if your family joins.

### What are the alternatives to Wallabag?

Instapaper, for a polished hosted reader. Readwise Reader, a paid service for people who live in their highlights. Karakeep, if you want to keep links, images and notes in the same place. linkding, if a list of bookmarks is enough.

### Can I import my Pocket list?

Yes, from the export file that Pocket gave you before it closed. Wallabag also reads exports from Instapaper, Pinboard, Omnivore, Shaarli, Firefox and Chrome. It fetches each article again, so pages that have gone from the web come in as links only.

### Does Wallabag work with paywalled articles?

If you pay for the site, often yes. Wallabag can sign in with your own account and save the full text for you, on the sites it knows. The browser extension can also send the page as you see it, which helps with sites that turn servers away.

### Can more than one person use it?

Yes. As the admin, you create an account for each person, and each one has their own list, tags and apps.

### Can I use my own domain?

Yes. Add it with one `fly certs` command, change one setting to the new address, and use it in the extension and the apps. The deploy notes have the steps.

## Deploy Wallabag on Fly.io

Choose Deploy, pick a region near you, and Fly.io creates the Machine, the Volume and the HTTPS address. Change the password, save the article you've been meaning to finish, and close the tab.

## Links

- [Wallabag website](https://wallabag.org)
- [Wallabag source on GitHub](https://github.com/wallabag/wallabag)
- [Wallabag documentation](https://doc.wallabag.org/)
- [Apps, extensions and e-readers](https://wallabag.org/apps-and-readers/)
- [Move from Pocket to Wallabag](https://wallabag.org/migrate-from-pocket/)
- [wallabag.it pricing](https://wallabag.it/en/pricing/)
- [Volumes on Fly.io](https://docs.fly.io/volumes)
