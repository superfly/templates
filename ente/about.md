Get every photo off your phone and into a library that only you can open. [Ente](https://ente.com) is an open source photo app and a private alternative to Google Photos and iCloud Photos. It backs up your camera roll by itself, on iPhone, Android and the desktop, and encrypts each photo on your device before it goes anywhere. The server stores files that it can't read. Neither can the company that hosts them.

This template runs the whole Ente server on Fly.io: the server the apps talk to, the web apps, a Postgres database, and a private storage bucket that grows with your library.

## What you can do with Ente

- **Back up phones without a thought.** The app uploads new photos in the background, in full quality.
- **Free up a full phone.** Delete the copies that are safely backed up, and keep looking at them in the app.
- **Find a photo by what is in it.** Search for "red bicycle" or for a person's name. The AI that does this runs on your own device, so nothing leaves it to be searched.
- **Share an album with the family.** Everyone with an account adds photos to the same album, still encrypted.
- **Send a link to everyone else.** People without an account open the album in a browser. Add a password or an end date if you like.
- **Collect the photos of a wedding.** Guests add their pictures through the link, with no app and no account.
- **Show the holiday on the TV.** Open the TV page on any screen, type its code on your phone, and the album plays.

## Ente compared with other tools

### Ente vs Google Photos

Google Photos has excellent search and editing, and most people have it already. Google holds the keys, though, so its systems can read your pictures, and the free space is shared with Gmail and Drive. Ente gives you the same daily routine, with automatic backup, faces, search and shared albums, and only your devices hold the keys. Pick Google Photos for its editing tools. Pick Ente if your photos are nobody else's business.

### Ente vs Immich

Immich is the best-known self-hosted photo app, and very close to Google Photos. It keeps your originals as normal files on the server and does its AI work there, which takes a bigger server and means that whoever runs the server can see every picture. Ente does the heavy work on phones and laptops, so its server stays tiny, and even the admin sees only encrypted data. Pick Immich if you want plain files on your own disk. Pick Ente if you host for family or friends who shouldn't have to trust you with every photo.

### Ente vs PhotoPrism

PhotoPrism is at its best with big archives from cameras and old disks, and it sorts and tags them on the server. It has no backup app of its own for phones. Ente starts from the phone. Fly.io has a template for it too.

### Ente vs iCloud Photos

iCloud Photos is the easy choice when everyone has Apple devices, and it can be end-to-end encrypted if you turn on Advanced Data Protection. Ente works the same on Android, Windows, Linux and the web, so a mixed family can share one album.

## Ente's own service or self-hosting

Ente runs its own service, with a free plan and paid plans by storage size. It keeps several copies of each photo in different places, and there is nothing to look after. The [Ente website](https://ente.com/photos/#pricing) has the prices.

With your own server you choose the region, decide who gets an account and how much space they have, and pay for the storage you use instead of a plan. The apps are the same ones from the app stores. You point them at your address once. The trade is that updates and backups are yours to do.

## Hosting Ente on Fly.io

Self-hosting Ente normally means a Linux box, Docker Compose, a database, an S3 storage server that phones can reach from outside, a reverse proxy with certificates for several web apps, and a file of keys. This template sets all of that up in one launch. Ente's official server and web apps run on one small VM that stays on, which Fly.io calls a Machine. Accounts and albums are in Managed Postgres. The encrypted photos are in a private Tigris bucket, and phones send them straight there, so the small Machine never slows an upload down. Every address has HTTPS, and the launch makes your own encryption keys.

## Why run Ente on Fly.io

- **Storage that never fills up.** The bucket grows with the library. There is no disk to resize.
- **Pay for photos, not for a plan.** You pay per gigabyte that you store, with a small Machine and a small database next to it.
- **Works outside the house.** Phones back up from any network, with no port forwarding on a home router and no VPN.
- **Private twice.** The photos are encrypted before they leave the phone, and the bucket is closed to the public.
- **You decide who gets in.** Sign-up codes come to you until you set up email, and one setting closes the door to new accounts.

## After you deploy

1. Sign up in the browser. The first account is the admin.
2. Read the six-digit code in the app's log, and save your recovery key.
3. Install Ente Photos on your phone, tap the first screen seven times, and paste your server's address.
4. Give your account more space with [Ente's command line tool](https://ente.com/help/cli/), then turn on backup. Each account starts small, so do it before the first big upload.

The deploy notes below cover adding people, email, updates and backups.

## Questions

### Is Ente free to self-host?

Yes. The server and the apps are open source under the AGPL license, and there is no paid edition to unlock. You pay Fly.io for the Machine, the database and the storage.

### How much does it cost to self-host Ente?

{cost} The price covers the Machine and the database. Photos are extra: you pay Tigris prices for each gigabyte that you store, and the deploy notes show what a library costs. Ente itself charges nothing.

### Can the person who runs the server see my photos?

No. Photos, album names, faces and places are encrypted on your device with keys that come from your password. The admin sees who has an account and how much space they use.

### What happens if I forget my password?

You use the recovery key that Ente shows when you sign up. Without the password and without that key, nobody can open the photos, so keep it in a safe place.

### Can I move from Google Photos to Ente?

Yes. Export your library with Google Takeout and import it with Ente's desktop app. It keeps dates, places and descriptions, and your albums.

### Do the normal phone apps work with my own server?

Yes. Ente Photos from the App Store, Google Play or F-Droid can use your server. Tap the first screen seven times to open the developer settings, and enter the address there.

### What are the alternatives to Ente?

Immich, if you want plain files on your own disk and a bigger server. PhotoPrism, for a large archive from cameras. Google Photos, for the best editing tools. iCloud Photos, if everyone has Apple devices. Ente's own service, for the same app with no server.

### Can I get my photos out again?

At any time. The desktop app and the command line tool export the originals into normal folders, one for each album.

## Deploy Ente on Fly.io

Choose Deploy, pick a region and a name, and Fly.io sets up the server, the web apps, the database and the bucket. Sign up, connect your phone, and let tonight's backup be the first one that only you can open.

## Links

- [Ente website](https://ente.com)
- [Ente source on GitHub](https://github.com/ente/ente)
- [Ente help](https://ente.com/help/)
- [Self-hosting guide](https://ente.com/help/self-hosting/)
- [Import from Google Photos](https://ente.com/help/photos/migration/from-google-photos/)
- [Ente command line tool](https://ente.com/help/cli/)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris storage on Fly.io](https://docs.fly.io/tigris)
