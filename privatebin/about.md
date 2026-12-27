Send a password, a log or a piece of code without leaving it in a chat history for years. [PrivateBin](https://privatebin.info) is a self-hosted pastebin that can't read what you paste. The browser encrypts the text before it leaves your computer, and the key is only in the link. The paste can vanish after one read, after an hour or after a week. It is an open source alternative to Pastebin and One-Time Secret, on an address your team knows.

This template runs PrivateBin on Fly.io with HTTPS and a small encrypted disk. It stops when nobody uses it, so it costs little to keep around.

## What you can do with PrivateBin

- **Hand over a password once.** The paste deletes itself after the first read, so an old message has nothing in it to steal.
- **Share a log with support.** Paste it, choose a week, and send one link instead of a wall of text in the ticket.
- **Show code that is easy to read.** Source code gets colors, and Markdown is shown as a page.
- **Add a second lock.** Put a password on the paste, and tell it to the reader another way.
- **Discuss it in place.** Turn on comments under a paste. They are encrypted too.
- **Let anyone paste.** There are no accounts, so a customer or a contractor can send you something at once.

## PrivateBin compared with other tools

### PrivateBin vs Pastebin

Pastebin is the well-known public site. Its public pastes can be found in search engines, and the company can read what you paste. That suits code samples you want the world to see. PrivateBin suits everything else, because the server only stores encrypted text. Pick Pastebin to publish. Pick PrivateBin to pass something on.

### PrivateBin vs One-Time Secret

One-Time Secret does one job, a link that works once, with a hosted service and an open source version. The server encrypts the secret for you. With PrivateBin the browser does it, and you can also share long logs, code and discussions for as long as you choose. It runs on a server small enough to fit in Fly.io's Free plan. Pick One-Time Secret for a simple hosted form. Pick PrivateBin if the server shouldn't see the text.

### PrivateBin vs GitHub Gist

A gist is made to last, with versions, comments and a place in your profile. Even a secret gist opens for anyone who has its link, and it stays until you delete it. Pick a gist for snippets that you want to keep. Pick PrivateBin for text that should disappear.

### PrivateBin vs sending it in Slack

A message with a password stays in the history, in search and in each person's notifications. A link that expires leaves nothing behind. For passwords that a team uses every day, a password manager such as Vaultwarden is the right place, and Fly.io has a template for it.

## Hosting PrivateBin on Fly.io

PrivateBin is only safe over HTTPS, and only as honest as the person who runs it. That is why its makers suggest that you host your own. This template runs it from the official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the encrypted pastes. HTTPS works from the first minute. The template also passes on each visitor's real address, so the limit against floods of pastes counts per person.

## Why run PrivateBin on Fly.io

- **You decide who serves the page.** The encryption happens in code that the server sends, so it matters that the server is yours.
- **Encrypted twice at rest.** The browser encrypts the text, and the Volume that holds it is encrypted as well.
- **Pennies while it sleeps.** The Machine stops between pastes, and only a small disk is billed.
- **An address people trust.** A link on your own domain looks less odd in an email than one to a public paste site.

## After you deploy

1. Open the app and paste some text.
2. Choose when it expires, or tick the option to burn it after reading.
3. Copy the whole link, with the part after the `#`. That part is the key.
4. Open it in a private window to see what the reader sees.

The deploy notes below cover settings, file uploads, updates and backups.

## Questions

### Is PrivateBin free?

Yes. It is free and open source under the zlib license, for companies too, with no paid edition. Fly.io bills for the server.

### How much does it cost to self-host PrivateBin?

{cost} The software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to PrivateBin?

Pastebin or GitHub Gist, for text that you want to publish. One-Time Secret, for a hosted link that works once. A password manager, for logins that a team shares every day. PsiTransfer, for large files.

### Can the server read my pastes?

No. It gets encrypted text, and the key stays in the part of the link that browsers don't send. It does see when a paste was made, how large it is and when it expires.

### Who can open a paste?

Anyone with the full link, and the password if you set one. Treat the link like the secret itself, and use burn after reading for things that one person needs once.

### Can anyone create pastes on my server?

Yes, if they know the address, because there are no accounts. You can limit it to your own network with one setting, and others can still read the links you send them.

### Can I share files too?

Yes, small ones, after you turn uploads on. They are encrypted in the browser like the text. For large files, use a file transfer app.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Links that you create after that carry your own name.

## Deploy PrivateBin on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you paste a secret, and send a link that forgets it.

## Links

- [PrivateBin website](https://privatebin.info)
- [PrivateBin source on GitHub](https://github.com/PrivateBin/PrivateBin)
- [PrivateBin FAQ](https://github.com/PrivateBin/PrivateBin/wiki/FAQ)
- [PrivateBin configuration](https://github.com/PrivateBin/PrivateBin/wiki/Configuration)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)

The [PrivateBin logo](https://github.com/PrivateBin/assets) is by [rugk](https://github.com/rugk), under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.
