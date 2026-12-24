Give your team one place where the answer is written down, and where people can find it. Outline is a fast, good-looking wiki that you can host yourself: an alternative to Notion and Atlassian's Confluence for handbooks, specs and support answers. People write together in real time, sort documents into collections, and search the lot in a second. Teams pick it because it does one job well, and because the self-hosted edition has no charge per person.

This template gives you Outline with its database, its Redis and its file storage already created and connected.

## What you can do with Outline

- **Stop answering the same question.** Write down how expenses work once, and send the link the next time someone asks.
- **Write together.** Edit a spec at the same time as a colleague, comment on a sentence, and mention someone to bring them in.
- **Welcome new people.** Collect the first week's reading in one place, with templates for the pages that every team needs.
- **Let AI read your docs.** Connect Anthropic's Claude, OpenAI's ChatGPT or Cursor through the built-in MCP server, and ask questions about what your team wrote.
- **Share outside the team.** Publish a help page or a whole collection at a public link, and set a date when it ends.
- **Bring your old pages.** Import Markdown files, Microsoft Word documents or a Notion workspace.

## Outline compared with other tools

### Outline vs Notion

Notion is documents, databases, calendars and AI agents in one tool, with a charge for each person on a paid plan. Outline is a wiki: fewer things to set up, a clean page and quick search. Pick Notion if you run projects and databases in it. Pick Outline if you mainly want documents that people can find, on a server that you control.

### Outline vs Confluence

Confluence fits companies that live in Jira, with deep permissions and hundreds of add-ons. Atlassian is also ending the version that companies host themselves, so its future is in Atlassian's cloud. Outline is lighter and quicker to learn. Pick Confluence if your work is tied to Jira. Pick Outline if you want to keep hosting your own wiki.

### Outline vs DokuWiki

DokuWiki, which has a Fly.io template too, keeps pages as plain text files and needs no database, so it costs very little to run. It has no live editing, and it looks its age. Pick DokuWiki for a handbook that a few people maintain. Pick Outline for a team that writes every day.

### Outline vs Google Docs

Google Docs is hard to beat for one document. It is less good when there are five hundred of them, because folders fill up and nobody knows which file is current. Pick Google Docs for drafts and files you send around. Pick Outline for knowledge that should stay findable.

## Outline cloud or self-hosting

Outline's makers run it for you on their cloud plans, with updates, support and guest accounts ([pricing](https://www.getoutline.com/pricing)). For a handful of people, that can be the cheaper way. Self-hosting gives you the Community Edition with no charge per person, your documents in your own database, and your own rules. It leaves out AI answers, guests and SAML sign-in, which need a paid license. Running it yourself usually means a server, PostgreSQL, Redis, file storage, HTTPS and secrets. This template sets them up.

## Hosting Outline on Fly.io

Outline is a pleasure to use and some work to install, because it needs four services that must find each other. This template creates them all in one go: a Managed Postgres database for the documents, a Redis database from Upstash, and a private Tigris bucket for images and files. Outline itself runs on one VM that stays on, which Fly.io calls a Machine, with no disk of its own.

The secret keys are generated for you, and HTTPS is on from the start. There is no sign-in provider to register first either: the first visitor creates the workspace and becomes its admin, and that should be you.

## Why run Outline on Fly.io

- **Four services, one launch.** You don't sign up for a database here and a bucket there, and you don't copy addresses between them.
- **A database that looks after itself.** Fly.io's Managed Postgres makes daily backups and handles the server under it.
- **Private wiring.** Outline reaches its database and Redis over a private network, not over the internet.
- **Ready for AI assistants.** They need to reach your wiki at a secure address, and the app has one from the first minute.
- **Flat cost.** Ten people or a hundred can read the same wiki, and the bill follows the servers and not the head count.

## After you deploy

1. Open the app at once and create your workspace, so you're the admin.
2. Add a passkey in your account settings. It is how you get back in.
3. Write a first document, or import some that you have.
4. Add a sign-in provider, such as Google Workspace or Slack, and invite your team.

The deploy notes below cover sign-in providers, updates, backups and your own domain.

## Questions

### Is Outline free?

The Community Edition is free to host for your own team, with no charge per person. Its license, the Business Source License, doesn't let you sell it to others as a document service. AI answers, guests and SAML need a paid license, and Fly.io bills the servers.

### How much does it cost to self-host Outline?

The software costs nothing, so the cost is the servers: here, one small Machine, a Managed Postgres database and a Redis database, billed by Fly.io. This page shows that monthly cost before you deploy. It stays the same when your team grows, which is where it beats a price per person.

### What are the alternatives to Outline?

Notion and Confluence, for hosted services. BookStack and Docmost, for other wikis that you host yourself. DokuWiki, for a wiki in plain files, and HedgeDoc, for shared Markdown notes: both have a Fly.io template.

### Can I move from Notion to Outline?

Yes. Outline has an importer for Notion that brings over your pages, after you connect a Notion app to your server. Try it on one part of your workspace first. Confluence imports need a paid license.

### How do people sign in to Outline?

Outline has no passwords. People use Google Workspace, Microsoft, Slack, Discord, any OpenID Connect provider, a link by email, or a passkey. You choose which ones to turn on.

### Is Outline secure?

Your documents are in your own database and your files in a private bucket. You decide who can join: limit it to your company's domain, or allow invited people only. Do that before you turn on a sign-in provider that anyone can use.

### Does Outline have a mobile app?

Outline works well in a phone's browser, and you can add it to the home screen. That is enough to look something up on the way to a meeting.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point the domain at the app and change the address in the settings, as the deploy notes explain. Do it early, because passkeys belong to one address.

## Deploy Outline on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the database, Redis, the bucket and the wiki. Then open the address, create your workspace, and write down the first answer that you're tired of giving.

## Links

- [Outline website](https://www.getoutline.com)
- [Outline user guide](https://docs.getoutline.com/s/guide)
- [Outline hosting docs](https://docs.getoutline.com/s/hosting)
- [Outline source on GitHub](https://github.com/outline/outline)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
