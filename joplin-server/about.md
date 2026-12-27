Keep the same notes on your phone, laptop and work computer, on a server that belongs to you. Joplin is a free, open source note-taking app with Markdown, notebooks and a web clipper, and a popular alternative to Evernote and Notion. [Joplin Server](https://joplinapp.org) is the piece that ties your devices together: it syncs your notes, lets you share a notebook with your family or friends, and publishes a note as a web page. You keep the Joplin apps you know and swap somebody else's cloud for your own.

This template runs Joplin Server on Fly.io with its own Postgres database, private storage for attachments and an HTTPS address, so your first sync is a few minutes away. Its license covers personal, non-commercial use.

## What you can do with Joplin Server

- **Pick up a note where you left it.** Write a packing list on the laptop, and it is on your phone at the shop.
- **Share a notebook, not a copy.** Plan a trip or a kitchen with your partner, and both of you edit the same notes from your own accounts.
- **Publish a note as a page.** Turn a recipe or a guide into a link that anyone can open, and it follows your later changes.
- **Save the web for later.** Clip an article in the browser with Joplin's Web Clipper, and read it on any device after the next sync.
- **Give everyone their own account.** One server holds separate notes for each person in the house.
- **Keep even your own server out.** Turn on end-to-end encryption in the apps, and the server only ever holds scrambled notes.

## Joplin Server compared with other tools

Joplin already syncs in several ways, and there are other note apps with a sync of their own. These are the ones people weigh.

### Joplin Server vs Dropbox or OneDrive

Joplin can sync through a Dropbox or OneDrive account you already have, with nothing to run. That works well for one person. Joplin Server is made for Joplin: it adds shared notebooks and published notes, which file storage can't do, and your notes don't pass through a large company's account. Pick Dropbox or OneDrive if you only need your own notes on two devices. Pick Joplin Server to share notes, or to keep them on your own server.

### Joplin Server vs Evernote

Evernote is a hosted service with a polished app, strong search in scanned documents and AI features. Its free plan limits you to a small number of notes and one device. Joplin's apps are free, keep notes as Markdown, and set no limit on notes or devices when you run the server. Pick Evernote if you live in scans and want everything done for you. Pick Joplin if you want to leave a subscription and own your notes. It imports Evernote's export files.

### Joplin Server vs Obsidian Sync

Obsidian keeps notes as plain files on your disk and is loved for its links, graph and plugins. Obsidian Sync is its paid, hosted sync, encrypted end to end. Joplin feels more like a classic notebook app, its apps are open source, and the sync server can be yours. Pick Obsidian if you build a web of linked thoughts. Pick Joplin with Joplin Server for everyday notes that you share and host yourself.

## Joplin Cloud or self-hosting

The makers of Joplin sell a hosted sync service, Joplin Cloud. There is no server to run, and the subscription pays for work on the apps. It also has AI features and an address that turns email into notes. Self-hosting gives you sync, shared notebooks and published notes with no monthly plan, and with as much storage as you want to pay for.

Businesses have a separate product, Joplin Server Business, because the free server is for personal use only. See the [plans page](https://joplinapp.org/plans/) for both. If you host it yourself, you normally need a server, a database, HTTPS and a safe admin password. This template takes care of all four.

## Hosting Joplin Server on Fly.io

This template runs Joplin Server on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. Accounts and the list of notes are in a Postgres database on Fly.io's Managed Postgres, and the notes and their attachments are in a private storage bucket from Tigris, so a pile of photos and PDFs doesn't fill the database. A fresh Joplin Server normally starts with a password that is printed in its manual. Here the launch generates one just for you, keeps it as a Fly.io secret, and shows it once at the end.

## Why run Joplin Server on Fly.io

- **Your phone syncs from anywhere.** The app has a public HTTPS address from the first minute, with no router to open and no computer at home to leave on.
- **It is there when you are.** The Machine stays on, so each device syncs when you open it, and published notes always load.
- **No known password, ever.** The admin password is generated before the server first starts, so there is no moment when a stranger could sign in with the usual one.
- **Private notes stay private.** The database is encrypted at rest and reached over your organization's private network, the bucket has no public access, and Fly.io keeps the passwords encrypted in a vault.
- **Room for attachments.** The bucket grows with your scans and photos, and there is no disk to resize.

## After you deploy

1. Copy the admin password from the first step, and sign in as `admin@localhost`.
2. Under Admin, open Users and add an account for yourself, with a password. Add one for each person who will sync.
3. In the Joplin app, open Synchronisation in the settings, choose Joplin Server, and enter your app's address and that account.
4. Do the same on your phone. Your notes appear after the first sync.

The deploy notes below cover updates, backups, email and your own domain.

## Questions

### Is Joplin Server free?

Yes, for personal use. Its license covers non-commercial use, with no limit on notes, devices or accounts, and the Joplin apps are free too. A company needs Joplin Server Business. On Fly.io you pay only for the server, the database and storage.

### How much does it cost to self-host Joplin Server?

{cost} The software costs nothing for personal use. You pay for one small Machine and a Managed Postgres database, plus storage if you keep many large attachments, and never for each device or person.

### What are the alternatives to Joplin Server?

Joplin Cloud, if you want the same features with nothing to run. Dropbox, OneDrive, Nextcloud or WebDAV, if you only need to sync your own notes. Obsidian with Obsidian Sync, if you want a different app.

### Can I move from Evernote to Joplin?

Yes. Export your notebooks from Evernote as ENEX files and import them in Joplin's desktop app. Notes, tags and attachments come along, and the next sync sends them to your server and your other devices.

### Does it work with the Joplin phone app?

Yes. The apps for Android, iPhone, iPad, Windows, macOS and Linux all have Joplin Server as a sync choice. You enter the server's address, your email and your password once on each device.

### Can I share notes with my family?

Yes. Give each person an account on your server, then share a notebook from the desktop app. Everyone with access can read it or edit it from their own Joplin app.

### Can the server read my notes?

It can, unless you turn on end-to-end encryption in the Joplin apps. With encryption on, your devices lock each note before it leaves, and the server stores only the locked version. Keep your encryption password safe, because nobody can recover it.

## Deploy Joplin Server on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the storage and the HTTPS address. A few minutes later you sign in with your own admin password, add your account and watch your notes appear on the second device.

## Links

- [Joplin website](https://joplinapp.org)
- [Joplin source on GitHub](https://github.com/laurent22/joplin)
- [Joplin help](https://joplinapp.org/help/)
- [Joplin Cloud and Joplin Server Business plans](https://joplinapp.org/plans/)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage on Fly.io](https://docs.fly.io/tigris)
