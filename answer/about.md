Stop answering the same question twice. [Apache Answer](https://answer.apache.org) is a free, open source question and answer site that you host yourself, and a self-hosted alternative to Stack Overflow for Teams. People ask, others answer and vote, and the asker marks the answer that worked. The next person finds it with a search instead of asking in chat. Use it as a public help site for your product, or as a private knowledge base for your company, with no charge per user.

This template runs Apache Answer on Fly.io with a disk for its data and an HTTPS address. You type your email and a password when you deploy, and the site is ready to use.

## What you can do with Apache Answer

- **Turn support questions into a public site.** Each question and its accepted answer get a page of their own that search engines can read, so customers find help before they write to you.
- **Build a private knowledge base.** Turn on "Login required", and only signed-in people can read. New hires search it instead of asking around.
- **Let good answers rise.** Votes put the useful answer first, and tags keep topics together.
- **Share the work with regulars.** People earn reputation from votes, and reputation unlocks rights such as editing.
- **Give your AI tools real answers.** The built-in MCP server lets an assistant search your questions and answers with an API key that you make.
- **Add an assistant to the site.** Connect your own key from OpenAI, Anthropic or Google, and it answers from your site's posts.

## Apache Answer compared with other tools

### Apache Answer vs Stack Overflow for Teams

Stack Overflow's private product, now called Stack Internal, is a hosted service with integrations for Slack and Microsoft Teams, and support for large companies. Its free plan stops at three people, and bigger teams talk to sales. Apache Answer gives you the same way of working, with questions, votes, accepted answers and reputation, on a server small enough to fit in Fly.io's Free plan. Pick Stack Internal for a large company that wants a vendor and ready-made integrations. Pick Apache Answer to add everyone you like at no cost per person.

### Apache Answer vs Discourse

Discourse is a full forum: long discussions, categories, chat and a large choice of plugins. It's a strong home for a community that wants to talk. Apache Answer does one job, a question with a clear answer at the top, and it needs a much smaller server. Pick Discourse for conversation. Pick Apache Answer for a help site where people arrive with a problem and leave with a fix.

### Apache Answer vs a Discord or Slack channel

A chat channel is quick, and the answer is gone from view a day later. Search engines can't read it, and the same question comes back next week. Apache Answer keeps each answer on a page with a link you can share. Keep chat for quick talk, and post the questions that come up twice.

## Hosting Apache Answer on Fly.io

Apache Answer is one Go program that keeps its settings, uploads and SQLite database in one data folder. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. Your admin account is made during the deploy with the email and password you typed, so there is no setup page for a stranger to find first. The setup suits a team or a small community.

## Why run Apache Answer on Fly.io

- **A quiet site costs only its storage.** The Machine stops when nobody visits and starts again on the next visit. A stopped Machine isn't billed for CPU or memory.
- **Safe from the first minute.** The site is installed and locked with your password before it goes online.
- **A public address with HTTPS.** Share links to answers as soon as the deploy ends, and add your own domain later.
- **Your team's knowledge stays yours.** Accounts, posts and uploads are on one Volume, encrypted at rest, with a snapshot every day that Fly.io keeps for 5 days.

## After you deploy

1. Sign in with your admin email and password, then give the site a name and a logo.
2. Choose who can read and who can join. At first, anyone can.
3. Add a mail server under Admin > Advanced > SMTP. New members confirm their email address before they can post, so they need that message.
4. Post the first five questions that people always ask, and answer them yourself. A site with answers in it gets used.

The deploy notes below cover updates, backups and a lost password.

## Questions

### Is Apache Answer free?

Yes. It's an Apache Software Foundation project under the Apache License 2.0, with no paid edition and no limit on users. On Fly.io you pay only for the server and its disk. Apache, Apache Answer and the Apache Answer logo are either registered trademarks or trademarks of the [Apache Software Foundation](https://www.apache.org) in the United States and/or other countries.

### How much does it cost to self-host Apache Answer?

{cost} The software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Apache Answer?

Stack Internal, if you want a hosted service with support. Discourse, if you want a full forum. A wiki such as Outline or DokuWiki, if a few people write and everyone else reads.

### Can I make it private?

Yes. Turn on "Login required" under Admin > Advanced > Security, and turn off new registrations under Admin > Advanced > Login. Then add each person yourself.

### Can people join without email set up?

Yes. Add them under Admin > Community > Users, and they can post at once. To let anyone who signs up post without a check, turn off "Require email verification".

### Can people sign in with Google or GitHub?

A general OAuth2 plugin is included, for a sign-in provider that you set up. The ready-made Google, GitHub and LDAP plugins need an image that you build with them.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, then change Site URL under Admin > Advanced > General.

## Deploy Apache Answer on Fly.io

Choose Deploy, enter your email and a password, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you sign in and post the question that everyone keeps asking.

## Links

- [Apache Answer website](https://answer.apache.org)
- [Apache Answer source on GitHub](https://github.com/apache/answer)
- [Apache Answer docs](https://answer.apache.org/docs)
- [Apache Answer plugins](https://answer.apache.org/plugins)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
