Write, plan and collect answers together, on a server that can't read a word of it. [CryptPad](https://cryptpad.org) is an open source office suite with end-to-end encryption: a private, self-hosted alternative to Google Docs, with documents, Kanban boards, forms, slides and a shared drive. Activist groups, schools and nonprofits pick it because a guest can join from a link with no account, and because the people who run the server can't look inside.

This template gives you your own CryptPad with HTTPS, the separate sandbox address that its security needs, and a disk that grows with your files.

## What you can do with CryptPad

- **Write together, live.** Open a rich text document, send the link, and watch the others type. It feels like Google Docs, and the server only sees scrambled data.
- **Ask questions in confidence.** Build a form for a staff survey, a sign-up list or a meeting date. The answers are encrypted too, and only the people you choose can read them.
- **Plan the work.** Drag cards across a Kanban board with your team, and use colors and tags to see what comes next.
- **Take technical notes.** The code editor has a live Markdown preview, and the same Markdown turns into slides for the next meeting.
- **Share files that stay private.** Put a contract or a photo in your CryptDrive. The browser encrypts it before the upload, and you decide who gets the link.
- **Give each team its own space.** A team has its own drive, members with roles, and a chat. When somebody leaves, the documents stay with the team.

## CryptPad compared with other tools

### CryptPad vs Google Docs

Google Docs is more polished, works offline, and opens almost any Office file. Google holds the keys to what you write there. In CryptPad, the keys stay with you and the people you share with. Pick Google Docs for heavy formatting and long review rounds. Pick CryptPad when the content is nobody else's business.

### CryptPad vs Proton Docs

Proton Docs is end-to-end encrypted as well, and comes with Proton's mail and drive. Proton runs the server, and you can't host it yourself. Pick Proton Docs if you already live in Proton and want no server at all. Pick CryptPad if you want forms and boards too, on a server of your own.

### CryptPad vs Nextcloud

Nextcloud is a home for all your files, synced to your laptop and phone, with calendars, contacts and many add-ons. In its usual setup, the server can read those files. Pick Nextcloud if sync is what you need most. Pick CryptPad if you mostly write together and want the server kept in the dark.

### CryptPad vs Etherpad

Etherpad, which has a Fly.io template too, is a fast, plain notepad with a color for each writer. Its server stores the text as it is. Pick Etherpad for quick notes that aren't secret. Pick CryptPad when you need privacy, accounts, or more than plain notes.

## CryptPad.fr or self-hosting

CryptPad's makers run cryptpad.fr, with free accounts and [paid plans](https://cryptpad.org/pricing/) that add storage and support. It is the easy choice for one person, and it funds the project. Host it yourself if you want your own address, your own logo and colors, your own storage limits, and a say in where the data is and who can join.

## Hosting CryptPad on Fly.io

The hard part of CryptPad is its second address. It draws its pages in a sandbox on another address, so that a bug in the editor can't reach your keys. Most guides ask for two domains, two certificates and a long proxy file, and a small mistake leaves you with a blank page.

Here, both addresses are ready on the first deploy. CryptPad runs on a small virtual server of its own, which Fly.io calls a Machine, with a disk, a Volume, for the documents. Fly.io holds the certificate for the site and for the sandbox, and passes live edits straight through. CryptPad has a page that checks its own setup, and this template passes its tests after the first steps.

## Why run CryptPad on Fly.io

- **The sandbox works at once.** One app, one hostname, two secure addresses, and no proxy to write.
- **Close to your team.** Choose the region where your people are. The server and its disk are there too, so what one person types shows up for the others almost at once.
- **Kept apart from everyone else.** Each Machine is a hardware-isolated virtual machine, so your CryptPad shares no operating system with other customers.
- **A snapshot every day.** Fly.io saves that disk each day and keeps each snapshot for five days.
- **No charge for each person.** Invite the whole club or company. You pay for the server, not for seats.

## After you deploy

1. Create your account and save the password. It is the key to your documents, so nobody can reset it for you.
2. Copy your public key from the settings, and make yourself the admin with one command. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
3. Close registration, and send invitation links to the people you want.
4. Start a document, share the link, and write the first line together.

The deploy notes below have each step, and how to update and back up.

## Questions

### Is CryptPad free?

Yes. It is open source under the AGPL-3.0 license, and the version you host has all the apps. Its makers live from cryptpad.fr plans, support contracts, donations and research grants. You pay for the hosting only.

### How much does it cost to self-host CryptPad?

{cost} The price covers the Machine and the disk. It doesn't rise with each account. The disk grows as people upload files, and you set how much each account may store.

### Can the server's admin read my documents?

No. The browser encrypts each document before it leaves your computer, and the key is in the link that you share, in a part that browsers don't send to the server. The admin sees sizes, dates and visitor addresses. As with any web app, you trust the server to send you the real CryptPad code, which is a good reason to run your own.

### Do people need an account to open a document?

No. Send a link, and anybody can read or edit in the browser, with no name and no email. You choose whether a link can edit or only view, and you can add a password or an end date.

### What happens if I forget my password?

The account can't be opened again, by you or by the admin. That is the price of real encryption. Keep the password in a password manager, and share important documents with a team, so that more than one person can open them.

### Does CryptPad have spreadsheets?

Yes, and Word-style documents and presentations too, from the Euro-Office editors. They are a separate download, so they are off at first. One command turns them on, and the deploy notes say what it changes.

### Can I use my own domain?

Yes. Add the domain in Fly.io, put it in two settings, and deploy again. One domain is enough, because the sandbox uses the same name with another port.

### What are the alternatives to CryptPad?

For encrypted documents with no server to run, look at Proton Docs. For open source tools without encryption, there are Etherpad, HedgeDoc, Outline and Nextcloud. For a single secret note, PrivateBin does the job.

## Deploy CryptPad on Fly.io

Choose Deploy, pick a name and the region nearest your team. A minute later you make your account, close the door to strangers, and share the first document that only you and your readers can open.

## Links

- [CryptPad website](https://cryptpad.org)
- [CryptPad source code](https://github.com/cryptpad/cryptpad)
- [CryptPad documentation](https://docs.cryptpad.org/en/)
- [CryptPad pricing](https://cryptpad.org/pricing/)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)
