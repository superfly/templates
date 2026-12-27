Write a week of posts in one sitting, and let them go out on their own. [Postiz](https://postiz.com) is an open source social media scheduler that you host yourself, and a self-hosted alternative to Buffer, Hootsuite and Later. It puts more than 30 networks on one calendar, from LinkedIn, X and Instagram to Bluesky, Reddit and your blog. People pick it because there is no charge for each channel or each person, and every feature is in the free edition.

This template runs Postiz on Fly.io with its scheduler, its database and an HTTPS address, all set up for you. You make your account, connect a channel and plan the first post.

## What you can do with Postiz

- **Plan the whole month on one calendar.** Write a post, pick the channels and the time, and drag it to another day when plans change. You see every channel side by side, so nothing goes out twice.
- **Write once, fit each network.** Start with one text, then change it for each channel: short for X, longer for LinkedIn, with a picture for Instagram.
- **Get an OK before you publish.** Add colleagues, send a client the link to a draft, collect the comments, and publish it when everyone is happy.
- **Let your tools do the posting.** Postiz has an API, webhooks and a node for n8n, so a new blog article or product can post itself.
- **Ask an AI agent to schedule for you.** Postiz has an MCP server, so Claude, ChatGPT and other agents can write a post and put it on your calendar.
- **See what worked.** Views, likes and followers for your channels are in one place, for the networks that share them.

## Postiz compared with other tools

### Postiz vs Buffer

Buffer is simple, friendly and ready in a minute, with a free plan for a few channels. Its paid plans charge for each channel, so every new brand or network raises the bill. Postiz has no channel limit when you host it, and it reaches networks that many schedulers skip, such as Reddit, Discord and Lemmy. Pick Buffer if you have two or three channels and want no setup at all. Pick Postiz if you run many channels, or if you want your posts and access keys on your own server.

### Postiz vs Hootsuite

Hootsuite is made for large marketing departments, with an inbox for messages, social listening and deep reports. It charges for each user, and its plans are priced for bigger teams. Postiz covers planning, publishing, teamwork and basic numbers, and people are free to add. Pick Hootsuite if you answer hundreds of messages a day and need its reports. Pick Postiz if your job is to get good posts out on time.

### Postiz vs Mixpost

Mixpost is another scheduler that you can host yourself, built with PHP and Laravel. Its free Lite edition covers the essentials, and the full set of networks and team features comes with a paid license. Postiz has one edition with everything in it, and more networks. Pick Mixpost if you prefer a one-time license with a vendor behind it, or if you work with Laravel. Pick Postiz if you want every network and the team features for free.

## Postiz Cloud or self-hosting

Postiz's makers run Postiz Cloud, with a price that depends on channels, posts and AI use. Its big advantage is approval: LinkedIn, Meta, TikTok and the others have already accepted Postiz Cloud, so you connect a channel with two clicks. See [Postiz Cloud's pricing](https://postiz.com/pricing).

When you host Postiz yourself, you get the same features with no limit on channels, posts or people. In return, you make your own developer app at each big network, once, and some of them take days or weeks to approve it. Until TikTok approves yours, your posts there stay private. Bluesky, WordPress, Dev.to, Hashnode, Lemmy and Nostr need none of that: you connect them with your own login or token. Running Postiz also means a database, a Redis store, a workflow engine called Temporal, file storage and HTTPS. This template sets them up.

## Hosting Postiz on Fly.io

This template runs Postiz on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, your images and your videos. Temporal, the engine that starts each post at its time, runs in the same Machine, next to Postgres and a small Redis-compatible store. None of the three answers from outside. The launch makes the secrets and the HTTPS address, and gives Postiz the address that the networks need. There is nothing to type in. When you have a network's keys, you add them with one command.

## Why run Postiz on Fly.io

- **Posts leave on time, day and night.** The Machine never sleeps, so the post for Sunday at 7 AM goes out while you do sleep.
- **A restart doesn't cost you a post.** The schedule is on the disk. A post that comes due during an update goes out as soon as Postiz is back.
- **The price stays the same as you grow.** Ten channels or fifty, two people or twelve, it is one Machine.
- **Only you get in.** Sign-up closes after the first account, and you open it when you want to add somebody.
- **Your channels' access keys stay with you.** They are in your own database, encrypted with a key that only your app has, not in a service that thousands of accounts share.

## After you deploy

1. Open Postiz and create your account at once. The first person who signs up is the owner.
2. Choose Add Channel, and start with one that needs no keys, such as Bluesky or your WordPress blog.
3. Write a post, pick a time a few minutes away, and watch it go out.
4. Add the keys for LinkedIn, X, Instagram and the rest, one network at a time.

The deploy notes below cover the keys for each network, adding people, email, updates, backups and your own domain.

## Questions

### Is Postiz free?

Yes. Postiz is open source under the AGPL license, and the self-hosted edition has no limit on channels, posts or people. Fly.io bills the Machine and the Volume. If you post to X, X bills you for each post. The AI features use your own OpenAI account.

### How much does it cost to self-host Postiz?

{cost} The price covers one Machine that runs Postiz, its scheduler and its database, and a Volume for your files. It is the same for one channel and for fifty. The Volume's part grows with your files.

### What are the alternatives to Postiz?

Buffer, Hootsuite, Later and Metricool are hosted schedulers that charge by channel or by user. To host your own, Mixpost has a free edition with fewer networks. If you only want to send a new blog article to a few places, a workflow in n8n can do that, and Fly.io has a template for it.

### Which social networks work with Postiz?

X, LinkedIn, Instagram, Facebook, Threads, TikTok, YouTube, Pinterest, Reddit, Bluesky, Mastodon, Discord, Slack, Telegram, Google Business Profile and more than a dozen others, along with blogs on WordPress, Dev.to and Hashnode.

### Do I need API keys for each network?

For the big ones, yes. You make a developer app at LinkedIn, Meta, TikTok or X and give its two keys to Postiz. X charges for each post, and more for a post with a link. Bluesky, WordPress, Dev.to, Hashnode, Lemmy and Nostr work with your own login or token. Telegram needs only a bot, which takes a minute to make.

### Can my team or my clients use it?

Yes. For your team, open sign-up for a moment, send each person a link, and close it again. You choose who is an admin and who is a member. Everyone on the team sees every channel, so send a client the preview link of a draft instead. They can read it and comment without an account.

### Does Postiz work with n8n, Claude or ChatGPT?

Yes. Postiz has an API with a key of its own, a node for n8n, and an MCP server for AI agents. All of them are part of the self-hosted edition, and they work with your own address.

### Is my data safe?

Your posts and channels are on a Volume that is encrypted at rest, the access keys of your channels are encrypted again inside the database, and the database takes no connection from outside the Machine. Fly.io takes a snapshot each day and keeps it for five days, so download a copy of the database now and then.

## Deploy Postiz on Fly.io

Choose Deploy and pick a region. Fly.io creates the Machine, the database, the Volume and the HTTPS address. Open Postiz, make your account before anyone else does, connect a channel, and put your next post on the calendar.

## Links

- [Postiz website](https://postiz.com)
- [Postiz source on GitHub](https://github.com/gitroomhq/postiz-app)
- [Postiz docs](https://docs.postiz.com)
- [Postiz Cloud pricing](https://postiz.com/pricing)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
