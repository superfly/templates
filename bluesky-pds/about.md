Keep your Bluesky account on a server that belongs to you. [Bluesky PDS](https://atproto.com) is the official, open source Personal Data Server: the place where a Bluesky account's posts, pictures, follows and keys are stored. You still open the same Bluesky app, follow the same people and show up in the same feeds. People pick it because the account is then theirs: the data is on a disk they control, and the name on it is their own domain.

This template runs a PDS on Fly.io, with a disk for your data and an HTTPS address. Bring a domain name of your own. Your handle needs one.

## What you can do with a Bluesky PDS

- **Own your posts.** The original of every post, picture and like is on your disk, and you can copy it whenever you want.
- **Use the Bluesky app as you do today.** Sign in on the web, iPhone or Android, with your server as the hosting provider.
- **Be your own domain.** Post as `you.com` in place of a name under bsky.social, so readers know that it's really you.
- **Host your family, club or newsroom.** Create invite codes and give each person an account on a server you run.
- **Sign in to more than Bluesky.** The same account works in other apps on the AT Protocol, the open network under Bluesky.
- **Build on it.** Test a bot, a feed or your own AT Protocol app against a server you can look inside.

## Bluesky PDS compared with other tools

### Your own PDS vs an account on bsky.social

An account on Bluesky's servers is free and takes a minute, and Bluesky looks after it. Your own server costs a little each month, and you do the updates and the backups. What you get is control: the original of your data sits on your disk, and you decide where your account lives. Stay on bsky.social if you only want to post. Run a PDS if the account matters to you or your organization.

### Your own PDS vs only a custom domain

You don't need a server to post as `you.com`. Bluesky lets every account use a domain as its handle, with one DNS record. That changes the name, and the data stays where it was. Set a domain if the name is all you want. Run a PDS to hold the data too.

### Bluesky PDS vs a Mastodon server

A Mastodon server is a whole community: it builds the timelines, stores posts from other servers, and needs a database, a cache and background workers. A PDS only keeps its own accounts, and Bluesky's network does the feeds and the search, so it stays small. Moving differs too. A Mastodon move brings your followers and leaves your posts behind. A Bluesky move brings both. Pick Mastodon to run a community with its own rules. Pick a PDS to own your place in a larger one.

## Hosting a Bluesky PDS on Fly.io

Bluesky's own installer wants a rented server that you set up and patch yourself. This template puts the same official software on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the accounts, the posts and the pictures. Fly.io handles the certificate and the HTTPS address, and the deploy creates the server's keys for you.

Two things happen on your side. You make the first invite code with [flyctl](https://docs.fly.io/flyctl/install), Fly.io's command line tool, and the deploy's steps show the command ready to paste. Then you point your handle at your domain, because a name under `fly.dev` shows as Invalid Handle on Bluesky.

## Why run a Bluesky PDS on Fly.io

- **The network can always reach you.** The Machine stays on, so Bluesky picks up each new post and your pictures load for everyone.
- **No server to look after.** There is no Linux to patch, no web server to set up and no certificate to renew.
- **Strangers stay out.** Sign-up needs an invite code, and the sign-in limits count each visitor separately behind Fly.io's proxy.
- **Your keys and data are protected.** The keys are Fly.io secrets, the Volume is encrypted at rest, and Fly.io takes a snapshot every day.
- **Room for more pictures.** Make the Volume larger when you need to, without moving an account.

## After you deploy

1. Create an invite code with the command from the deploy's steps.
2. In Bluesky, choose Create account, set the hosting provider to Custom, and enter your server's address and the code.
3. Change your handle to your own domain in Bluesky's settings.
4. Save the server's identity key in your password manager, then write your first post.

The deploy notes below have the command for the key, and they cover email, updates and backups.

## Questions

### Is Bluesky PDS free?

Yes. Bluesky publishes it as open source software under the MIT and Apache 2.0 licenses, and connecting your server to the network costs nothing. You pay Fly.io for the server.

### How much does it cost to self-host Bluesky?

{cost} The software costs nothing, so the cost is one Machine and a Volume for your posts and pictures. The domain for your handle comes from a registrar and isn't included.

### Do I need my own domain?

Yes, for your handle. The server runs fine on its `fly.dev` address, but Bluesky can't check a handle under it and shows Invalid Handle. Any domain you own works, with one DNS record for each handle, so a family can share one: `ana.example.com`, `ben.example.com`. You can keep using the domain for your website.

### Can people on bsky.social see and follow me?

Yes, that is what the server is for. It announces itself to Bluesky's network, and your posts then appear next to everyone else's. You follow, reply and get replies as before.

### Can I move my existing Bluesky account to it?

It's possible, with your posts and followers, and it carries a real risk. Bluesky warns that a mistake during the move can lock you out for good. Start with a new account, read the official migration guide, and move the account you care about later.

### What happens if my server goes down?

Your posts stay visible for a while, because other servers keep copies, but you can't post or sign in until it's back. Keep a backup and your identity key somewhere else, and you can bring the account back on another server.

### How many people can use one server?

Bluesky's guide sizes a small server like this one for up to 20 people. Make the Machine and the Volume larger for more.

### What are the alternatives to Bluesky PDS?

Tranquil PDS and Cocoon, two servers from the community that do the same job. A bsky.social account, if you don't want to run anything. Mastodon, for a community on a different network.

## Deploy a Bluesky PDS on Fly.io

Choose Deploy, pick a name you like and a region, and Fly.io creates the Machine, the Volume, the keys and the HTTPS address. Choose the name with care, because your accounts will point to it. Then create your invite code and claim your place on Bluesky.

## Links

- [Bluesky PDS website](https://atproto.com)
- [Bluesky PDS source on GitHub](https://github.com/bluesky-social/pds)
- [Self-hosting on the AT Protocol](https://atproto.com/guides/self-hosting)
- [How to use your domain as your Bluesky handle](https://bsky.social/about/blog/4-28-2023-domain-handle-tutorial)
- [How to move an account](https://atproto.com/guides/account-migration)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
