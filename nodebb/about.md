Give your community a home that you own. [NodeBB](https://nodebb.org) is free, open source forum software that you host yourself, and an alternative to Discourse. It keeps what made the old forums good, with categories and long threads that people find years later, and adds what they expect today: live replies, chat and notifications. People pick it because a conversation moves as fast as it does in a chat app, and it's still there next year.

This template runs NodeBB on Fly.io with a managed database, a disk and an HTTPS address, so your first topic can go up today.

## What you can do with NodeBB

- **Talk live.** New replies and votes appear while you read, with no need to reload the page.
- **Chat in private.** Members message each other, or open a room for a small group.
- **Keep order.** Sort topics into categories and tags, and pin the ones that newcomers should read first.
- **Make it look like yours.** Change the theme, the logo and the colors, and drag widgets into place from the admin panel.
- **Add what's missing.** Choose from hundreds of plugins, for things like polls, calendars, and questions with a marked answer.
- **Share the work.** Appoint moderators for the whole forum or for one category, and reward good members with reputation and badges.
- **Reach the fediverse.** People on Mastodon and other ActivityPub servers can follow your categories and reply from there.
- **Speak their language.** The interface comes in dozens of languages, and each member picks their own.

## NodeBB compared with other tools

### NodeBB vs Discourse

Discourse is the best-known modern forum, with trust levels that let regular members help with moderation, and strong email features. It runs on Ruby, and it needs both Postgres and Redis. NodeBB runs on Node.js with one database, has chat built in, and feels closer to a classic forum, with its page of categories. Pick Discourse if your members live in their inbox, or if you want the community to moderate itself. Pick NodeBB if you want a lighter server and a forum in the classic shape.

### NodeBB vs Flarum

Flarum is a small, elegant forum in PHP that feels at home on ordinary web hosting. It keeps its core simple and leaves many features to extensions. NodeBB comes with more from the start, such as live updates, chat rooms and federation. Pick Flarum if you want the simplest forum and you know PHP. Pick NodeBB if you want an active community to feel live on day one.

### NodeBB vs Discord

Discord is where many communities begin, because everyone already has it. The trouble comes later: good answers scroll away, search engines can't see them, and the same question comes back each week. A NodeBB topic has its own address, turns up in search, and belongs to you. Pick Discord for voice and quick talk. Pick NodeBB for everything that's worth finding again. Many communities keep both.

### NodeBB vs Apache Answer

Apache Answer is a question and answer site, like a small Stack Overflow, where votes lift the best reply to the top. NodeBB is for conversation, where the order of the replies matters. Pick Answer for support questions with one right answer. Pick NodeBB for a community that also shares news, projects and jokes. Fly.io has a template for each.

## NodeBB's hosted plans or self-hosting

The people who make NodeBB also [host it](https://nodebb.org/pricing/), with backups and support, and those plans count page views. That's a good choice if nobody on your team wants to think about a server, and it pays for the project's work. The smallest plan has no custom domain or extra plugins. Host it yourself if you want both from the start, and your members' data in your own account, with no page views to count. This template makes that a short job.

## Hosting NodeBB on Fly.io

A forum needs a server, a database and a place for people's pictures, and all three have to outlive the next update. This template sets them up together. NodeBB runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the uploads and the list of plugins you add. Members, topics and chats go in Managed Postgres, a database that Fly.io runs and backs up for you.

## Why run NodeBB on Fly.io

- **Nobody gets there before you.** NodeBB normally shows its setup page to the first visitor. This template makes your admin account during the deploy, with a password generated for you.
- **Live updates just work.** NodeBB holds a connection open to each reader. Fly.io passes those connections through, so there's no proxy to configure.
- **Private messages stay private.** Chats and email addresses sit in a database that isn't on the public internet.
- **Trouble gets locked out, and only trouble.** NodeBB sees each visitor's real address, so it can block someone who guesses passwords or posts spam.
- **Your plugins come back.** NodeBB keeps the list of what you added on the Volume and installs it again when it restarts or updates.

## After you deploy

1. Save the admin password that the deploy shows, sign in as admin, and put your own email in your profile.
2. Decide who can join: everyone, people you approve, or people with an invitation.
3. Add your email provider, so that members can reset a password and get a digest.
4. Look in the post queue now and then, where the first posts of new members wait for you.
5. Rename the first categories, choose a theme, and write a welcome topic.

The deploy notes below cover your own domain, updates and backups.

## Questions

### Is NodeBB free?

Yes. NodeBB is open source under the GPL, with no limit on members, topics or staff. You pay Fly.io for the server and the database.

### How much does it cost to self-host NodeBB?

{cost} The software costs nothing, and there's no fee for each member.

### Is NodeBB a good Discourse alternative?

Yes, for a community that wants a classic forum with live replies and chat. You get categories, tags, moderation, reputation, plugins and themes. Discourse is stronger at email and at letting trusted members moderate.

### Does NodeBB need Redis or MongoDB?

Not here. NodeBB can use MongoDB, Redis or Postgres as its database, and this template gives it Postgres. Redis is only needed when a large forum spreads over several servers.

### Can I make the forum private?

Yes. Take away the guests' right to read, for the whole forum or for one category, and switch registration to invitations. A private category next to public ones works too, for staff or for paying members.

### How do I keep spam out?

NodeBB holds the first posts of new members until a moderator approves them, and you can relax that rule. It also comes with a spam plugin that checks posts with Akismet and new accounts with StopForumSpam: turn it on and add your keys. You can ban a member or an address at any time.

### Does NodeBB work with Mastodon?

Yes. NodeBB speaks ActivityPub, and it's on from the start, so people on Mastodon can follow a public category and reply to it. One switch turns it off if you'd rather keep to yourselves.

### What are the alternatives to NodeBB?

Discourse, for strong email and a community that moderates itself. Flarum, for a small forum in PHP. Apache Answer, for questions and answers. Discord, for voice and quick talk.

## Deploy NodeBB on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the Volume and the HTTPS address. Then sign in, name your first category, and invite the five people who always have something to say.

## Links

- [NodeBB website](https://nodebb.org)
- [NodeBB source on GitHub](https://github.com/NodeBB/NodeBB)
- [NodeBB documentation](https://docs.nodebb.org)
- [NodeBB community forum](https://community.nodebb.org)
- [Managed Postgres](https://docs.fly.io/mpg/overview)
