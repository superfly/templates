Write the plan and draw it in the same place. [AFFiNE](https://affine.pro) is a workspace where every page is a document and a whiteboard at once: a self-hosted alternative to Notion and Miro in one app. Type notes, add a table or a kanban board, then switch the same page to an endless canvas and connect the parts with arrows. People pick it because their notes and drawings stop living in two different subscriptions, and because it can run on a server of their own.

This template runs AFFiNE on Fly.io with its own Postgres database, an encrypted disk for uploads and an HTTPS address. You open the page, create your account, and your workspace is ready for your other devices and your team.

## What you can do with AFFiNE

- **Turn meeting notes into a plan on a canvas.** Switch the page to the whiteboard view, and the text you just wrote is there as blocks that you can move, group and link.
- **Run a project from one page.** Put the brief, a kanban board and the sketches together, so nobody asks which tool has the latest version.
- **Think in mind maps.** Start with one idea, branch it out on the canvas, and write the details in a document beside it.
- **Keep a daily journal.** Journals give each day its own page, linked to the projects and people that you mention.
- **Publish a page to the web.** Share one document with a link, such as a guide for new customers, and keep the rest of the workspace private.
- **Work without a connection.** AFFiNE keeps a copy on your device, so you can write on a plane and sync when you land.

## AFFiNE compared with other tools

AFFiNE sits between note apps and whiteboards, so the right choice depends on which half you use most.

### AFFiNE vs Notion

Notion is the more complete product for documents and databases, with formulas, automations and a large library of templates. It is a hosted service, and its team plans charge for each member. AFFiNE has the pages, tables and boards most people use every day, and adds a real canvas to each one. Pick Notion if your team depends on advanced databases. Pick AFFiNE if you want to write and draw in one place, on your own server.

### AFFiNE vs Miro

Miro is a whiteboard for workshops, with voting, timers and hundreds of ready boards. Miro has documents too, but the board comes first, and it is a hosted service. In AFFiNE, the board and the document are two views of the same page. Pick Miro if you lead large live workshops. Pick AFFiNE if your drawings should end as something people can read.

### AFFiNE vs Obsidian

Obsidian is a private notebook of Markdown files on your computer, with plugins for nearly everything. Working on a page with other people isn't its main use. Pick Obsidian if you write alone and want plain files. Pick AFFiNE if you share a workspace, or want one page to be both the document and the canvas.

### AFFiNE vs AppFlowy

AppFlowy is an open source workspace that people compare with Notion, and it is strongest in documents and databases. Pick AppFlowy if you want something close to Notion's way of working. Pick AFFiNE if the whiteboard matters as much as the text.

## AFFiNE Cloud or self-hosting

AFFiNE Cloud is the makers' hosted version, with a small free plan and paid plans for more space and members. The makers also offer self-hosting free for up to 10 members in each workspace, with far more storage than the free cloud plan. Larger workspaces need a Team license, on your server too. See the [pricing page](https://affine.pro/pricing) for today's plans.

Running it yourself means a server, a Postgres database, a queue and an update step for the database at each new version. This template brings all four.

## Hosting AFFiNE on Fly.io

This template runs AFFiNE's official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the images and files that people upload. Pages, their history and accounts are in a Postgres database on Fly.io's Managed Postgres. The small queue and cache that AFFiNE needs run beside it on the same Machine, closed to everything outside. Before each new version starts, Fly.io runs AFFiNE's own setup script on a temporary Machine, so the database is ready when the app opens.

## Why run AFFiNE on Fly.io

- **Your devices always have something to sync with.** The Machine stays on, so the page you wrote offline goes up as soon as you are connected.
- **Upgrades check the database first.** If AFFiNE's setup step fails, the new version doesn't go live and the one you have keeps running.
- **Closed to strangers.** After you create the admin, visitors can't sign up, and only an admin adds accounts.
- **Private work on encrypted storage.** Your pages and uploads are encrypted at rest, and the key that protects sessions is generated for your app and kept in a vault.
- **Two kinds of daily copies.** Managed Postgres backs up your pages every day, and Fly.io takes a snapshot of the disk with your files.

## After you deploy

1. Open the app and create the admin account at once, because the first visitor gets it.
2. Open the workspace menu and choose Create workspace. The Demo Workspace you see first is saved only in your browser.
3. Add your team in the admin panel, then send them an invite link. AFFiNE holds links back on an account's first day, and the deploy notes show how to change that.
4. Install the desktop app and sign in to your own server from it.

The deploy notes below cover a limit on new accounts, email, updates, backups and your own domain.

## Questions

### Is AFFiNE free to self-host?

Yes, AFFiNE's makers offer it free for up to 10 members in each workspace. The editor and apps are open source under the MIT license. The server's code is public under AFFiNE's own license, so read it before you use AFFiNE in a company or need its paid Team features.

### How much does it cost to self-host AFFiNE?

{cost} The price covers the Machine, the disk for uploads and the Postgres database. It doesn't change with the number of pages or people, up to AFFiNE's own free limit.

### Is AFFiNE a good alternative to Notion?

For notes, documents, simple tables and boards, yes, and the canvas is something Notion doesn't have. If your work depends on Notion's formulas, automations or integrations, try AFFiNE with one project first.

### Can I import my notes from Notion?

Yes. AFFiNE imports Notion exports, Markdown and HTML files from its Import menu. Large databases with relations may need some repair afterwards.

### Does AFFiNE have desktop and phone apps?

Yes. There are apps for Windows, macOS, Linux, iOS and Android. In the desktop app, add your server's address and sign in with your account.

### Does AFFiNE's AI work when I host it myself?

It can, with a key from a model provider that you add in the admin panel. Until then the AI features stay off. When you use them, the text you select goes to that provider.

### Is my data safe on my own AFFiNE?

Pages are in Managed Postgres and files are on an encrypted disk, all in your own Fly.io organization. Sign-up is closed until you set up email, and shared links show only the page that you publish. Use a long admin password, and keep an export of your most important pages.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set AFFiNE's external address to the new domain so that shared links use it.

## Deploy AFFiNE on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the server, the disk, the database and the HTTPS address. A few minutes later you create your account, make a workspace, and start the page you will soon be drawing on.

## Links

- [AFFiNE website](https://affine.pro)
- [AFFiNE documentation](https://docs.affine.pro)
- [AFFiNE on GitHub](https://github.com/toeverything/AFFiNE)
- [AFFiNE plans](https://affine.pro/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
