Keep your family's photos in a library that belongs to you, not in somebody else's cloud account. [Immich](https://immich.app) is a free, open source photo library that you host yourself: a self-hosted alternative to Google Photos and iCloud Photos. Its phone app backs up new pictures by itself, the timeline scrolls back through the years, and you can search for a face, a place or "dog on the beach". People choose it because it feels like the app they already know, and the photos stay on a server of their own.

This template runs all of Immich on Fly.io, with its database, its search and an encrypted disk that grows with your library. You get an HTTPS address that your phone can back up to from anywhere.

## What you can do with Immich

- **Back up your phone without thinking about it.** Install the app for iPhone or Android, pick the albums, and new photos and videos upload in the background.
- **Find a photo by what is in it.** Search for "birthday cake" or "red car", and Immich looks at the pictures, not at file names. It can find text in a photo too, such as a street sign or a receipt.
- **See everyone you know in one place.** Immich groups faces, so you can name a person once and get every picture of them.
- **Share an album with the family.** Invite people who have an account, or send a link with a password to grandparents who don't.
- **Give each person their own library.** Partners can share their timelines, and children's photos can go in an album that both parents add to.
- **Travel back on a map.** Photos with a location show up on a world map, and memories bring back this day in earlier years.

## Immich compared with other tools

The first question is how much you want to run yourself. The second is how much space your photos need.

### Immich vs Google Photos

Google Photos is easy, and its search and editing tools are excellent. Its free space is shared with Gmail and Google Drive, and after that you pay for a storage plan. Immich has the timeline, phone backup, face groups and search that people like about it, in full quality, on your own server. Pick Google Photos if you want editing tools and nothing to look after. Pick Immich if you want the originals on a server that you control.

### Immich vs iCloud Photos

iCloud Photos is part of every iPhone and Mac and needs no setup. It is much less useful once someone in the family has an Android phone. Immich has apps for both, and one shared album works for everyone. Pick iCloud Photos if everybody around you uses Apple devices. Pick Immich if your family has a mix of phones.

### Immich vs PhotoPrism

PhotoPrism is a tidy browser for a photo collection that you already have in folders. It needs a smaller server, and has no backup app of its own. Pick PhotoPrism for an archive that you look through on a computer. Pick Immich if the phone is where your photos start. Fly.io has a template for each.

### Immich vs Ente

Ente encrypts photos on your device, so not even the server can see them, and it offers a hosted plan. Immich's server can read your photos, and it does the work of recognizing faces and objects, so your phone doesn't have to. Pick Ente if end-to-end encryption comes first. Pick Immich if you trust your own server and want its search, sharing and albums.

## Hosting Immich on Fly.io

Immich is four programs that work together: the app, a database, a queue, and the part that recognizes faces and objects. This template runs all four on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your photos and the database. They use Immich's own images, in the versions that belong together. Only the app is open to the internet, and the database password is generated for you. The first visitor creates the admin account, so do that as soon as the deploy ends.

## Why run Immich on Fly.io

- **Backups that work away from home.** Your phone reaches the server over HTTPS on hotel Wi-Fi or mobile data, with no VPN and no open port at home.
- **The disk grows before it is full.** Fly.io extends the Volume in steps while you upload, up to a limit that you can raise.
- **Family photos on an encrypted disk.** The Volume is encrypted at rest, and faces and objects are recognized on your own Machine, not by an outside service.
- **A copy every day.** Fly.io takes a daily snapshot of the disk, with the photos and the database together.
- **Power when you import, less when you don't.** Moving in twenty years of photos is heavy work. Give the Machine more CPUs and memory for that week, then go back.

## After you deploy

1. Open the app and create the admin account at once, because the first visitor gets it.
2. Install the Immich app on your phone, type your app's address as the server, and sign in.
3. Choose the albums to back up, and keep the phone on Wi-Fi and power for the first night.
4. Make an account for each person in the family.

The deploy notes below cover storage limits, moving from Google Photos, updates, backups and your own domain.

## Questions

### Is Immich free?

Yes. Immich is open source under the AGPL-3.0, with every feature included. You can buy a product key to support the developers, and nothing is locked without one. On Fly.io you pay for the Machine and the disk.

### How much does it cost to self-host Immich?

{cost} Most of the price is the Machine, because recognizing faces and objects needs memory. The disk is charged by size, so its price grows as your library grows. There is no charge for each person.

### Is Immich a good replacement for Google Photos?

For backup, browsing, search and shared albums, yes. You give up Google's editing tools and take on a server. Many people run both for a few months before they switch.

### How do I move my photos from Google Photos to Immich?

Order your library from Google Takeout, then upload it with [immich-go](https://github.com/simulot/immich-go), a free community tool that keeps the dates and albums that a plain upload can lose. Check the size of your library first, and make sure the disk may grow that far.

### Does Immich work on iPhone and Android?

Yes. The free apps are in the App Store and Google Play, and the Android app is on F-Droid too. Both back up in the background and let you browse the whole library.

### How much storage do I need?

Add up what your phones and old folders hold, then add about a fifth for the previews and videos that Immich makes. The disk starts small and grows by itself up to the template's limit.

### Are my photos safe on Immich?

They are on an encrypted disk that only your app uses, behind accounts that only the admin can create. Don't let it be your only copy, though: Immich's makers say the same. Keep a second copy at home or with another provider.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and type the new address in the phone app.

## Deploy Immich on Fly.io

Choose Deploy, pick a name and a region close to home, and Fly.io starts the app, the database and the search on one server with its own disk. A few minutes later you create your account, sign in on your phone, and watch the first photos arrive.

## Links

- [Immich website](https://immich.app)
- [Immich documentation](https://docs.immich.app)
- [Immich on GitHub](https://github.com/immich-app/immich)
- [Phone apps](https://docs.immich.app/features/mobile-app)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
