Send a link, and everyone in the meeting is writing in the same document. Etherpad is a free, open source editor for writing together in real time: a self-hosted alternative to Google Docs with no accounts, no ads and no company reading along. Each person's text has a color of its own, and a slider replays the whole document from the first letter. Schools, newsrooms and communities such as Wikimedia have used it for years, because it opens at once and needs no explaining.

This template gives you an Etherpad of your own with HTTPS, a private admin page and every pad saved.

## What you can do with Etherpad

- **Take notes as a group.** Open a pad when the call starts, paste the link in the chat, and let six people write the minutes at once.
- **Run a workshop.** Give each table a pad, and collect the ideas without a sign-up form.
- **See who wrote what.** Colors show each author, and the time slider finds the moment when a sentence changed.
- **Let people follow along.** Share a read-only link with those who should see the text and not touch it.
- **Get the text out.** Export a pad as a Microsoft Word file, a PDF, HTML or plain text.
- **Add what you miss.** Comments, headings, tables and many other plugins install from the admin page.

## Etherpad compared with other tools

### Etherpad vs Google Docs

Google Docs has richer layout, suggestions and a home for all your files, and each editor who wants to be known by name needs a Google account. Etherpad has less formatting and far less in the way: a link, a name, and you're writing. Pick Google Docs for polished documents. Pick Etherpad for quick text with people outside your company, or where Google isn't allowed.

### Etherpad vs HedgeDoc

HedgeDoc, which has a Fly.io template too, is for people who write Markdown: it shows the source and the finished page side by side, and makes slides. Etherpad looks like a normal text editor. Pick HedgeDoc for a technical group. Pick Etherpad when some of the people have never heard of Markdown.

### Etherpad vs Microsoft Word online

Word for the web is right for a document that ends as a Word file with a company layout. It wants a Microsoft account and a place in OneDrive. Pick Word for contracts and reports. Pick Etherpad for the messy first hour, and export to Word when the text is ready.

### Etherpad vs CryptPad

CryptPad encrypts documents in the browser, so even its server can't read them. That makes it the choice for secrets. Etherpad is lighter, has the author colors and replay, and has far more plugins. Pick CryptPad if you don't trust the server. Pick Etherpad if the server is yours.

## Hosting Etherpad on Fly.io

There are public Etherpad servers that anyone can use, and that is also their weakness: you don't know who runs them or when old pads get deleted. With your own, the pads stay as long as you want.

Etherpad runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the pads and their history. The template sets up the database, replaces the default secrets that come with Etherpad, and asks you for one thing: an admin password.

## Why run Etherpad on Fly.io

- **Free time costs next to nothing.** Between meetings the Machine stops, and the next visitor wakes it.
- **Typing feels live.** Pick a region near your group, and letters appear as they are typed.
- **HTTPS from the start.** Guests see a secure address and no browser warning.
- **Pads that last.** Every pad and its history is on an encrypted disk, with a snapshot each day.
- **Your own address.** Use a domain such as `pad.example.com` that people can remember.

## After you deploy

1. Open the app and create a pad. Let Etherpad make up the name when the text is private.
2. Send the link to someone and watch the colors appear.
3. Open `/admin` with your password, and install a plugin or two.
4. Export a pad at the end, so that everyone has a copy.

The deploy notes below cover a password for the whole site, updates, backups and your own domain.

## Questions

### Is Etherpad free?

Yes. It is open source under the Apache 2.0 license, with no paid edition and no limit on pads or people. Fly.io bills the server.

### How much does it cost to self-host Etherpad?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Etherpad?

Google Docs and Microsoft Word online, for hosted editors. HedgeDoc, for Markdown, with a Fly.io template of its own. CryptPad, for encrypted documents. A public Etherpad server, if you only need one pad for one hour.

### Do people need an account to use Etherpad?

No. They open the link and write. They can add a name so that others know who they are.

### Who can read my pads?

Anyone who knows a pad's name can open it, so the name works like a key. Use the long random names that Etherpad makes for anything private. You can also put one password on the whole site.

### Can I import a Word document into Etherpad?

Yes, for current Word files, HTML and plain text. PDF and older Word files don't import with this template, so save those in a newer format first.

### How many people can write in one pad?

A normal meeting or class is no problem for the server in this template. For a large event, make several pads or give the Machine more memory.

### Can I use Etherpad at a school?

Many schools do, because pupils don't need accounts and the text stays on the school's own server. Choose a region in your part of the world, and turn on the site password.

## Deploy Etherpad on Fly.io

Choose Deploy, set an admin password and pick a region. A few minutes later you can open a pad, send the link, and start the meeting with everyone on the same page.

## Links

- [Etherpad website](https://etherpad.org)
- [Etherpad docs](https://docs.etherpad.org)
- [Etherpad plugins](https://etherpad.org/plugins)
- [Etherpad source on GitHub](https://github.com/ether/etherpad)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
