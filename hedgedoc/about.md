Write Markdown with your whole team at once, and see the finished page as you type. HedgeDoc is a free, open source editor for shared notes, slides and diagrams: a self-hosted alternative to HackMD, whose open source version it grew from. Developers and research groups pick it because the notes are plain Markdown, there is no charge per seat, and a page of notes becomes a slide deck with a few dashes.

This template gives you HedgeDoc with HTTPS, a database, image uploads and sign-up closed to strangers.

## What you can do with HedgeDoc

- **Write the spec together.** Everyone types in the same note, with the source on the left and the page on the right.
- **Present without a slide program.** Separate your points with `---`, choose slide mode, and give the talk from the browser.
- **Draw with text.** Describe a flow chart or a sequence diagram in Mermaid or Graphviz, and it appears in the note.
- **Write formulas.** LaTeX math renders in the page, so lecture notes and papers look right.
- **Publish a page.** Share a clean, read-only version of a note, and keep editing the original.
- **Go back.** Open an earlier revision when an edit went wrong.

## HedgeDoc compared with other tools

### HedgeDoc vs HackMD

HackMD is the hosted service, with comments, suggested edits and a link to GitHub. Its free plan limits how many people you invite and how much history you keep, and paid plans charge for each seat. HedgeDoc has no such limits and is yours to run. Pick HackMD if you want GitHub sync and comments with no server. Pick HedgeDoc if you want unlimited people and notes in a place you control.

### HedgeDoc vs Google Docs

Google Docs is a word processor for everyone. HedgeDoc is for people who like Markdown, code blocks and diagrams made from text. Pick Google Docs for letters and reports. Pick HedgeDoc for technical notes that may end up in a Git repository.

### HedgeDoc vs Etherpad

Etherpad, which has a Fly.io template too, needs no accounts and shows each author in a color. HedgeDoc has accounts, permissions for each note, and a rendered page. Pick Etherpad for quick notes with anyone. Pick HedgeDoc for a group that writes together often.

### HedgeDoc vs Notion

Notion is a place to run a whole team, with databases and tasks. HedgeDoc does notes and nothing else. Pick Notion if you want everything in one tool. Pick HedgeDoc if you want text that you can take anywhere.

## Hosting HedgeDoc on Fly.io

HedgeDoc has to know its own public address, how visitors reach it and where to keep images, and a mistake in any of those gives you a page with no styles. This template has the settings right from the first deploy. HedgeDoc runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the notes and images.

It also starts closed. Strangers can't register or create notes, and you add the people you want with one command.

## Why run HedgeDoc on Fly.io

- **Live editing works at once.** Fly.io passes WebSockets through, so there is no proxy to set up for real-time typing.
- **Quiet days are cheap.** The Machine stops when nobody has a note open, and starts on the next visit.
- **Your group stays your group.** Sign-up is off, so your server doesn't turn into a free notepad for the internet.
- **Near the people who type.** Choose a region close to your team, and cursors move without a delay.
- **One disk to look after.** Notes and images are together on an encrypted Volume, with a snapshot every day.

## After you deploy

1. Create your account with the command that the launch shows.
2. Sign in and start a note.
3. Look at the note's permission, at the top right, before you write something private.
4. Add your colleagues, and send them the link.

The deploy notes below cover adding people, private notes, updates, backups and your own domain.

## Questions

### Is HedgeDoc free?

Yes. It is open source under the AGPL-3.0 license, with no paid edition and no limit on people or notes. Fly.io bills the server.

### How much does it cost to self-host HedgeDoc?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to HedgeDoc?

HackMD, for the hosted version of the same idea. Etherpad, for plain text with no accounts, and Outline, for a team wiki: both have a Fly.io template. Google Docs, for people who don't write Markdown.

### Is HedgeDoc the same as CodiMD?

HedgeDoc is the new name of the community's CodiMD, which began as the open source edition of HackMD. If you used CodiMD a few years ago, you'll feel at home.

### Can I move my notes from HackMD to HedgeDoc?

Yes. The notes are Markdown on both sides, so download them from HackMD and import or paste them into HedgeDoc. Upload the images again, because they stay on HackMD's servers.

### Are HedgeDoc notes private?

Each note has its own permission, from open to everyone to visible only for you. A new note can be read by anyone who has the link, and you can change that default to private, as the deploy notes show.

### Can people sign in with GitHub or LDAP?

Yes. HedgeDoc supports GitHub, GitLab, LDAP, SAML and more through its settings. Set new notes to private first, because a public provider such as GitHub lets in anyone with an account.

### Can I make slides in HedgeDoc?

Yes. Write `---` between slides and switch to slide mode. People can follow the talk at a link, and you fix a typo by editing the note.

## Deploy HedgeDoc on Fly.io

Choose Deploy, pick a name and a region, and save the password that the launch shows. Create your account, start a note, and invite someone to finish your sentence.

## Links

- [HedgeDoc website](https://hedgedoc.org)
- [HedgeDoc docs](https://docs.hedgedoc.org)
- [Note permissions](https://docs.hedgedoc.org/references/permissions/)
- [HedgeDoc source on GitHub](https://github.com/hedgedoc/hedgedoc)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
