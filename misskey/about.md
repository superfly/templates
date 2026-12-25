Run a social network that's fun to use. [Misskey](https://misskey-hub.net/en/) is the open source alternative to X (Twitter) with emoji reactions, custom emoji, channels, chat and a file drive. The server is yours, and it can talk to thousands of others, so people on Mastodon and other fediverse servers can follow the people on it.

This template gives you a complete Misskey server on Fly.io: the web app, live updates, background jobs, a Postgres database and storage for uploads, all connected.

## What you can do with Misskey

- **React with any emoji.** A like is one of hundreds of answers. Upload your own images as custom emoji, and use them in posts, names and reactions.
- **Give a fandom, a club or a friend group its home.** Channels hold a topic each, chat is for the talk on the side, and local timelines show only what your own people post.
- **Watch for what you care about.** An antenna collects every post that matches your words or people. Clips save the good ones, to keep or to share.
- **Lay it out your way.** The deck shows several timelines side by side. Themes, widgets and plugins change the rest.
- **Write with style.** Posts can hold big, spinning or colored text, polls, hidden parts and pictures. Longer pieces go on pages, and photos in a gallery.
- **Decide who can do what.** Roles set storage, posting limits and moderator rights, for one person or for everyone who meets a condition.
- **Build bots and tools.** Misskey has an open API, live streams and webhooks, with no paid plan in front of them.

## Misskey compared with other tools

### Misskey vs Mastodon

Both are open source, and people on one can follow people on the other. Mastodon is the calm one, with a plain look, many phone apps and a like button. Misskey is the playful one, with emoji reactions, a drive for your files, antennas, channels and a layout that you can take apart. Pick Mastodon for a public institution. Pick Misskey for a community that wants to have fun.

### Misskey vs X (Twitter)

X has the bigger crowd. It also ranks what you see, sells ads around it, and can change the rules any day. On your own Misskey server, posts come in the order people wrote them, there are no ads unless you add some, and nobody can suspend you.

### Misskey vs Bluesky

Bluesky is quick to join and feels like one big site. Most people there use servers that one company runs. With Misskey you run the whole place: its name, its look, its emoji, its rules and its data.

### Misskey vs Discord

Discord is made for live chat in a closed group, and old messages are hard to find again. Misskey has chat too, but most of it happens on the timeline, where a post can be read, linked and answered months later. It also lets people outside the group follow along.

## Managed Misskey or self-hosting

A few companies, such as Elestio, run Misskey for you and take care of updates and backups. You can also join a server that someone else runs. That costs nothing, and you live by their rules.

A server of your own gives you the rest: every setting, your own custom emoji, your own limits on uploads, the database itself, and a handle that ends in your address. You look after updates, backups and moderation. This template does the setup for you.

## Hosting Misskey on Fly.io

Misskey needs a database, a job queue, a place for files and an HTTPS address before the first post. This template connects them at launch. One Machine runs Misskey from its official image, with the queue beside it. Managed Postgres holds accounts and posts, and a disk that grows as you need it holds the uploads.

Sign-up starts closed. The first visitor makes the admin account and says who the server is for. Misskey then sets its limits to match one person, a group or the public.

## Why run Misskey on Fly.io

- **Posts move right away.** A new post shows up on an open page in about a second, and reaches a follower on another server in a few.
- **Always on.** Other servers send their posts all day and all night, and the Machine is there to take them.
- **The queue survives a restart.** It is saved on the disk, so posts on their way to other servers still go out.
- **The database has daily backups.** Managed Postgres makes them for you, and the disk with the uploads gets a snapshot each day.
- **A certificate from the start.** Other servers talk to yours only over HTTPS, and Fly.io makes and renews the certificate.
- **Room to grow.** Change one line for more memory when your community takes off.

## After you deploy

1. Choose your address first. The part of a handle after the second `@` stays for good, so connect your own domain before you make an account.
2. Open the site right away and make the admin account. The first person there gets it. Leave the initial password empty, and save the password that you choose.
3. Answer the setup questions. Say Yes to the fediverse to follow and be followed from other servers.
4. Upload a few custom emoji. It is the fastest way to make the place feel like yours.
5. Make invitation codes for your friends. Before you open sign-up to strangers, connect a mail server in the Control Panel, so Misskey can check their addresses.

The deploy notes below have each step.

## Questions

### Is Misskey free?

Yes. It is open source under the AGPL-3.0 license, with no paid edition and no charge per person. You pay for the hosting only.

### How much does it cost to self-host Misskey?

{cost} The price covers the Machine, Managed Postgres and the disk. It doesn't rise with each person who joins. Pictures from other servers aren't kept on your disk unless you ask for it, so it grows with what your own people upload.

### Can I run a Misskey server just for myself?

Yes. The setup has a choice for a single user, which keeps sign-up closed and gives you generous limits. You follow whoever you like on any server, and they can follow you back.

### Can people on Mastodon follow me?

Yes, once you say Yes to the fediverse. Misskey and Mastodon both speak ActivityPub, the shared language of the fediverse. Someone on Mastodon searches for your full handle and presses Follow.

### Is there a Misskey app for iPhone and Android?

The Misskey team recommends its web app, which you can add to your home screen and use like any other app. Volunteers make apps too, such as Aria and Miria, for both iPhone and Android. Apps made for Mastodon mostly don't work with Misskey, because its API is different.

### Is Misskey only in Japanese?

No. It began in Japan, and volunteers translate it into many languages, English among them. Each person picks their own language.

### Can I use my own domain?

Yes, but do it first. Add the domain in Fly.io, put it in one setting, and deploy again before you make the first account. Misskey can't change it later.

### What are the alternatives to Misskey?

Mastodon, for a calmer place with more apps. GoToSocial, for a very light server for a few people. Sharkey, a version of Misskey with extra features. Pixelfed, for photos. Lemmy, for links and long threads. All of them speak ActivityPub too.

## Deploy Misskey on Fly.io

Choose Deploy, pick a region close to your friends, and choose a name that looks good after the second `@`. A few minutes later, make your account, post your first note, and send your friends an invitation.

## Links

- [Misskey website](https://misskey-hub.net/en/)
- [Misskey source code](https://github.com/misskey-dev/misskey)
- [Misskey documentation](https://misskey-hub.net/en/docs/about-misskey/)
- [Apps for Misskey](https://misskey-hub.net/en/docs/for-users/resources/apps/)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)
