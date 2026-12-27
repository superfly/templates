Get your files on every device without giving them to Google or Dropbox. [Nextcloud](https://nextcloud.com) is free, open source cloud storage that you host yourself: a self-hosted alternative to Google Drive, Dropbox and OneDrive. Folders sync between your computers, photos upload from your phone, and a link shares a file with anyone. Then it goes further than a file drive, with apps for calendars, contacts, notes and more. There is no charge per person and no storage plan to outgrow, so a whole family or team can use one Nextcloud.

This template runs Nextcloud on Fly.io with its own Postgres database, an encrypted disk that grows with your files, and an HTTPS address that your phone and laptop can sync with from anywhere.

## What you can do with Nextcloud

- **Keep the same files everywhere.** Save a contract on your laptop and open it on your phone on the train. The desktop apps for Windows, macOS and Linux sync the folders you choose.
- **Stop losing phone photos.** The iPhone and Android apps can upload each new photo by themselves, so a lost phone doesn't take your pictures with it.
- **Send a link, not an attachment.** Share a folder of wedding photos with a password and an expiry date, or let a client upload files into a folder that you made for them.
- **Undo a bad day.** Deleted files wait in a trash folder, and earlier versions of a file stay available, so an overwritten report can come back.
- **Take your calendar and contacts with you.** Add the Calendar and Contacts apps, and your phone syncs with them over the open CalDAV and CardDAV standards.
- **Give each person their own space.** Make accounts for your family or team, set how much storage each one gets, and share folders between them.

## Nextcloud compared with other tools

Most people come to Nextcloud from Google Drive or Dropbox. Others already host their own files and want to know if a smaller tool is enough.

### Nextcloud vs Google Drive

Google Drive comes with every Google account, and its free storage is shared with Gmail and Google Photos. Editing documents together in Google Docs is its real strength. Nextcloud keeps the files on a server that you control, with as much space as you give it. Pick Google Drive if you live in Google Docs and want nothing to run. Pick Nextcloud if you want your files on a server of your own.

### Nextcloud vs Dropbox

Dropbox does one thing well: it syncs files fast and stays out of the way. Its free plan is small, and its team plans charge for each user. Nextcloud syncs the same way, adds calendars, contacts and other apps, and costs the same with two users or twenty. Pick Dropbox if you only want sync, with somebody else on call. Pick Nextcloud if several people need space, or if where the files live matters to you.

### Nextcloud vs Syncthing

Syncthing copies folders straight between your own devices, with no central server and no accounts. It has no web page for your files and no share links. Pick Syncthing if you only need the same folder on two machines. Pick Nextcloud if you want to open files in a browser, share them with other people, and keep one full copy that is always online. Fly.io has a template for each.

### Nextcloud vs ownCloud

Nextcloud began in 2016 as a fork of ownCloud, started by ownCloud's founder. ownCloud has since been rebuilt as Infinite Scale, a leaner server that concentrates on files. Pick ownCloud if storage is all you need. Pick Nextcloud for its app store and the calendar, contacts and photo apps around the files.

## Nextcloud Enterprise or self-hosting

Nextcloud gives its server away and sells support. Its Enterprise subscription is for organizations with 100 users or more, and adds help from its engineers and longer maintenance. See the [pricing page](https://nextcloud.com/pricing/) for what each tier includes.

A family, a club or a small company is fine with the free server. What you take on is running it: a web server, a database, HTTPS, scheduled jobs and backups. This template sets up all of that on Fly.io.

## Hosting Nextcloud on Fly.io

The template runs Nextcloud from the Docker official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your files. Accounts, shares and the file index go to a Postgres database on Fly.io's Managed Postgres, reached over a private network. A second container beside Nextcloud runs its background jobs every few minutes, the setup that Nextcloud recommends. The launch makes the admin account with a generated password, and sets the HTTPS address that the phone and desktop apps connect to.

## Why run Nextcloud on Fly.io

- **Space that grows by itself.** When the Volume gets close to full, Fly.io extends it, so a big photo upload doesn't stop halfway because the disk ran out.
- **In sync at any hour.** The Machine stays on, so a phone can upload at midnight and a laptop can catch up at breakfast.
- **Close to you.** Pick a region near home or near your team, and the server, its disk and its database all run there.
- **Private files, encrypted disk.** The Volume with your files is encrypted at rest, and Fly.io keeps the admin and database passwords encrypted in a vault.
- **Copies every day.** Fly.io takes a snapshot of your files every day, and Managed Postgres backs up the database every day.

## After you deploy

1. Save the admin password from the deploy's first step, then sign in as `admin`.
2. Install the desktop app and the phone app, and give each one your Nextcloud's address.
3. Turn on automatic photo upload on your phone.
4. Make an account for each person who will use it.

The deploy notes below cover updates, backups, more storage and your own domain.

## Questions

### Is Nextcloud free?

Yes. Nextcloud's server is open source under the AGPL-3.0, and its desktop and phone apps are free too. Nextcloud sells support subscriptions to large organizations. On Fly.io you pay only for the server, the disk and the database.

### How much does it cost to self-host Nextcloud?

{cost} That covers the Machine, the disk your files are on and the Managed Postgres database. Nextcloud charges nothing for each user, so the bill follows how much you store, not how many people you invite.

### What are the best alternatives to Google Drive that I can host myself?

Nextcloud, if you want files, calendars and contacts in one place. Syncthing, if you only want to copy folders between your devices. ownCloud, if you want file storage and little else.

### Can I move from Google Drive or Dropbox to Nextcloud?

Yes. Download your files, with Google Takeout or the Dropbox desktop app, then copy them into the folder that Nextcloud's desktop app syncs. Google's own document formats come out as Word, Excel or PDF files.

### Does Nextcloud work on iPhone and Android?

Yes. Nextcloud has free apps for both that browse, share and upload files, with automatic photo upload. Give the app your server's address and sign in.

### Can I edit Word and Excel files in Nextcloud?

Not with this template alone. Text and Markdown files open in the browser right away. Office documents need Nextcloud Office with a document server of its own. Without one, open the file from the synced folder in the office program on your computer.

### Is my data safe on my own Nextcloud?

Your files are on an encrypted disk that only your app uses, every connection uses HTTPS, and nobody can sign up without an account from you. Nextcloud slows down anyone who guesses passwords. Turn on two-factor sign-in for more, and keep a copy of your most important files somewhere else too.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, then tell Nextcloud to trust the new address. The deploy notes show how.

## Deploy Nextcloud on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the server, the disk, the database and the HTTPS address. After a few minutes you sign in, connect your phone and laptop, and have a cloud drive that belongs to you.

## Links

- [Nextcloud website](https://nextcloud.com)
- [Nextcloud server on GitHub](https://github.com/nextcloud/server)
- [Nextcloud user manual](https://docs.nextcloud.com/server/latest/user_manual/en/)
- [Desktop and phone apps](https://nextcloud.com/install/)
- [Nextcloud Enterprise plans](https://nextcloud.com/pricing/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
