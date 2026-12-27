Start a forum that nobody can take away from you. [Lemmy](https://join-lemmy.org) is the open source alternative to Reddit, with communities, votes, threaded comments and your own moderators. The server is yours, and it talks to hundreds of others, so your people can join communities anywhere, and people anywhere can join yours.

This template gives you a complete Lemmy server on Fly.io: the website, the API for phone apps, image uploads and a Postgres database, all connected.

## What you can do with Lemmy

- **Give every topic a community.** Each one has its own name, icon, rules and moderators. Let anyone make them, or keep that for admins.
- **Let votes bring up the best.** People post links, text and pictures, and vote up or down. Sort by active, hot, new, top or most comments.
- **Talk in threads.** Replies nest under each other, so a long discussion stays easy to follow.
- **Join the wider network.** Subscribe to a community on another server and answer there, with the account you have at home.
- **Moderate in the open.** Remove, lock, pin and ban, with a public log of what moderators did. Reports go straight to them.
- **Choose who gets in.** New people answer your question and wait for a yes, or you open the door, or you close it.
- **Read it your way.** More than a dozen apps work with Lemmy, and there are RSS feeds for the front page and for each community.
- **Build on it.** Bots and tools use the same open API as the website, with no paid plan in front of it.

## Lemmy compared with other tools

### Lemmy vs Reddit

Reddit has far more people. It also has ads, an algorithm, a paid API, and rules that can change overnight. Your own Lemmy server has no ads and no secret ranking, and any app may use it. Reddit can close a subreddit. Nobody but you can close a community on your server.

### Lemmy vs Discourse

Discourse is a classic forum for support and long discussions, with many plugins and settings. Lemmy is about links and votes: the best posts rise, and the page changes all day. Pick Discourse for a product's help forum. Pick Lemmy for a community that shares what it finds, and wants to be part of a larger network.

### Lemmy vs Discord

Discord is a chat, so yesterday's good answer scrolls away, and search engines never see it. Lemmy keeps each topic on its own page, which people can find, link to and answer months later.

### Lemmy vs Mastodon

Both speak ActivityPub, the shared language of the fediverse. Mastodon is about people: you follow someone and read their posts. Lemmy is about topics: you subscribe to a community and read what everyone brings there.

## Managed Lemmy or self-hosting

Companies such as Elestio and Communick run a Lemmy server for you and take care of the updates. You can also join a public server for free, and live by its rules and its admin's plans.

With your own server, you set the rules, pick the look, decide which other servers to talk to, and hold the database. You also look after updates, backups and moderation. This template does the setup for you.

## Hosting Lemmy on Fly.io

Lemmy is five programs: the server, the website, an image service, a Postgres database, and a router in front that sends each request to the right one. The usual way is a server of your own, a settings file, a proxy and a certificate. Here they start together on one Machine, from the official images, with new passwords, an HTTPS address and a disk that grows as you need it.

The first visitor makes the admin account. After that, new people have to apply, and you say yes or no.

## Why run Lemmy on Fly.io

- **Online in minutes.** Pick a name and a region, wait a minute, and set up your admin account.
- **Always on.** Other servers send posts, comments and votes all day and all night, and the Machine is there to take them.
- **Quick for your people.** Pick the region nearest to them, and the pages, the search and the pictures all come from there.
- **Private where it should be.** Only the website and its API are open to the internet. The database and the image service can't be reached from outside.
- **A snapshot every day.** Fly.io saves the disk with your posts and pictures each day, and keeps each snapshot for five days.
- **Room to grow.** Change one line for more memory when your community takes off.

## After you deploy

1. Choose your address first. It is part of every name on the server and stays for good, so connect your own domain before you make an account.
2. Open the site right away and make the admin account. The first person there gets it.
3. Name the site, and add an icon and a few rules. Keep applications on, so that you decide who joins.
4. Make two or three communities and put a few good posts in each. An empty forum is hard to join.
5. Subscribe to some communities on other servers. [Lemmyverse](https://lemmyverse.net/communities) lists thousands, and your front page fills up by itself.

The deploy notes below have each step.

## Questions

### Is Lemmy free?

Yes. It is open source under the AGPL-3.0 license, with no paid edition. Donations fund its development. You pay for the hosting only.

### How much does it cost to self-host Lemmy?

{cost} The price covers the Machine and the disk, database included. It doesn't rise with each person who joins. The disk grows with your posts and pictures, and with the communities that your people follow elsewhere.

### Can I run a Lemmy server just for myself?

Yes. Close sign-up, subscribe to the communities you like on any server, and read them all on your own front page. Your account and your subscriptions then depend on nobody else.

### Is there a Lemmy app for iPhone and Android?

Yes, many. Voyager and Thunder work on both, Mlem is for iPhone, and Jerboa for Android comes from the Lemmy team. Type your server's address when you sign in. The website works well on a phone too.

### Can I keep my Lemmy server private?

Yes. Turn on Private Instance in the admin settings, and only people with an account can read it. Turn off federation too. Otherwise, other servers can still fetch your communities.

### How do I stop spam and trolls?

New people have to apply, which keeps most bots out. You can also add a captcha, set how fast people may post, name moderators for each community, and block whole servers.

### Can I use my own domain?

Yes, but do it first. Add the domain in Fly.io, put it in two settings, and deploy again before you make the first account. Lemmy can't change it later.

### What are the alternatives to Lemmy?

PieFed and Mbin are close relatives, and they share communities with Lemmy. Discourse and Flarum are classic forums. For short posts, there are Mastodon and Misskey.

## Deploy Lemmy on Fly.io

Choose Deploy, pick the region nearest your people and a name you'd like to see in every address. A few minutes later, make your account, open your first community, and post the link you wanted to talk about.

## Links

- [Lemmy website](https://join-lemmy.org)
- [Lemmy source code](https://github.com/LemmyNet/lemmy)
- [Lemmy documentation](https://join-lemmy.org/docs/)
- [Apps for Lemmy](https://join-lemmy.org/apps)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)

The [Lemmy logo](https://github.com/LemmyNet/lemmy#credits) is by Andy Cuccaro, under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
