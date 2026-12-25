Play the music you own on every device, with no subscription and no song that disappears. Navidrome is a self-hosted music server, a kind of personal Spotify for your own collection. Copy in your albums, and they appear with covers and artists in a web player and in dozens of phone and desktop apps. Your CDs, your Bandcamp purchases and that live recording nobody else has are all in one place.

This template runs Navidrome on Fly.io with a disk for the music and an HTTPS address. It stops when nobody listens and starts again with the next play.

## What you can do with Navidrome

- **Take the whole collection with you.** Stream your albums on the train, at work or in the car.
- **Pick the app you like.** Navidrome works with the many Subsonic apps for Android, iPhone, Mac, Windows and Linux.
- **Save mobile data.** Keep lossless FLAC files on the server, and let Navidrome shrink them as they stream.
- **Let playlists fill themselves.** Write a rule such as "rated four stars, not played this year".
- **Share the server, not the taste.** Each person has their own favorites, playlists and play counts.
- **Send a friend an album.** A share link plays in the browser, without an account.

## Navidrome compared with other tools

### Navidrome vs Spotify

Spotify has nearly every song ever released and finds new ones for you. You rent it, though, and tracks come and go with the contracts. Navidrome plays only what you own, and it stays as you left it. Pick Spotify to discover music. Pick Navidrome for a collection you built over years. Plenty of people keep both.

### Navidrome vs Plex and Plexamp

Plexamp is a well-loved music player on top of a Plex server, with some features kept for Plex Pass members. Plex also handles films, needs an account with the company, and is a larger program. Navidrome is small, open source and only for music. Pick Plex if you already have it for films. Pick Navidrome for a light server and a free choice of apps.

### Navidrome vs Jellyfin

Jellyfin is a free media server for films, series and music. Its music side is good, but it isn't the main act. Navidrome was made for music, and handles large libraries on little memory. Pick Jellyfin for video and music together. Pick Navidrome for music alone.

### Navidrome vs Audiobookshelf

Audiobookshelf is for spoken word. It remembers your place in a book and downloads podcasts. Navidrome is for albums. Fly.io has a template for each.

## Hosting Navidrome on Fly.io

Many people start with Navidrome on a computer at home, and then want it outside. That takes a router change, a domain and a certificate. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the music and the database. The app has an HTTPS address from the first minute, and Navidrome makes its own keys. You copy in your music and it does the rest.

## Why run Navidrome on Fly.io

- **Silence is cheap.** The Machine stops when the music does, and after that only the disk is billed.
- **It works away from home.** Phone apps connect to the HTTPS address on any network, with no VPN.
- **Near your ears.** Pick a region close to you, so songs start quickly.
- **A second home for the collection.** The music is on an encrypted Volume with a snapshot every day, away from the drive in your cupboard.

## After you deploy

1. Open the app right away and create the admin account. Until you do, anyone who opens the URL can.
2. Copy in a first album with the command from the deploy notes, and let Navidrome scan it.
3. Play something in the browser.
4. Install a Subsonic app on your phone, and enter your server's address, name and password.

The deploy notes below cover copying large collections, updates and backups.

## Questions

### Is Navidrome free?

Yes. It is free and open source under the GPL-3.0 license, with no paid tier. Some of the phone apps cost a little, and many are free. Fly.io bills for the server and for the data that streaming sends out.

### How much does it cost to self-host Navidrome?

The software costs nothing, so the cost is one small Machine, which stops when idle, and a Volume the size of your collection. This page shows the most the server costs in a month before you deploy. Streamed data is billed as it leaves.

### What are the alternatives to Navidrome?

Spotify or Apple Music, for a catalog you rent. Plex with Plexamp, for a polished player. Jellyfin, for films and music on one server. Audiobookshelf, for audiobooks and podcasts.

### Which phone apps work with Navidrome?

Any app that supports the Subsonic API. Navidrome's site has [a list of them](https://www.navidrome.org/apps/) for each system, and most can save songs for offline listening.

### How do I upload my music?

You copy the folder from your computer with one command, because Navidrome has no upload button. It never changes your music files. The deploy notes give the command.

### Does it work with Last.fm and ListenBrainz?

Yes. Navidrome can send what you play to both. Each person connects their own ListenBrainz account in their settings, and Last.fm needs a free API key that you add once.

### Can other people hear my music?

Only people with an account or a share link that somebody made. You add accounts yourself, and you can turn sharing off.

### Why does the first song take a moment?

The Machine was stopped, so it has to start. The songs after it begin at once. You can also keep the Machine always on.

## Deploy Navidrome on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account, copy in an album and press play.

## Links

- [Navidrome website](https://www.navidrome.org)
- [Navidrome source on GitHub](https://github.com/navidrome/navidrome)
- [Navidrome docs](https://www.navidrome.org/docs/)
- [Apps that work with Navidrome](https://www.navidrome.org/apps/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
