Run a social network where you make the rules and nobody sells the feed. [Mastodon](https://joinmastodon.org) is the open source alternative to X (Twitter): short posts, photos, polls and replies, in the order people wrote them, with no ads. Your server is yours, and it still talks to thousands of others, so the people on it can follow and be followed by anyone in the fediverse.

This template gives you a complete Mastodon server on Fly.io: the web app, live updates, background jobs, a Postgres database, Redis and storage for media, all connected.

## What you can do with Mastodon

- **Own your handle.** You post as `@you@your-server`, on an address that you control. No company can take the name, change the rules or close the site under you.
- **Give a community its own home.** A club, a school, a city or a newsroom gets a public square with its own look, rules and moderators, and stays open to the outside world.
- **Speak for your organization.** The European Commission and other public bodies run their own servers, so every account on them is official by its address.
- **Read in order.** The home feed shows the people you follow, newest first. Lists, filters and hashtags do the sorting, and you choose them.
- **Moderate your way.** Take reports, limit or block whole servers, close sign-up, or approve each new person by hand.
- **Build on it.** Everything has an open API, so bots, scheduled posts and your own tools need no paid plan.

## Mastodon compared with other tools

### Mastodon vs X (Twitter)

X has the bigger crowd and breaking news from everywhere. It also decides what you see, shows ads, and charges for API access. Mastodon has neither ads nor a ranking you can't turn off, and a server of your own can't suspend you. Many people post to both and keep Mastodon as the one that lasts.

### Mastodon vs Bluesky

Bluesky feels like one site. You sign up, everyone is there, and custom feeds are a real strength. Most people on it use servers run by one company. Mastodon has been spread over thousands of independent servers for years, with moderation in the hands of each. Pick Bluesky for the easy start. Pick Mastodon to run the whole place yourself, community and rules included.

### Mastodon vs Threads

Threads is Meta's app, and most people join it with their Instagram account. It can share posts with the fediverse if a person turns that on, so people on your server can follow some Threads accounts. You get the conversation without the Meta account.

### Mastodon vs Discord

Discord is for chat inside a closed group. Mastodon is for posts that anyone can read, link to and answer months later. Plenty of communities use both. If you want live video that people can follow from Mastodon, Owncast does that, and Fly.io has a template for it too.

## Managed Mastodon or self-hosting

Several companies run Mastodon for you. Masto.host has plans for one person up to a few thousand, and the Mastodon team hosts large organizations. They do the updates and the backups, and for one person a small plan can cost less than a full server of your own.

Self-hosting gives you everything else: the database, the command-line tools, any setting, any region, and no limit on accounts or jobs in a plan. You look after updates, backups and moderation. If you want to change how Mastodon works, or keep a community's data in your own hands, this is the way.

## Hosting Mastodon on Fly.io

Mastodon has a name for being hard to install, because it is five things that must find each other. This template connects them for you. One Machine runs the web app, the job worker and the live updates from the official images, with nginx in front to put them at one address. Managed Postgres holds accounts and posts, Upstash Redis holds the queue, and a disk that grows as you need it holds photos and videos.

The encryption keys are made for your server alone at launch, and sign-up starts closed, so nobody walks in before you're ready.

## Why run Mastodon on Fly.io

- **Posts move right away.** A new post shows up on a follower's open screen at once, and reaches people on other servers in seconds.
- **Always on.** Other servers deliver to yours all day and all night, and the Machine is there to answer.
- **The database has daily backups.** Managed Postgres makes them for you, and the media disk gets a snapshot each day.
- **HTTPS from the first minute.** The fediverse needs it, and Fly.io makes and renews the certificate.
- **Room to grow.** Change one line to add memory, and another to run more jobs at once, when your community takes off.

## After you deploy

1. Choose your address first. The part of a handle after the second `@` stays for good, so connect your own domain before you make an account.
2. Run the command that makes your owner account. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer, and it prints your password once.
3. Sign in, name your server, and write its rules and a short description.
4. Search for a few people by their full handle and follow them. That is how a new server meets the network.
5. Add a mail server before you open sign-up, and make the push keys so phones get notifications.

The deploy notes below have each command.

## Questions

### Is Mastodon free?

Yes. It is open source under the AGPL-3.0 license, with no paid edition and no charge per person. You pay for the hosting only.

### How much does it cost to self-host Mastodon?

{cost} The price covers the Machine, Managed Postgres, Upstash Redis and the disk. It doesn't rise with each person who joins. The disk grows with your media, and a setting that clears old media from other servers keeps it small. A mail service is separate, and many have a free tier.

### Can I run a Mastodon server just for myself?

Yes, and many people do. Keep sign-up closed, follow whoever you like on any server, and they can follow you back. Your address becomes your identity, like email on your own domain.

### Can I move my account to my own server?

Yes. Mastodon can point your old account to the new one, and your followers move over by themselves. You can export the list of people you follow and import it here. Old posts stay on the old server.

### Do the Mastodon phone apps work?

Yes. The official apps for iPhone and Android, and others such as Ivory and Tusky, ask for your server's address when you sign in. Notifications need a pair of push keys, which take two commands to make.

### Do I need a mail server?

Not for yourself. For other people, yes. Mastodon sends each new person a link to confirm their address, and password resets go by email too. Any SMTP service works, and four settings connect it.

### Can I use my own domain?

Yes, but do it first. Add the domain in Fly.io, put it in one setting, and deploy again before you make the first account. Mastodon can't change it later.

### What are the alternatives to Mastodon?

GoToSocial, for a very light server for a few people. Pixelfed, for photos. Misskey, for a busier and more playful style. Lemmy, for link sharing and long threads. All of them talk to Mastodon, so you can follow people across them.

## Deploy Mastodon on Fly.io

Choose Deploy, pick the region nearest your people and a name you'd like to see in everyone's handle. A few minutes later, make your account, write your first post, and tell your friends where to find you.

## Links

- [Mastodon website](https://joinmastodon.org)
- [Mastodon source code](https://github.com/mastodon/mastodon)
- [Mastodon documentation](https://docs.joinmastodon.org)
- [Apps for Mastodon](https://joinmastodon.org/apps)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)
