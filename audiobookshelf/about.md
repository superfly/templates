Listen to the audiobooks you own like a streaming service, and never lose your place. Audiobookshelf is a self-hosted audiobook and podcast server, and a home for the books that Audible doesn't cover. Stop a chapter in the car, and pick it up at the same minute on your laptop. Covers, authors and series are filled in for you, podcasts download on a schedule, and everyone in the house has their own progress.

This template runs Audiobookshelf on Fly.io, always on, with a disk for your library and an HTTPS address that your phone can reach from anywhere.

## What you can do with Audiobookshelf

- **Pick up where you stopped.** Your place follows you between the phone app, the tablet and the browser.
- **Turn a messy folder into a library.** Match a badly named book to an online source and get its cover, author, narrator and series.
- **Subscribe to podcasts without an ad-filled app.** Search for a show, and new episodes download on the schedule you set.
- **Share with the family.** Give each person an account, and show the children only their own library.
- **Listen offline.** Download a book to the Android or iPhone app before a flight.
- **Read as well as listen.** Open EPUB, PDF and comic files in the browser.

## Audiobookshelf compared with other tools

### Audiobookshelf vs Audible

Audible is a store with a huge catalog, studio productions and a monthly credit. Audiobookshelf has no store. It plays the files you already have, such as books bought without copy protection, public domain recordings or your own CDs. Many people use both. Pick Audible to find new books. Pick Audiobookshelf for a collection that no company can take off the shelf.

### Audiobookshelf vs Plex

Plex is made for films and series, and it treats an audiobook as a long music album. You can make it work with an extra app, but chapters, series and narrators are not what it was built for. Audiobookshelf knows what a book is. Pick Plex for a video library. Pick Audiobookshelf for books and podcasts.

### Audiobookshelf vs Jellyfin

Jellyfin is a free media server that also has a books section. It suits a home that wants one server for everything. Audiobookshelf does fewer things, and does more for listening, with sleep timers, playback speed, chapter editing and progress for each person.

### Audiobookshelf vs Navidrome

Navidrome is for music, and plays through Subsonic apps. If your collection is albums, start there. If it is books and shows, start here. Fly.io has a template for each.

## Hosting Audiobookshelf on Fly.io

A home server works until you leave the house. Then you need an open router port or a VPN on every phone. This template puts Audiobookshelf on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the books, the covers and the database. It gives the app an HTTPS address, and you choose a region near you. There is no database to install and no setting to fill in.

## Why run Audiobookshelf on Fly.io

- **Your phone finds it on any network.** The address works on mobile data, at work and on holiday, with your router closed.
- **New episodes are waiting for you.** The Machine stays on, so podcasts download at night on their schedule.
- **The shelf can grow.** Start with a small disk and make it larger when the collection needs it, without moving a file.
- **Daily copies of your progress and your books.** The Volume is encrypted at rest, and Fly.io takes a snapshot every day and keeps each one for 5 days.

## After you deploy

1. Open the app right away and create the root account. Until you do, anyone who opens the URL can.
2. Add a library in the settings, with a folder under `/data`.
3. Upload a book, and check its cover and chapters.
4. Install the phone app and give it your server's address.

The deploy notes below cover copying a large collection, updates and backups.

## Questions

### Is Audiobookshelf free?

Yes. The server and its apps are free and open source under the GPL-3.0 license, with no paid tier. Fly.io bills for the server and for the data that streaming sends out.

### How much does it cost to self-host Audiobookshelf?

The software costs nothing, so the cost is one small Machine and a Volume the size of your library. This page shows that monthly cost before you deploy. Each time you stream or download a book, the data that leaves the server is billed too.

### What are the alternatives to Audiobookshelf?

Audible, for a store with a catalog. Plex or Jellyfin, for one server with films, music and books. Navidrome, for a music collection.

### Are there Audiobookshelf apps for Android and iPhone?

Yes, and the project still calls both beta versions. The Android app is on Google Play. The iPhone app comes through Apple's TestFlight, which can be full. The web app works on both.

### Can I play my Audible books in it?

Not directly. Audible files are copy protected, and Audiobookshelf plays ordinary audio files such as M4B and MP3. Shops such as Libro.fm sell books without that protection.

### Who can sign in?

Only people you give an account to, because there is no sign-up page. You choose which libraries each person sees and whether they can download or upload.

### Can I move an existing library here?

Yes. Copy the folders as they are, ideally one folder for each author with the books inside, and scan the library. Audiobookshelf reads the names and tags, then you match the few books it didn't recognize.

### Is Audiobookshelf hard to set up?

Not with this template. You create an account, add a library and upload a book. For a large collection there is a quicker way than the browser, in the deploy notes.

## Deploy Audiobookshelf on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account and press play on your first book.

## Links

- [Audiobookshelf website](https://www.audiobookshelf.org)
- [Audiobookshelf source on GitHub](https://github.com/advplyr/audiobookshelf)
- [Audiobookshelf docs](https://audiobookshelf.org/docs/)
- [The phone app betas](https://audiobookshelf.org/docs/faq/app-beta)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
