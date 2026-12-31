Press play on the films, series and music you own, from any screen, with no subscription. [Jellyfin](https://jellyfin.org) is a free, open source media server, a kind of personal Netflix for your own collection. Copy in your files, and they turn into a library with posters, descriptions and cast lists. It remembers where everyone stopped, in the living room, on the train or at a friend's house.

This template runs Jellyfin on Fly.io, always on, with a disk for your media and an HTTPS address that your TV, phone and browser can reach from anywhere.

## What you can do with Jellyfin

- **Build your own streaming service.** Films, series, music and home videos sit in one place, with artwork that Jellyfin finds for you.
- **Stop on the TV, go on with the phone.** Your place in a film follows you to every device.
- **Watch away from home without a pass.** Jellyfin has no paid tier, so remote streaming, phone apps and user accounts are all included.
- **Give everyone their own account.** Each person has their own history and favorites, and children see only what you allow.
- **Watch together from two cities.** SyncPlay keeps the same film in step for the whole group.
- **Use the screen you have.** There are apps for Android, iPhone, Apple TV, Android TV, Fire TV, Roku and Kodi, and a player in the browser.

## Jellyfin compared with other tools

### Jellyfin vs Plex

Plex is polished, has an app for nearly every TV, and adds free channels and rentals to your own files. You sign in through an account with the company, and watching your own videos away from home needs a paid pass. Jellyfin has no company account, no ads and no pass. Its apps are plainer. Pick Plex for the smoothest apps and the extras around them. Pick Jellyfin for a server that is yours from the sign-in page to the last file.

### Jellyfin vs Emby

Jellyfin began in 2018 as a fork of Emby, when Emby stopped being open source, so the two still feel related. Emby keeps offline downloads, recording and faster video conversion for its paid Premiere plan. Jellyfin gives you all of its features for free. Pick Emby if you want a commercial product with a company behind it. Pick Jellyfin for open source with nothing held back.

### Jellyfin vs Kodi

Kodi is a player that runs on the box beside your TV, and each box keeps its own library. Jellyfin is a server, so one library serves every screen in the house and outside it. They also work as a pair, with Kodi as the player and Jellyfin behind it.

### Jellyfin vs Navidrome and Audiobookshelf

Jellyfin plays music and audiobooks as well as video, and one server for everything is easy to look after. Navidrome does more for a music collection, and Audiobookshelf does more for audiobooks and podcasts. Fly.io has a template for each.

## Hosting Jellyfin on Fly.io

A media server at home works well on the sofa. Outside, it needs an open router port, a domain and a certificate, or a VPN on every phone. It also shares your home's upload speed with everything else. This template puts Jellyfin on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the media and the library. The app has an HTTPS address from the first minute, and there is no database to set up.

It is at its best when your devices can play your files as they are, which Jellyfin calls direct play. The server then only sends the file, and a small Machine is enough. MP4 files with H.264 video and AAC sound play this way almost everywhere. When a device can't play a file, Jellyfin converts the video while you watch. That is slow work for a small shared CPU, so convert such files on your own computer first, or give the Machine more CPU.

## Why run Jellyfin on Fly.io

- **Your router stays closed.** Friends and family connect to an HTTPS address, not to your home network.
- **Your home upload speed stops being the limit.** You upload a film once, and after that it streams from a data center.
- **Close to the audience.** Pick the region nearest to the people who watch, so playback starts quickly.
- **The shelf can grow.** Start with a small disk, and make it larger when the collection needs it, without moving a file.
- **Daily copies.** The Volume is encrypted at rest, and Fly.io takes a snapshot every day and keeps each one for 5 days.

## After you deploy

1. Open the app right away and create the admin account in the setup guide. Until you finish it, anyone who opens the URL can.
2. Copy in a first film or series with the command from the deploy steps.
3. Add a library for it in the dashboard, and wait for the posters.
4. Press play in the browser, then install the app on your phone or TV and enter your server's address.
5. Create an account for each person who will watch.

The deploy notes below cover folder names, formats that play best, updates and backups.

## Questions

### Is Jellyfin free?

Yes, all of it. Jellyfin is open source under the GPL-2.0 license and made by volunteers, with no paid tier and no premium features. Fly.io bills for the server and for the data that streaming sends out.

### How much does it cost to self-host Jellyfin?

{cost} The price covers one small Machine that stays on and a disk for a starter collection. A bigger disk is the main thing that adds to it. It suits a shelf of favorites better than an archive of many terabytes. Each film that you stream counts as outbound data, so the more your household watches, the more that part adds.

### Is Jellyfin a good Plex alternative?

For your own files, yes. You get the library, the accounts, the apps and remote streaming without a pass or an account with a company. You give up some polish, and the free channels and rentals that Plex adds. Your media folders move over as they are.

### What are the alternatives to Jellyfin?

Plex and Emby, for commercial media servers. Kodi, for a player on one TV. Navidrome, for music alone. Audiobookshelf, for audiobooks and podcasts. Netflix, for a catalog you rent.

### Can Jellyfin transcode video here?

It can, and it suits a short clip or a change of sound format better than a whole film. This Machine has shared CPUs and no graphics card, so long conversions fall behind the film. Files that your devices play directly don't have that problem. Jellyfin has [a table of formats](https://jellyfin.org/docs/general/clients/codec-support) for each app.

### Which devices work with Jellyfin?

Any modern browser, and phones and tablets with Android or iOS. For the TV there are apps for Apple TV, Android TV, Fire TV, Roku and others. Jellyfin's site has [the full list](https://jellyfin.org/downloads/clients).

### How do I add films to Jellyfin?

Jellyfin starts as an empty shelf for media you already have, such as home videos, recordings and films you own. You copy a folder from your computer with one command, because it has no upload button. Give each film a folder with its name and year, and Jellyfin finds the right poster and description.

### Can I share my Jellyfin server?

Yes. You create an account for each person and choose which libraries they see. Nobody can sign up on their own.

## Deploy Jellyfin on Fly.io

Choose Deploy, pick a region and a name, and finish the setup guide when the app is up. Your first film is one upload away.

## Links

- [Jellyfin website](https://jellyfin.org)
- [Jellyfin documentation](https://jellyfin.org/docs/)
- [Source code on GitHub](https://github.com/jellyfin/jellyfin)
- [Apps for every device](https://jellyfin.org/downloads/clients)
- [Name your films](https://jellyfin.org/docs/general/server/media/movies)

The [Jellyfin logo](https://github.com/jellyfin/jellyfin-ux) is by the Jellyfin project, under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
