Send the video, the photo shoot or the print file that email refuses, from your own address. PsiTransfer is a self-hosted WeTransfer alternative. Drop in the files, choose how long they stay, and send one link. The person who gets it clicks and downloads, with no account, no ads and no app. When the time is up, the files are gone.

This template runs PsiTransfer on Fly.io with a password on uploads, so only you and the people you trust can send. It stops between transfers, so you pay little for the quiet days.

## What you can do with PsiTransfer

- **Deliver work to a client.** Put a whole project behind one link. They take a single file, or everything as a zip.
- **Collect files as well.** Give a client the upload password, and they can send you their material the same way.
- **Make a link that works once.** Each file disappears after its first download.
- **Choose how long it lasts.** An hour, a day, a week or two months, for each transfer.
- **Keep going after a dropped connection.** A large upload continues where it stopped, as long as the page is open.
- **Lock a transfer.** Set a password on the download page, and send it separately.

## PsiTransfer compared with other tools

### PsiTransfer vs WeTransfer

WeTransfer is simple, looks good and has servers built for huge crowds. The free version limits how much you can send, and the paid ones charge by the month for more size, longer links and your own branding. PsiTransfer has no transfer limits of its own, and runs on a server small enough to fit in Fly.io's Free plan. Your disk is the limit. Pick WeTransfer for a few files a year. Pick PsiTransfer when you send large files often, or when they shouldn't go through another company.

### PsiTransfer vs Google Drive and Dropbox

A drive keeps files until you tidy up, and shared links pile up over the years. PsiTransfer is for handing over. Files leave by themselves, and the other person never meets a sign-in page. Pick a drive to work on files together. Pick PsiTransfer to send them and forget them.

### PsiTransfer vs PairDrop

PairDrop sends files straight from one device to another, while both have the page open. PsiTransfer keeps the file for someone who fetches it tomorrow. Pick PairDrop for the person beside you. Pick PsiTransfer for the person in another city. Fly.io has a template for each.

### PsiTransfer vs SFTP

SFTP is right for machines and nightly jobs, and wrong for a client who has never seen it. If you need fixed accounts and scripts, look at the SFTPGo template. If you need a link that anyone can click, use this one.

## Hosting PsiTransfer on Fly.io

An open upload page on the internet fills up with other people's files. This template closes it. You choose the upload password at launch or let one be made for you, and the admin page gets a password of its own. PsiTransfer runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the files. The app gets an HTTPS address, and there is no database to look after.

## Why run PsiTransfer on Fly.io

- **The link works while your laptop is shut.** A visit starts the Machine, and the download begins.
- **Pay for transfers, not for a plan.** Between them, only the disk is billed.
- **A bigger disk for a bigger job.** Make the Volume larger before a wedding shoot or a film project.
- **Your name on the link.** Add your own domain with `fly certs add`, and clients see it, not somebody else's advertising.

## After you deploy

1. Save the upload password and the admin password from the deploy.
2. Open the app, enter the upload password and drop in a file.
3. Choose how long it stays, and send yourself the link.
4. Look at the admin page to see each transfer and its last download.

The deploy notes below cover size limits, a larger disk, updates and backups.

## Questions

### Is PsiTransfer free?

Yes. It is free and open source under a BSD license, with no paid version. Fly.io bills for the server and for the data that people download.

### How much does it cost to self-host PsiTransfer?

The software costs nothing, so the cost is one small Machine, which stops when idle, and a Volume. This page shows the most it costs in a month before you deploy, without the downloads. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to PsiTransfer?

WeTransfer, for no server at all. Google Drive or Dropbox, for files that you go on sharing. PairDrop, for two devices in the same room. SFTPGo, for accounts and scripts.

### How large a file can I send?

As large as the free space on the Volume. The template starts with a small disk, and you can make it larger at any time. You can also set a limit for each file.

### Are the files encrypted?

They travel over HTTPS and rest on an encrypted disk. PsiTransfer doesn't encrypt them against the person who runs the server, and a download password only locks the page. Encrypt sensitive files yourself before you upload them, for example as a zip with a password.

### Can strangers upload to my server?

Not without the upload password. Make it long, and change it when somebody leaves the team. Downloads only need the link.

### Are the files really deleted?

Yes. PsiTransfer removes expired files while it runs, so after a quiet time the last ones go at the next visit. A daily disk snapshot can hold a deleted file for up to 5 days.

## Deploy PsiTransfer on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the passwords and the HTTPS address. A few minutes later you drop in a large file and send the link.

## Links

- [PsiTransfer source on GitHub](https://github.com/psi-4ward/psitransfer)
- [PsiTransfer docs](https://github.com/psi-4ward/psitransfer/tree/master/docs)
- [PsiTransfer settings](https://github.com/psi-4ward/psitransfer/blob/master/config.js)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
