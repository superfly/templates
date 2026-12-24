Write the thought down before it's gone. Memos is a free, open source app for quick notes that land on a timeline, like a private feed only you can post to: a self-hosted alternative to Google Keep and to messages you send yourself. There's no title to invent and no folder to choose. People use it as a journal, a work log or a tiny blog, and pick it because it opens fast, speaks Markdown and keeps the notes on their own server.

This template gives you Memos at an address of your own, with HTTPS, ready for the first note a few minutes from now.

## What you can do with Memos

- **Catch ideas on the go.** Open it on your phone, type one line and save.
- **Keep a journal.** Look back on a calendar and see what you were doing last March.
- **Log your work.** Write what you finished each day, and the weekly report writes itself.
- **Sort later.** Add a tag such as `#books` anywhere in the text, and find all of them with one tap.
- **Share one note.** Make it public, or send a link that stops working after a while.
- **Connect other tools.** Send notes in from a script through the API, or let an AI assistant read and add them.

## Memos compared with other tools

### Memos vs Google Keep

Google Keep is free, has phone apps and reminders, and your notes are in your Google account. Memos has Markdown, a timeline and public pages, and the notes are on your own server. Pick Keep for shopping lists and reminders. Pick Memos for thoughts that you want to keep for years.

### Memos vs Notion

Notion can do nearly everything, and that is why a quick thought gets lost while you look for the right page. Memos has one box at the top. Pick Notion for projects and shared documents. Pick Memos for the notes you would otherwise not write.

### Memos vs Obsidian

Obsidian is for building a web of long notes, saved as files on your devices. Memos is for short ones, and opens in any browser with no sync to set up. Pick Obsidian to develop ideas. Pick Memos to catch them. Plenty of people use both.

### Memos vs Trilium Notes

Trilium Notes, which has a Fly.io template too, is a deep tree for a large knowledge base. Memos is a stream. Pick Trilium if you like to file things. Pick Memos if you like to search.

## Hosting Memos on Fly.io

Memos is one small program with a small database in a single file, so it needs very little. What it does need is an address that works from your phone, HTTPS, and a disk that isn't wiped with each update. This template sets those up, with nothing to fill in.

Memos runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for notes and photos. If the notes are for you alone, you can choose a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Only the admins of your Fly.io organization can open a Sprite's address, so pick the Machine for public notes and the web clipper.

## Why run Memos on Fly.io

- **Ready when the idea is.** The Machine doesn't sleep, so the page opens at once.
- **Tiny app, tiny server.** Memos runs well on the smallest Machine that Fly.io has.
- **Your journal isn't on somebody's ad network.** The notes are on an encrypted disk that belongs to your app.
- **Public notes stay up.** A link that you send today still opens next year.
- **Close to you.** Pick a region nearby, and saving a note feels instant.

## After you deploy

1. Open the app right away and create your admin account.
2. Turn off sign-up in the settings, unless you want others to join.
3. Add the page to your phone's home screen.
4. Write something. One line is enough.

The deploy notes below cover sign-up, public notes, updates, backups and your own domain.

## Questions

### Is Memos free?

Yes. It is open source under the MIT license, with no paid edition and no limit on notes. Fly.io bills the server.

### How much does it cost to self-host Memos?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Memos?

Google Keep and Apple Notes, for free apps from big companies. Joplin and Obsidian, for longer notes on your devices. Trilium Notes and SiYuan, for a full knowledge base on your own server, and both have a Fly.io template.

### Is there a Memos app for the phone?

The web page works well on a phone and can sit on the home screen like an app. There are also phone apps made by other people that connect to your server.

### Are my Memos notes private?

Each new note is private until you change it. Other people with an account on your server can't read a private note, but an admin can. On your own server, that admin is you.

### Can I share Memos with my family?

Yes. Create an account for each person, and choose for each note whether it is private, for members or public. A shared timeline of small notes works well for a couple or a family.

### Can I get my notes out of Memos?

Yes. You can export your notes as Markdown files in a ZIP, along with the pictures. The deploy notes show where.

### Can I use Memos as a blog?

Yes, for short posts. Public notes appear on a page that anyone can open without an account. For long articles, newsletters and paid members, look at Ghost, which has a Fly.io template too.

## Deploy Memos on Fly.io

Choose Deploy, pick a name and a region near you, and wait a minute or two. Then create your account, and write down whatever you were trying not to forget.

## Links

- [Memos website](https://usememos.com)
- [Memos docs](https://usememos.com/docs)
- [Memos web clipper](https://usememos.com/web-clipper)
- [Memos source on GitHub](https://github.com/usememos/memos)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Sprites](https://docs.fly.io/sprites)
