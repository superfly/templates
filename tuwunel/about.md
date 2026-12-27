Have a chat server of your own, where nobody else holds the keys. [Tuwunel](https://matrix-construct.github.io/tuwunel/) is a free, open source server for Matrix, the open chat network. Your family, team or community gets accounts at your address, talks in private messages that are encrypted from end to end, and can still reach people on any other Matrix server. It's a light alternative to Synapse for people who want to leave Discord, Slack or WhatsApp and keep control of their conversations.

This template runs Tuwunel on Fly.io with a disk for its data and an HTTPS address. A few minutes after you choose Deploy, you create your account in Element and invite the first person.

## What you can do with Tuwunel

- **Give your people a private place to talk.** Only someone with a token from you can sign up, so the server stays yours.
- **Use the app you like.** Chat in Element, or in any other Matrix app, on a phone, a computer or the web.
- **Keep messages between the people in them.** Private chats are encrypted end to end, so even the server's owner can't read them.
- **Reach the wider network.** Join public rooms and message friends on other Matrix servers, a bit like email between providers.
- **Connect the chats you can't leave yet.** Add a bridge, which you run separately, to bring in Discord, Telegram or Slack.

## Tuwunel compared with other tools

### Tuwunel vs Synapse

Synapse is the best-known Matrix server. New Matrix features arrive there first, and it can spread over many machines for thousands of users. It's written mostly in Python, wants a PostgreSQL database, and can need a lot of memory once people join big public rooms. Tuwunel is one program written in Rust with its database built in, so it runs well on a small server. Pick Synapse for a large organization. Pick Tuwunel for a family, a team or a community, on a server small enough to fit in Fly.io's Free plan.

### Tuwunel vs Discord

Discord is easy to join and has excellent voice channels. One company runs it, holds your messages and makes the rules. With Tuwunel, you choose who joins, which app people use, and whether your server talks to others. Pick Discord for gaming with voice. Pick Tuwunel for a group that wants private text chat and its own rules.

### Tuwunel vs Slack

Slack is made for companies, with threads, workflows and a long list of integrations. It's priced per person, and its free plan shows only the last 90 days of messages. Tuwunel has no seats and no cutoff, and it can talk to other organizations that use Matrix. Pick Slack if your work depends on its integrations. Pick Tuwunel for encrypted chat that you own. For plain team chat in the browser, look at Campfire, which Fly.io has a template for too.

## Hosting Tuwunel on Fly.io

A Matrix server usually means a database, a reverse proxy, certificates and a special port that other servers use to find it. This template needs none of that from you. It runs Tuwunel on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the built-in database and the files people share. The deploy sets the server's name, makes the sign-up token, and tells other Matrix servers to use the app's normal HTTPS address.

## Why run Tuwunel on Fly.io

- **Part of the Matrix network from the first deploy.** Other servers find yours over HTTPS, with no extra port and no certificate to renew.
- **Messages arrive while you sleep.** The Machine stays on, so other servers and your friends can always reach it.
- **Closed to strangers.** Nobody can sign up without the token that the deploy makes for you.
- **Your history is on your own disk.** The Volume is encrypted at rest. Fly.io takes a snapshot every day and keeps it for 5 days, and you can grow the Volume as people share more photos.

## After you deploy

1. Decide on the address first. It becomes part of every account, as in `@you:<app>.fly.dev`, and it can't change later. To use your own domain, follow the deploy notes before anyone signs up.
2. On a computer, open [Element](https://app.element.io/#/register) and choose Create account. Change the homeserver to your app's address, then enter the token that the deploy showed.
3. The first account is the admin. Sign in with it on your phone too.
4. Invite the next person. In the admin room, you can make a token that works only once.

The deploy notes below cover your own domain, updates, storage and lost passwords.

## Questions

### Is Tuwunel free?

Yes. It's open source under the Apache 2.0 license, with no paid edition and no limit on accounts. The government of Switzerland sponsors its development and uses it.

### How much does it cost to run a Matrix server?

{cost} The price covers one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Tuwunel?

Synapse, if you want the reference Matrix server. Continuwuity, another server with the same roots. An account on matrix.org, if you want to try Matrix without a server of your own.

### Can I move from Synapse?

Not with your data: Tuwunel can't import a Synapse server yet. You can start fresh and invite people again. A server that runs conduwuit or Conduit can move its database.

### Can the server's owner read messages?

Not in encrypted rooms, where only the members' apps can open them. The owner can see who is in a room and when messages are sent. In a room without encryption, the server stores the text.

### Does it do voice and video calls?

Not from this template alone. Element's newer calls need a separate LiveKit server beside it.

### Can I use my own domain?

Yes, if you set it before anyone signs up. Run `fly certs add <domain>`, point its DNS at the app, and follow the deploy notes to change the server's name.

### Can I cut my server off from other servers?

Yes. A setting in the deploy notes closes it to the rest of the Matrix network, for a group that talks only among itself. Decide early, because the project advises against turning that off later.

## Deploy Tuwunel on Fly.io

Choose Deploy, pick the name that will be part of everyone's address, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you're chatting on a server of your own.

## Links

- [Tuwunel docs](https://matrix-construct.github.io/tuwunel/)
- [Tuwunel source on GitHub](https://github.com/matrix-construct/tuwunel)
- [Backup and recovery](https://matrix-construct.github.io/tuwunel/backups.html)
- [Use a root domain in user IDs](https://matrix-construct.github.io/tuwunel/deploying/root-domain-delegation.html)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
