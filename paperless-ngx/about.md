Find any bill, contract or letter in seconds, and throw the paper away. [Paperless-ngx](https://docs.paperless-ngx.com) is a free, open source document archive that you host yourself. Give it scans, photos and PDFs, and it reads the text on every page, files each document by sender and type, and makes the whole pile searchable. It is a self-hosted alternative to keeping scans in Evernote or Google Drive, built for paperwork and nothing else. People pick it because it does most of the filing, and because tax returns and medical letters stay on a server they control.

This template runs Paperless-ngx on Fly.io with an encrypted disk for your documents and an HTTPS address, so you can upload the first letter from your phone or laptop a few minutes after you choose Deploy.

## What you can do with Paperless-ngx

- **Search the text inside a scan.** Type the invoice number from a dentist's bill, and the scanned page comes up, even though it was only a picture.
- **Let it do the filing.** Paperless-ngx learns from the documents you have tagged. The next electricity bill gets its sender, its type and its tags by itself.
- **Empty your inbox into the archive.** Point it at a mail account, and it imports the PDF attachments that match your rules, such as every invoice from your phone company.
- **Be ready for tax season.** Tag receipts as they arrive, then filter by tag and year and download them all together.
- **Share a file without an attachment.** Make a link to one document with an expiry date, and send it to your accountant.
- **Keep the original.** Your file stays as you sent it, next to a PDF/A copy made to stay readable for decades.

## Paperless-ngx compared with other tools

The usual choice is between a notes app, a cloud drive and a tool made for documents.

### Paperless-ngx vs Evernote

Evernote is a notes app that also stores scans. It is good at mixing web clippings, notes and pictures, it runs on every device, and its paid plans are subscriptions. Paperless-ngx has no notebooks. It has senders, document types, dates and tags, which is how people look for paperwork. Pick Evernote if your scans live among your notes. Pick Paperless-ngx if you have a filing cabinet to replace and don't want a subscription on it.

### Paperless-ngx vs Google Drive

Google Drive stores any file and is already on your phone. You choose the folder and the name for each scan, though, and the archive is only as tidy as you are. Paperless-ngx reads each document, suggests who sent it and files it. Pick Google Drive for files that you edit and share all day. Pick Paperless-ngx for papers that you must keep and rarely open, until the day you need one at once.

### Paperless-ngx vs Papra

Papra is a newer open source document archive, with a simple look, tagging rules and a hosted version for people who don't want a server. Paperless-ngx does more: automatic matching that learns, workflows, custom fields, permissions for each document and mail rules. Pick Papra if you want something small to put files in. Pick Paperless-ngx if you want the archive to do the sorting.

## Hosting Paperless-ngx on Fly.io

This template runs Paperless-ngx from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your documents, the database and the search index. Reading scans and checking mail happen in the background, and the queue for that work is in Upstash Redis, which the launch creates and connects. The admin account is ready when the deploy ends, with a password made for you. Links, sign-in and uploads already use the app's HTTPS address, so there is no web server or certificate to set up.

## Why run Paperless-ngx on Fly.io

- **It works while you don't.** The Machine stays on, so mail is checked through the day and a stack of uploads is read while you do something else.
- **Your archive is one disk.** The documents and their database sit on the same Volume, so the daily snapshot that Fly.io takes always holds both together.
- **Bank statements on an encrypted disk.** That Volume is encrypted at rest, and Fly.io keeps your admin password encrypted in a vault.
- **Reach it from the kitchen or the airport.** The app has a public HTTPS address behind a sign-in. A server at home would need a VPN or an open port for that.
- **More power for a big import.** Scanning ten years of folders is hard work for a small computer. Give the Machine more CPU for the week it takes, then set it back.

## After you deploy

1. Save the admin password from the deploy's first step, and sign in as `admin`.
2. Drag a scanned PDF into the page, wait until it is processed, and search for a word that is printed on it.
3. Add tags and senders to your first documents, so that Paperless-ngx learns how you file.
4. Add a mail account and a rule, and let the next invoice file itself.

The deploy notes below cover other OCR languages, updates, backups and your own domain.

## Questions

### Is Paperless-ngx free?

Yes. It is open source under the GPL-3.0, with no paid edition, no page limit and no charge for each user. On Fly.io you pay for the Machine, the disk and the small Redis database behind it.

### How much does it cost to self-host Paperless-ngx?

{cost} That pays for the server that reads your documents and the disk that keeps them. Upstash Redis is billed for each command, and Paperless-ngx sends commands all day to check for new work, so Redis adds to the bill also when you upload nothing. Paperless-ngx itself charges nothing.

### What are the alternatives to Paperless-ngx?

Papra, if you want a simpler self-hosted archive. Evernote, if your scans belong with your notes. Google Drive, if you are happy to name and sort each file yourself.

### Does Paperless-ngx have a phone app?

The project's own app is its website, which works in a phone's browser. The community also makes phone apps for it, such as Swift Paperless for the iPhone and Paperless Mobile for Android. Give them your server's address to scan and upload from the phone.

### Can Paperless-ngx read scans in my language?

Yes. OCR starts in English. German, French, Spanish and Italian are included and need one setting, and many more languages can be installed with a second one.

### Is it safe to throw away the paper?

For most household mail, a good scan is enough, but some originals matter. Keep birth certificates, deeds, wills and anything a court or a tax office may want to see. Keep a second copy of the archive outside Fly.io too, because one copy is never a backup.

### Does my data go to an AI service?

No. Reading the pages and learning your tags happen on your own Machine. Paperless-ngx has optional AI features that use a model provider you choose, and they are off until you turn them on.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Paperless-ngx's address setting to the new domain.

## Deploy Paperless-ngx on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the server, the disk, the queue and the HTTPS address. A few minutes later you sign in, drop in the letter on top of the pile, and search for it.

## Links

- [Paperless-ngx documentation](https://docs.paperless-ngx.com)
- [Paperless-ngx on GitHub](https://github.com/paperless-ngx/paperless-ngx)
- [Apps and tools that work with it](https://github.com/paperless-ngx/paperless-ngx/wiki/Related-Projects)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Upstash Redis on Fly.io](https://docs.fly.io/upstash/redis)
