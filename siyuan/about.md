Build a second brain that you own, and open it from any browser. SiYuan is a free, open source note app where every paragraph can be linked, reused and searched: a self-hosted alternative to Notion and Obsidian. It puts the databases that people know from Notion and the linked notes that they know from Obsidian in one place. People pick it because the notes are theirs, there's no subscription, and flashcards and daily notes are built in.

This template puts your SiYuan on a server of its own with HTTPS and an access code, so the same notes are there on every computer.

## What you can do with SiYuan

- **Connect your ideas.** Link to a single paragraph in another note, and see every place that mentions it.
- **Reuse instead of copy.** Show the same block in several notes, and change it once.
- **Track things in a database.** Keep a reading list or a project, and look at it as a table, a board, a calendar or a gallery.
- **Remember what you read.** Turn a note into flashcards, and review them on a schedule that adapts to you.
- **Start each day clean.** Open a daily note from your own template, and write.
- **Bring in AI on your terms.** Let an AI assistant search your notes through MCP, if you turn it on.

## SiYuan compared with other tools

### SiYuan vs Notion

Notion is made for teams: people edit together, and the pages live in Notion's cloud. SiYuan is made for one person, and the pages live on your server. Pick Notion to share a workspace with colleagues. Pick SiYuan for your own knowledge, with databases and no monthly bill to a notes company.

### SiYuan vs Obsidian

Obsidian keeps notes as Markdown files on each device and has a huge choice of plugins. It is an app that you install, and its own sync service is a paid add-on. SiYuan opens in a browser from your own server, and has databases and flashcards built in. Pick Obsidian if you want plain files and phone apps. Pick SiYuan if you want your notes on any computer with nothing to install.

### SiYuan vs Trilium Notes

Trilium Notes, which has a Fly.io template too, sorts notes in a deep tree, and its free server syncs with a desktop app that works offline. SiYuan is stronger at links between blocks, databases and flashcards. Pick Trilium for a big, orderly archive and offline work. Pick SiYuan if you study, or think in connections.

### SiYuan vs Logseq

Logseq is an outliner: everything is a bullet point in a daily journal. SiYuan writes like a normal document and still treats each paragraph as a block. Pick Logseq if you love outlines. Pick SiYuan if you write longer notes.

## SiYuan Cloud or self-hosting

SiYuan's makers sell sync and backup between devices, either to their own cloud or to storage that you have ([pricing](https://b3log.org/siyuan/en/pricing.html)). That suits people who use the desktop and phone apps and work offline. When you host SiYuan yourself, there is one copy of your notes and every browser opens it, so there is nothing to sync and nothing to buy. Running it yourself usually means a server, a disk, HTTPS and an access code. This template sets them up.

## Hosting SiYuan on Fly.io

SiYuan keeps your whole workspace in one folder: notes, pictures, history and settings. It has no user accounts, so the access code is what stands between your notes and the internet, and it has to be a good one. This template generates a strong code for you, or takes your own.

SiYuan runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the workspace. HTTPS is set up before you type the first word.

## Why run SiYuan on Fly.io

- **One workspace, every computer.** Start a note at home and finish it at work, in the same place.
- **Nothing to install at the office.** A browser is enough, even on a computer where you can't add programs.
- **An encrypted disk under your notes.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Always awake.** The Machine stays on, so your notes open without a wait.
- **Your region, your choice.** Keep your notes in the part of the world where you want them.

## After you deploy

1. Save the access code from the launch, open the app and enter it.
2. Create a notebook and write your first daily note.
3. Import Markdown notes that you already have.
4. Set your time zone, so that daily notes get the right date.

The deploy notes below cover the time zone, the access code, updates, backups and imports.

## Questions

### Is SiYuan free?

Yes. It is open source under the AGPL-3.0, and self-hosting it needs no SiYuan account. The makers charge for sync between devices and for their cloud, and you don't need either here. Fly.io bills the server.

### How much does it cost to self-host SiYuan?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to SiYuan?

Obsidian and Logseq, for notes on your own devices. Notion, for a hosted workspace with a team. Trilium Notes and Memos, for other note apps that you host yourself, and both have a Fly.io template.

### Can I import my notes from Obsidian or Notion?

Yes, as Markdown. Export or pack your notes in a ZIP together with their pictures, and import it into a notebook. Links and special blocks may need some tidying, so try a small part first.

### Does SiYuan work on a phone?

Yes, in the phone's browser at your own address. SiYuan's phone apps keep their own copy of notes and don't connect to your server.

### Can I use the SiYuan desktop app with my server?

Yes. The desktop app can connect to a remote server over HTTPS, as long as both have the same version. The browser has no such rule, so it is the easier way in.

### Can a team use one SiYuan?

It is made for one person. Everyone with the access code sees and changes everything, and two people can't edit together live. For a team, look at Outline or HedgeDoc, which have Fly.io templates too.

### Are my SiYuan notes safe?

They're on an encrypted disk with a daily snapshot, behind HTTPS and an access code. Export a copy now and then, so that you also have a copy in another place.

## Deploy SiYuan on Fly.io

Choose Deploy, set an access code or let the template make one, and pick a region. A few minutes later you open your own workspace and write the first note in it.

## Links

- [SiYuan website](https://b3log.org/siyuan/en/)
- [SiYuan pricing](https://b3log.org/siyuan/en/pricing.html)
- [SiYuan source on GitHub](https://github.com/siyuan-note/siyuan)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
