Have a cloud drive with your name on it, and decide yourself who gets how much space. Cloudreve is a self-hosted alternative to Google Drive and Dropbox for files. People sign in, drop in files, look at them in the browser and share them by link. You set the storage for each group, and the files sit on your own disk or in a bucket that you pay for directly.

This template runs Cloudreve on Fly.io, always on, with a disk for the files and an HTTPS address, so a link you share works at any hour.

## What you can do with Cloudreve

- **Send a client a folder, not ten attachments.** Share it by link, with a password or an end date, and they need no account.
- **Give everyone their own space.** Family, team or club members each get a drive, with a storage quota for each group.
- **Look before you download.** Play video and music, read PDF and ePub files, and edit text in the browser.
- **Undo a bad save.** Cloudreve keeps older versions of a file, and you can go back to one.
- **Use cheap storage.** Keep files in an S3-compatible bucket or in Microsoft's OneDrive, behind the same page.
- **Open it like a disk.** Connect a computer or a phone app over WebDAV.

## Cloudreve compared with other tools

### Cloudreve vs Google Drive

Google Drive comes with Docs and Sheets, where people write together, and with good apps for each phone and computer. Its storage is shared with Gmail and Photos, and you pay by the month for more. Cloudreve is only the drive, on your own server, with your own rules. Pick Google Drive if you live in Google Docs. Pick Cloudreve if you want to store and share files under your own address.

### Cloudreve vs Dropbox

Dropbox is known for sync. A folder on your computer stays the same everywhere, without a thought. Cloudreve is mainly used in the browser, and its Windows sync client is part of the paid Pro edition. Pick Dropbox for sync. Pick Cloudreve for a shared web drive with many accounts and no price per person. For free sync between your own devices, look at Syncthing, which has a Fly.io template too.

### Cloudreve vs Nextcloud

Nextcloud is a whole office, with files, calendar, contacts, chat and hundreds of add-ons. It also asks for more memory, more setup and more care at each update. Cloudreve does files, and feels quick on a small server. Pick Nextcloud to replace a full office suite. Pick Cloudreve when you only need the drive.

## Hosting Cloudreve on Fly.io

A drive needs a server that is always there, a disk, and HTTPS for every link you send. This template runs Cloudreve from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the files, the settings and the database. The app gets an HTTPS address, and you choose the region where the files are kept. There is no separate database to run.

## Why run Cloudreve on Fly.io

- **Links that open at 3 AM.** The Machine stays on, so a client in another time zone gets the file without waiting for you.
- **You know where the files are.** They are on an encrypted Volume in the region you picked, not spread over everyone's personal accounts.
- **Space for what you use.** Start small and make the Volume larger when the drive fills up.
- **A copy every day.** Fly.io takes a snapshot of the Volume each day and keeps it for 5 days.

## After you deploy

1. Open the sign-up page right away and create your account. The first account is the admin.
2. In the Dashboard, confirm the site URL, so that share links use your address.
3. Turn off new sign-ups, unless strangers are welcome, and add your people under Users.
4. Upload a file and share it by link.

The deploy notes below cover quotas, WebDAV, updates and backups.

## Questions

### Is Cloudreve free?

Yes. The Community edition is free and open source under the GPL-3.0 license, for work too. A paid Pro edition adds single sign-on, activity logs and a sync client. Fly.io bills for the server.

### Do I need Cloudreve Pro?

Most families and small teams don't. The free edition has uploads, sharing, previews, quotas, file versions and storage in buckets. Look at Pro when you need single sign-on, a log of who did what, or a folder on Windows that syncs by itself.

### How much does it cost to self-host Cloudreve?

The software costs nothing, so the cost is one small Machine and a Volume the size of your files, whatever the number of accounts. This page shows that monthly cost before you deploy. Data that people download is billed too.

### What are the alternatives to Cloudreve?

Google Drive or Dropbox, for a hosted drive with sync and apps. Nextcloud, for a complete self-hosted office. PsiTransfer, if you only send files by link. Syncthing, if you only want your own devices in sync.

### How big a file can I upload?

Cloudreve sets no limit at first, so the user's quota and the free space on the Volume decide. Large uploads go in pieces and can continue after a lost connection.

### Can I use Cloudreve on my phone?

Yes. The web page works on a phone, and you can add it to the home screen. Any app that speaks WebDAV can connect too, once you turn that on for the group. The iPhone app needs a paid subscription.

### Are my files private?

People see only their own files and what others share with them. An admin of the server can open every file, so be the admin yourself. Files travel over HTTPS and rest on an encrypted disk.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and make it the site URL in Cloudreve's settings, because share links use it.

## Deploy Cloudreve on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create the admin account and share your first file.

## Links

- [Cloudreve website](https://cloudreve.org)
- [Cloudreve source on GitHub](https://github.com/cloudreve/cloudreve)
- [Cloudreve docs](https://docs.cloudreve.org/en/)
- [Storage policies](https://docs.cloudreve.org/en/usage/storage/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
