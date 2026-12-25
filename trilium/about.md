Keep everything you know in one place, and find it again years later. Trilium Notes is a free, open source app for a personal knowledge base: a self-hosted alternative to Evernote, Microsoft OneNote and Obsidian. Your notes grow as a tree, as deep as you like, and one note can sit in several branches at once. People with thousands of notes pick it, because it stays quick and orderly when other apps turn into a pile, and because sync between their computers is free.

This template gives you a Trilium server with HTTPS that your browser, your phone and the desktop app can all use.

## What you can do with Trilium Notes

- **Build your own encyclopedia.** Put a recipe under Cooking and under Birthday parties without making a copy.
- **Write more than text.** Add code, spreadsheets, diagrams, drawings and mind maps to the same tree.
- **Work offline, sync later.** Use the desktop or Android app on a train, and let it catch up with your server at home.
- **Save the web.** Clip an article from Chrome or Firefox straight into your notes.
- **Lock what is private.** Encrypt single notes with your password, such as medical papers or a diary.
- **Publish a branch.** Share part of your tree as read-only web pages, with no extra tool.

## Trilium Notes compared with other tools

### Trilium Notes vs Obsidian

Obsidian keeps Markdown files on your devices, has a very large choice of plugins and good phone apps. Its sync between devices is a paid add-on. Trilium has its own free sync server and opens in any browser, and keeps notes in a database. Pick Obsidian if plain files matter to you. Pick Trilium if you want sync without a subscription and a strict tree.

### Trilium Notes vs Evernote

Evernote is easy, polished and hosted for you, and its free plan has become small. Trilium has no limit on notes or devices, and can import what you have in Evernote. Pick Evernote if you want an app with support and nothing to run. Pick Trilium if you want to stop paying for your own notes.

### Trilium Notes vs Notion

Notion is for teams, with shared pages and databases in its cloud. Trilium is for one person and works without a connection. Pick Notion to work with others. Pick Trilium for a private library that is only yours.

### Trilium Notes vs SiYuan

SiYuan, which has a Fly.io template too, treats each paragraph as a block to link and reuse, and has flashcards. Trilium thinks in whole notes and branches, and its desktop app syncs with your server for free. Pick SiYuan for studying and linked thoughts. Pick Trilium for a large, sorted archive.

## Hosting Trilium Notes on Fly.io

The desktop app works alone. The server is what makes it good: it holds the copy that all your devices sync with, and it shows your notes in any browser. For that it has to be online when your laptop is, with HTTPS in front of it. This template takes care of both.

Trilium runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your notes. If you only want notes in a browser, you can choose a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Only the admins of your Fly.io organization can open a Sprite's address, so the desktop app and the web clipper need the Machine.

## Why run Trilium Notes on Fly.io

- **Sync that is always there.** Your work computer and your laptop both sync with the Machine, even when the other is switched off.
- **Private notes, twice protected.** Trilium encrypts the notes you mark, and the Volume under all of them is encrypted too.
- **Free of the home network.** There's no router to open and no old computer humming in a closet.
- **A snapshot every day.** Trilium also makes backups of its own, so there are two ways back from a mistake.
- **Small and steady.** One small Machine is enough for a big collection.

## After you deploy

1. Open the app right away and set a long password.
2. Choose an empty tree or the demo notes, which show what Trilium can do.
3. Connect the desktop app under its Sync options.
4. Turn on two-factor sign-in.

The deploy notes below cover sync with notes you already have, updates, backups and a lost password.

## Questions

### Is Trilium Notes free?

Yes. It is open source under the AGPL-3.0 license, with no paid edition, and sync is included. Fly.io bills the server.

### How much does it cost to self-host Trilium Notes?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Trilium Notes?

Obsidian, Joplin and Evernote, for notes with apps on every phone. Notion, for teams. SiYuan and Memos, for other note apps in the browser, and both have a Fly.io template.

### Is this the original Trilium or TriliumNext?

It is TriliumNext, the community project that took over when the original stopped getting new features. It now carries the name Trilium Notes, and it is updated often.

### Can I import my notes from Evernote or OneNote?

Yes. Trilium imports from Evernote, OneNote, Notion, Obsidian, Google Keep and Markdown files. Start with one notebook to see how it looks, then bring in the rest.

### Can I use Trilium on my phone?

Yes. Android has an official app that keeps a full copy of your notes, works offline and syncs with your server. On an iPhone, open your server in the browser and add it to the home screen. It has a layout for small screens.

### Can several people use one Trilium?

No. It has one user and one password by design. Give each person a server of their own, or look at Outline for a shared wiki, which has a Fly.io template.

### Is my data safe in Trilium?

Your notes are on an encrypted disk that you control, behind a password and HTTPS. Use a long password, turn on two-factor sign-in, and download one of Trilium's backups now and then.

## Deploy Trilium Notes on Fly.io

Choose Deploy and pick a region near you. There is nothing to fill in. Open the address, set your password, and plant the first branch of the tree.

## Links

- [Trilium website](https://triliumnotes.org)
- [Trilium docs](https://docs.triliumnotes.org)
- [Set up sync](https://docs.triliumnotes.org/user-guide/setup/synchronization)
- [Trilium source on GitHub](https://github.com/TriliumNext/Trilium)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Sprites](https://docs.fly.io/sprites)
