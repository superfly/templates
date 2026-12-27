Give your team one place to write things down, without a bill that grows with every person who reads it. [Docmost](https://docmost.com) is an open source wiki and documentation tool that you host yourself, and a popular alternative to Confluence and Notion for teams that want their knowledge on their own server. People edit the same page together, see each other's cursors, and draw diagrams right inside it. The community edition is free for as many people as you invite.

This template runs Docmost on Fly.io with its own Postgres database, Redis, file storage and an HTTPS address, so your first page is a few minutes away.

## What you can do with Docmost

- **Stop answering the same question twice.** Put the onboarding guide, the holiday policy and the deploy checklist in one wiki, and send a link.
- **Write together, live.** Two people fix the same runbook during an incident, and each sees the other's changes as they type.
- **Explain it with a picture.** Draw a system diagram with Draw.io, sketch a flow in Excalidraw, or type one in Mermaid, all without leaving the page.
- **Give each team its own space.** Engineering, sales and HR each get a space, with groups that decide who can read and who can write.
- **Undo a bad edit.** Page history keeps earlier versions, so last week's text is one click away.
- **Share a page with the world.** Turn on sharing for a page, and a customer can read it without an account.

## Docmost compared with other tools

People usually weigh Docmost against the hosted tools they pay for now, and against the other wikis they can run themselves.

### Docmost vs Confluence

Confluence is Atlassian's wiki, with deep ties to Jira, a large marketplace of add-ons and a price for each user. Docmost has the parts most teams use every day, spaces, permissions, comments, page history and diagrams, in a lighter editor, and its community edition has no price per user. Pick Confluence if your work lives in Jira and its add-ons. Pick Docmost if you want to open the wiki to the whole company without counting seats.

### Docmost vs Notion

Notion is a hosted workspace that mixes notes, databases, calendars and AI, and each paid seat adds to the bill. Docmost keeps to documentation: a clear page tree, spaces for teams, and an editor with slash commands that Notion users pick up at once. Pick Notion if you want databases and project tracking in the same tool. Pick Docmost if you want a wiki whose pages stay on a server you control.

### Docmost vs Outline

Outline is the other well-known wiki that teams host themselves, with a polished editor and a long list of integrations. It has no passwords: people sign in with a passkey, an email link or a provider such as Google or Slack. Docmost gives each person an account with an email address and a password, so a team can start before anyone sets up a provider, and its core is open source under the AGPL, where Outline uses a source-available license. Pick Outline if your team already signs in through one of those providers. Pick Docmost for plain accounts and an open source core. Fly.io has a template for each.

## Hosting Docmost on Fly.io

A Docmost server needs a Postgres database, Redis, a place for uploaded files, HTTPS and a secret key. This template sets up all five. It runs Docmost on one VM that stays on, which Fly.io calls a Machine, connected to a Postgres database on Fly.io's Managed Postgres and to Redis from Upstash, which carries live edits and background jobs. Images and attachments go to a private storage bucket from Tigris, so they don't depend on the Machine's disk. The launch generates the secret key and points Docmost at the app's HTTPS address. You choose a name and a region, and there is nothing else to configure.

## Why run Docmost on Fly.io

- **Live editing works from the first page.** Fly.io passes WebSocket connections straight through, so cursors and changes show up with no proxy to set up.
- **Your team's knowledge outlives the server.** Pages are in Managed Postgres and files are in a bucket, so replacing or resizing the Machine never touches them.
- **Internal pages stay internal.** Postgres is encrypted at rest and reached over your organization's private network, and Fly.io keeps Docmost's secret key and passwords encrypted in a vault.
- **Close to the people who write.** Pick the region your team works in, and each keystroke in a shared page has a short trip to make.
- **Room to grow.** When more people join, give the Machine more memory with one line in `fly.toml`, or move to a larger Postgres plan from the dashboard.

## After you deploy

1. Open the app and create your workspace right away. The first person to do it becomes the owner.
2. Make a space for each team, then write the first page. Type `/` to see what you can add.
3. Invite people under Settings > Members. Copy each invite link and send it yourself, or connect an email server first.
4. Bring in what you have: import Markdown, HTML or a Notion export.

The deploy notes below cover email, updates, backups and your own domain.

## Questions

### Is Docmost free?

Yes. The community edition is open source under the AGPL-3.0, with no limit on people, spaces or pages. Paid Business and Enterprise licenses add single sign-on, AI, page-level permissions, two-factor sign-in, API keys, and Confluence and Word import. On Fly.io you pay only for the server, the database and Redis.

### How much does it cost to self-host Docmost?

{cost} The community edition costs nothing, so the bill is the infrastructure: one small Machine, a Managed Postgres database, Redis and file storage. It stays the same when you invite another ten people.

### What are the alternatives to Docmost?

Confluence and Notion, if you would rather not run anything. Outline, if your team signs in through Google, Slack or another provider. BookStack and Wiki.js are two more wikis you can host yourself.

### Can I move from Notion or Confluence to Docmost?

From Notion, yes: export your workspace as a zip file and import it into a space. Markdown and HTML files work too. The Confluence importer is part of Docmost's paid Business edition, and you can add a license later without moving your data.

### Is Docmost hard to set up?

Not with this template. Fly.io creates the server, the database, Redis, the file storage and the HTTPS address, and you only create the workspace. Writing needs no training: the editor works like the ones people already know.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Docmost's `APP_URL` to the new address so that links and invites use it.

### Is my data safe?

Pages live in Managed Postgres, which is encrypted at rest and backed up every day, and files live in a private bucket that only Docmost can read. Nobody can open a page without an account unless you turn on sharing for it.

## Deploy Docmost on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, Redis, the file storage and the HTTPS address for you. A few minutes later you open Docmost, name your workspace and write the first page, on a server that is yours.

## Links

- [Docmost website](https://docmost.com)
- [Docmost source on GitHub](https://github.com/docmost/docmost)
- [Docmost docs](https://docmost.com/docs)
- [Docmost editions and pricing](https://docmost.com/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage on Fly.io](https://docs.fly.io/tigris)
