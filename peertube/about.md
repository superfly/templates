Publish your videos on a site with your name on it, with no ads and no algorithm deciding who sees them. [PeerTube](https://joinpeertube.org) is the open source, self-hosted alternative to YouTube and Vimeo. You get channels, playlists, comments, subscriptions and an embedded player on your own server, and you make the rules. Your site can also follow other PeerTube sites, and people can follow your channels from Mastodon. There is no charge for each video, viewer or seat.

This template runs PeerTube on Fly.io with its database, its job queue and a disk for your videos already connected. The admin account is ready when you open it, and sign-up is closed until you say otherwise.

## What you can do with PeerTube

- **Run a channel that nobody can take away.** Publish talks, lessons or a show under your own address. No ads play in front of your work, and no strike system can close your channel.
- **Put video on your website.** Copy the embed code into a blog, a shop or a course. The player shows your video with no ads around it.
- **Share with only the right people.** Make a video public, unlisted, private, open to signed-in members, or locked with a password.
- **Give a school, club or company its own video site.** Add accounts for each person, set how much space each one gets, and choose who moderates.
- **Be found on other sites.** PeerTube speaks ActivityPub, so other PeerTube sites can show your videos and Mastodon users can follow, like and comment.
- **Edit in the browser.** Turn on the studio in the admin pages, and your users can trim a video or add an intro and a watermark. The link stays the same.

## PeerTube compared with other tools

### PeerTube vs YouTube

YouTube has the audience. If you live from ad income or need people to find you by search, stay there. In return, viewers get ads and tracking, and the suggestions beside your video lead them to somebody else. On PeerTube the page is yours, and nobody is tracked for ads. Pick YouTube to reach strangers. Pick PeerTube for people who already look for you, such as students, members, customers and readers. Many people use both, and send viewers to the site they own.

### PeerTube vs Vimeo

Vimeo is a polished hosted service with a clean player, review tools and support, and you pay for each seat every month. PeerTube gives you the clean player, passwords, channels and statistics, with no seats to count. You look after the server and the space. Pick Vimeo for client reviews and a team that wants no server. Pick PeerTube to host a library that grows, or to give many people an account.

### PeerTube vs Jellyfin

Jellyfin plays the films and shows that you already own, for you and your family. PeerTube publishes videos that you made, for anyone you choose, with channels, comments and links to share. Pick Jellyfin for a private media library on your TV. Pick PeerTube for your own video site.

### PeerTube vs Owncast

Owncast does one thing, a live stream with a chat, like your own Twitch channel. PeerTube is built around videos that stay online. Pick Owncast for live shows. Pick PeerTube for a library that people come back to. Fly.io has a template for each.

## Hosting PeerTube on Fly.io

A video site needs more parts than a blog does: the app, a database, a job queue, a video converter and enough disk. This template connects them for you.

PeerTube, its Postgres database and its queue run on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your videos, images, accounts and comments. The launch generates the admin password and the secret key, sets your app's address and leaves sign-up closed. When you upload a video, PeerTube converts it in the background to a format that plays in any browser, and the page appears when it is ready.

## Why run PeerTube on Fly.io

- **The conversion queue survives a restart.** Jobs are saved on the disk, so a video that was half converted continues after an update.
- **HTTPS from the first minute.** Other PeerTube sites and Mastodon need a valid certificate before they talk to yours. Your address has one at launch.
- **Viewers help to carry the load.** When many people watch the same video, their browsers pass parts of it to each other. It's on unless you choose a private or an institutional site in the first questions, and you can change it in the settings.
- **Room for the next hundred videos.** The disk grows by itself as your library fills it.
- **Near your viewers.** Video starts sooner from a server that is close. Pick a region near the people who watch.
- **A daily snapshot of everything.** Fly.io copies the disk each day, with your videos and the database on it.

## After you deploy

1. Sign in as `root` with the password from the launch, and answer the questions about your site.
2. Change the password in your account's settings.
3. If you want your own domain, connect it now. Other sites remember your videos by their address, so choose it before the first one.
4. Make a channel, choose **Publish**, and upload a video.

The deploy notes below cover your own domain, email, smaller video sizes, updates and backups.

## Questions

### Is PeerTube free?

Yes. PeerTube is open source under the AGPL license, with no paid edition and no locked features. It is made by Framasoft, a French non-profit that lives from donations. You pay Fly.io for what the site runs on.

### How much does it cost to self-host PeerTube?

{cost} That covers a server and a disk for your first videos, with the database on it. Two things add to it: a bigger disk as your library grows, and your viewers, because a view sends the video out. Unless you choose a private or an institutional site, people who watch at the same time share parts of it, so your server sends less.

### What are the alternatives to PeerTube?

YouTube, for reach and ad income. Vimeo, for a hosted service with support. MediaCMS, another open source video site, without the links to other sites. Owncast, for live shows only.

### Can I move my YouTube channel to PeerTube?

Yes, for videos that you own. An admin can turn on imports, and then PeerTube copies a video from its address or keeps a whole channel in step. YouTube sometimes blocks servers that download from it, so keep your original files and upload those when you can.

### How big a server does PeerTube need?

Showing videos takes little work, because PeerTube sends finished files. Converting a new upload is the heavy part, and a long film can take longer than its own running time. If you publish many videos a day, give the Machine more CPU.

### Can other people upload videos to my site?

Only the people you allow. Sign-up is closed at the start. You can add accounts yourself, or open sign-up and approve each request, and set a limit on space for each account.

### Does PeerTube have a phone app?

Yes. The PeerTube app is on Google Play, the App Store and F-Droid. The site also works in a phone's browser.

### Can I stream live with PeerTube?

PeerTube can do it, but a stream needs a port that this template doesn't open. If live shows are your main reason, look at Owncast.

## Deploy PeerTube on Fly.io

Choose Deploy, type your email, and pick a region near your viewers. Fly.io creates the disk and the Machine, starts the database, and a few minutes later your video site is online. Save the admin password, sign in, and publish your first video.

## Links

- [PeerTube website](https://joinpeertube.org)
- [PeerTube documentation](https://docs.joinpeertube.org)
- [PeerTube on GitHub](https://github.com/Chocobozzz/PeerTube)
- [PeerTube questions and answers](https://joinpeertube.org/faq)
