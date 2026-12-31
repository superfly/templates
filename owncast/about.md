Go live on your own page, with your own name on it and no ads before the show. [Owncast](https://owncast.online) is a self-hosted live streaming server with chat, and an open source alternative to Twitch and YouTube Live. You stream from OBS as you do now. Viewers open your address, watch and talk, and they don't need an account. No algorithm decides who sees you, and the chat, the look and the settings are yours.

This template runs Owncast on Fly.io, with an address for OBS, an HTTPS page for viewers and a disk for your settings.

## What you can do with Owncast

- **Stream events under your own brand.** A concert, a church service or a club night plays on a page with your logo and links.
- **Talk with your viewers.** Chat is built in, works without sign-up, and lets you choose moderators.
- **Put the show on your website.** Embed the video or the chat in a page you already have.
- **Bring people back.** Tell viewers that you are live through browser notifications or Discord.
- **Reach the Fediverse.** People can follow your channel from Mastodon once you turn that on.
- **Keep your tools.** OBS, Streamlabs and other programs that send RTMP work with it.

## Owncast compared with other tools

### Owncast vs Twitch

Twitch has the audience. People browse it, find new streamers and pay for subscriptions. It also has the ads, the rules and a share of your income. Owncast has no crowd of its own, so you bring your viewers. Pick Twitch to be discovered. Pick Owncast for people who already know you, or for a stream that has to be on your own site. Some streamers send the same show to both.

### Owncast vs YouTube Live

YouTube Live is free, scales to any audience and saves the recording. It also puts your show beside everyone else's, and a copyright claim can stop it in the middle. Pick YouTube for reach and an archive. Pick Owncast for a page with nothing on it but you.

### Owncast vs PeerTube

PeerTube is a self-hosted video site, with uploads, channels, comments and live streams. It is the larger system, with a database and more to look after. Pick PeerTube to replace YouTube's library. Pick Owncast for one live channel that is up in minutes.

### Owncast vs Zoom

Zoom is for conversations, where people speak and share screens. Owncast is one to many. For a talk with an audience that only listens and types, a web page is easier to join than a meeting.

## Hosting Owncast on Fly.io

A live server has two doors. OBS sends video over RTMP, which isn't a web protocol, and viewers come in over HTTPS. Many hosts only offer the second. This template opens both. It runs Owncast from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the settings, the chat and the video in progress. The launch adds a dedicated IPv4 address, billed monthly, for OBS.

## Why run Owncast on Fly.io

- **OBS connects without tricks.** RTMP has its own address on the usual port, so you paste the server and the key, and go live.
- **Your home upload carries one stream.** The server sends it on to all the viewers, so a crowd doesn't slow your connection.
- **More power for the big night.** Move to a larger Machine before the event, and back again the next day.
- **Close to your audience.** Choose the region where your viewers live.

## After you deploy

1. Open the admin page right away and change the admin password and the stream key. Both start with a default that anyone can look up, so until you change them, anyone can sign in or stream to your page.
2. Put the server address and your new key into OBS.
3. Add your name, logo and links.
4. Start a test stream and open your page on a phone.

The deploy notes below cover video quality, updates and backups.

## Questions

### Is Owncast free?

Yes. It is free and open source under the MIT license, and it takes no share of what you earn. Fly.io bills for the server and for the video that goes out to viewers.

### How much does it cost to self-host Owncast?

{cost} The fixed part covers the Machine, a Volume and the IPv4 address. The other part is the video itself, because each viewer gets their own copy, billed as outbound data. A small audience costs little, and a large one can cost more than the server.

### What are the alternatives to Owncast?

Twitch, for an audience that finds you. YouTube Live, for free delivery and an archive. PeerTube, for a self-hosted video site. Zoom, for a meeting where everyone talks.

### How many people can watch?

Bandwidth sets the limit more than the server does. For a large audience, connect Owncast to S3-compatible object storage, and viewers load the video from there.

### Does Owncast record my streams?

No, it plays only what is live. Record in OBS at the same time, and you have a clean copy to upload anywhere.

### Which software can I stream with?

Anything that sends RTMP to a custom server. Most people use OBS, which is free. Phone apps such as Larix Broadcaster work too, so you can go live from the street.

### Can I make my stream private?

Not with a built-in setting. Anyone with the address can watch, so share it only with the people you want, or add an authentication plugin.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set the new address as the server URL in Owncast's admin page.

## Deploy Owncast on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the IPv4 address and the HTTPS page. A few minutes later you change the passwords, press Start Streaming in OBS and see yourself live.

## Links

- [Owncast website](https://owncast.online)
- [Owncast source on GitHub](https://github.com/owncast/owncast)
- [Owncast docs](https://owncast.online/docs/)
- [Object storage for Owncast](https://owncast.online/docs/storage/)
- [Dedicated IPv4 and services on Fly.io](https://docs.fly.io/networking/services)

This template is not endorsed by or affiliated with Owncast. The logo is by [Owncast](https://owncast.online), under the [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) license.
