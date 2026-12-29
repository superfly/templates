Drop a book in, and find it on your shelf, tagged, with a cover, and ready for your e-reader. [Calibre-Web Automated](https://calibre-web-automated.org), often called CWA, is a free, open source ebook server that you host yourself, and a self-hosted alternative to the libraries that come with a Kindle or a Kobo. It started from Calibre-Web and does the chores that Calibre leaves to you: importing, converting, repairing and tagging each new book, then getting it onto the device you read on. People pick it because it keeps an ordinary Calibre library underneath, so nothing locks you in.

This template runs CWA on Fly.io with a disk for your books and an HTTPS address, so your library is there on the train, at a friend's house and on your e-reader.

## What you can do with Calibre-Web Automated

- **Stop sorting books by hand.** Drag in your downloads. CWA reads 45 formats and converts what needs converting. Turn on one switch, and it also looks up a missing author, series or cover online and writes it into the file.
- **Send a new novel to your Kindle.** CWA can email a book to your e-reader from its page, or send each new one by itself. Before it does, it repairs the faults that make Amazon turn a file away.
- **Give your Kobo a library of its own.** Point the Kobo at your address once. It then downloads your books, shows your shelves as collections and sends your page and highlights back, with no change to its software.
- **Pick up on another screen.** Read a chapter in the browser and carry on in KOReader or on the Kobo, at the same place.
- **Share with the whole house.** Each adult gets a library of their own from the same books. Children get real accounts, and what they upload waits for a parent's yes.
- **Clean up years of messy tags.** Merge "Sci-Fi", "SciFi" and "Science Fiction" once, for every book that has them.

## Calibre-Web Automated compared with other tools

### Calibre-Web Automated vs Calibre-Web

Calibre-Web puts an existing Calibre library on the web, where you can browse, read, edit and send books. CWA grew out of it, keeps those features and adds the automation: a folder that imports and converts whatever lands in it, Kindle repairs, and sync with KOReader. Pick Calibre-Web if you do the sorting in desktop Calibre and want a light window onto it. Pick Calibre-Web Automated if you want the server to do the sorting.

### Calibre-Web Automated vs Calibre

Calibre is the desktop program that most ebook collections start in. It has deeper tools for editing a single book, but it lives on one computer. CWA uses Calibre's own tools and the same library format, and it is open to every device you own. Pick Calibre for one person at one desk. Pick Calibre-Web Automated when the books should reach phones, e-readers and other people.

### Calibre-Web Automated vs Kavita

Kavita is a reading server for comics, manga and books. It reads plain folders and its reader is made for comics as much as for novels. CWA is built around ebooks: conversion, metadata, Kindle and Kobo. Pick Kavita if comics fill most of your shelf. Pick Calibre-Web Automated if novels do, and you read them on an e-reader. Fly.io has a template for each.

## Hosting Calibre-Web Automated on Fly.io

This template runs Calibre-Web Automated on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your books, accounts and settings. A new Calibre library is made on that disk at the first start, next to the folder that takes in new books. The image brings Calibre's converters with it, so there is nothing to install. The app gets an HTTPS address, which Android asks for before it puts the app on your home screen. You choose the region, and there is nothing else to configure.

## Why run Calibre-Web Automated on Fly.io

- **Your e-reader can sync anywhere.** A Kobo on hotel Wi-Fi reaches the same address as the one on your sofa, with your home router closed.
- **New books don't wait for you.** The Machine stays on, so imports and nightly metadata backups run while your laptop is shut.
- **Conversions have their own computer.** Turning a long novel into another format is heavy work. The Machine does it, so an old laptop or a small home server doesn't have to.
- **What you read stays with you.** Your books, highlights and reading history are on a Volume that is encrypted at rest, and Fly.io takes a snapshot of it every day.
- **The shelf can grow.** Start with the disk in this template and make it larger when the collection needs it, without moving a file.

## After you deploy

1. Open the app, sign in with the default login that the deploy's steps show, and set your own password right away.
2. Turn on **Fetch metadata for new books** under Settings > Metadata, so CWA fills in what a file doesn't say.
3. Drag in a few books on the Upload page and watch them land on the shelf.
4. Turn on Kobo or KOReader sync in the settings, or add your Kindle's email address to your profile.
5. Add an account for each person who reads with you.

The deploy notes below cover copying in a folder of books, updates, backups and more room.

## Questions

### Is Calibre-Web Automated free?

Yes. It is open source under the GPL-3.0 license, with no paid tier and no limit on books or people. Fly.io bills the server it runs on.

### How much does it cost to self-host Calibre-Web Automated?

{cost} The software costs nothing. The price covers one Machine and a Volume for a starter collection, and a bigger Volume adds to it.

### What are the alternatives to Calibre-Web Automated?

Calibre-Web, if you want the web library without the automation. Kavita or Komga, for comics and manga. Audiobookshelf, for audiobooks and podcasts. Grimmory and BookOrbit are two other self-hosted book servers, and CWA can bring over your books, accounts and shelves from both.

### Does it work with a Kindle?

Yes, by email. Add your Kindle's address to your profile, connect a mail account in the settings, and approve the sender in your Amazon account. CWA repairs the common faults that Amazon rejects before it sends a book. Amazon's own store and its sync stay as they are.

### Does it work with a Kobo?

Yes, with the software the Kobo came with. An admin turns on Kobo sync, and you change one line in a settings file on the Kobo over USB. Books, shelves, your place and your highlights then sync over Wi-Fi. If you still buy from the Kobo store, the admin also turns on the setting that keeps the store working.

### Can I use the Calibre library I already have?

Yes. CWA works on the same library that desktop Calibre does, so you can also take the folder back to Calibre at any time. You can copy the whole folder in and keep your tags and series, or start empty and drop your books in.

### Is my library private?

Nobody sees a cover or a page without an account, and only an admin can add people unless you turn on registration. Change the default password as your first step, because that login is the same on every new install. Once a day the app asks its makers' server for the newest version, and one switch in the settings stops that. If you turn on the search for book details, CWA asks services such as Google Books and Amazon about each new title.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point the domain's DNS at the app. Do it before you connect a Kobo, because the Kobo keeps the address it was set up with.

## Deploy Calibre-Web Automated on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you change the password, drag in a book and start reading.

## Links

- [Calibre-Web Automated website](https://calibre-web-automated.org)
- [Calibre-Web Automated source on GitHub](https://github.com/crocodilestick/Calibre-Web-Automated)
- [Calibre-Web Automated docs](https://calibre-web-automated.org/docs/)
- [Kobo sync](https://calibre-web-automated.org/docs/devices/kobo/)
- [Send to Kindle and other e-readers](https://calibre-web-automated.org/docs/devices/send-to-ereader/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
