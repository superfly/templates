Put your files on a server, open them in any browser, and send a link to the people who need one. [FileBrowser Quantum](https://filebrowserquantum.com) is a self-hosted web file manager. It shows your folders with thumbnails, finds a file while you type its name, and lets you upload, preview, edit and share from one page. It's a maintained fork of File Browser, which was archived in September 2026. People pick it because it does one job, files, and leaves out the calendar, the chat and the office suite.

This template runs FileBrowser Quantum on Fly.io with an admin account made for you, an HTTPS address, and a disk for the files.

## What you can do with FileBrowser Quantum

- **Send a folder as one link.** Set a password, an end date or a number of downloads. The other person needs no account.
- **Collect files from anyone.** An upload-only link lets people drop files in and see nothing else. It suits homework, wedding photos and paperwork from clients.
- **Find it while you type.** Search covers every folder you may open, with filters for the type and the size.
- **See before you download.** Photos, videos, album covers, PDFs, office files and 3D models all get thumbnails.
- **Fix a file where it is.** Edit text, code and Markdown in the browser and save.
- **Give each person their own corner.** Choose a folder for each account, and say who may view, download, change or delete.
- **Open it like a drive.** Connect a computer or a phone app over WebDAV, or sync with rclone.
- **Clean up.** Built-in tools show the largest files and the duplicates.

## FileBrowser Quantum compared with other tools

### FileBrowser Quantum vs Google Drive

Google Drive is a full service. People write together in Docs, the phone apps are good, and nobody looks after a server. The price goes up with storage, and your files live in a Google account. FileBrowser Quantum is a page on your own server that shows real folders on a real disk. Pick Google Drive if you write documents with other people all day. Pick FileBrowser Quantum if you want to store files, look through them and hand them out under your own address.

### FileBrowser Quantum vs Nextcloud

Nextcloud replaces an office suite, with calendars, contacts, chat, video calls and desktop sync. That takes more memory, a database and more care with each update. FileBrowser Quantum is one program with a small database file. Pick Nextcloud when a team wants everything in one place. Pick FileBrowser Quantum when the files are all you came for.

### FileBrowser Quantum vs Cloudreve

Cloudreve feels like a cloud drive. People sign up, get their storage, and the files can sit in a bucket. FileBrowser Quantum works on plain folders. A file you copy in with another tool shows up under its own name, and a file you upload is an ordinary file on the disk. Pick Cloudreve to run a drive for many members. Pick FileBrowser Quantum to put a good page on folders you already have. Both have a Fly.io template.

### FileBrowser Quantum vs File Browser

File Browser is the original. It was archived in September 2026, so it gets no more fixes, security fixes included, and its makers say not to put it directly on the internet. FileBrowser Quantum began as a fork of it and is still maintained. It adds search while you type, two-factor sign-in, WebDAV and more control over each link. Keep File Browser only on a private network. Pick FileBrowser Quantum for files that you want to reach from anywhere.

## Hosting FileBrowser Quantum on Fly.io

This template runs FileBrowser Quantum from its official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for your files, the accounts and the thumbnails. The next visit starts it again. The app gets an HTTPS address, and you choose the region where the files are kept.

The admin account exists before the first visitor arrives. Fly.io makes a long random password during the deploy and shows it to you, so there is no open setup page and no default password.

## Why run FileBrowser Quantum on Fly.io

- **You pay for a file server while you use it.** Most people open their files a few times a day. In between, the Machine stops and you pay only for the disk.
- **Links that open anywhere.** Your address has HTTPS from the first minute, with no port to open on a home router and no certificate to renew.
- **Closed until you share.** The files, the search and the settings ask for a sign-in. Only the links you make are open, and each one can have a password.
- **Wrong passwords hit a wall.** The template tells FileBrowser Quantum which address is the visitor's and which is Fly.io's proxy, so its limit on guesses works on the person who guesses.
- **Room to grow.** Start with a small Volume and make it larger when it fills up. Fly.io takes a snapshot of it each day.

## After you deploy

1. Copy the admin password, open your files and sign in as `admin`.
2. Drag in a folder and try the search.
3. Turn on two-factor codes in your profile settings.
4. Add the people you work with, and choose a folder for each one. Without a folder, a new person can open everything.
5. Share something by link, with a password and an end date.

To change the admin password later, change the app's secret. A password changed in the app goes back to the secret at the next start. The deploy notes below show the command, and they cover updates, backups and WebDAV.

## Questions

### Is FileBrowser Quantum free?

Yes. It's open source under the Apache 2.0 license, and there is no paid edition. Every feature is in the version you deploy.

### How much does it cost to self-host FileBrowser Quantum?

{cost} The number of accounts doesn't change it. The size of the Volume does. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Can people send me files without an account?

Yes. Share a folder with the type "Upload only" and send the link. They can add files, and they can't see or download what is already there. You can also limit how much one link may take in.

### Can I move from File Browser?

Yes, with a fresh start for the accounts. Copy your files over, then add the people and the links again. The [migration guide](https://filebrowserquantum.com/en/docs/getting-started/migration/) shows which old setting matches which new one.

### Can I use it as a network drive?

Yes, over WebDAV. Make an API token in the settings and use it as the password in your WebDAV app. The FileBrowser Quantum docs have guides for WinSCP and rclone.

### Can I edit Word and Excel files?

You can look at them in the browser. To edit them there, connect an OnlyOffice server, which this template doesn't include. Text, code and Markdown files need nothing extra.

### Is it safe to put my files on the internet?

Use a strong password, turn on two-factor codes, and install new versions soon after they come out. The release notes list the security fixes. FileBrowser Quantum also keeps a log of sign-ins, downloads and changes that the admin can read.

### What are the alternatives to FileBrowser Quantum?

Cloudreve for a cloud drive with members and quotas, SFTPGo for people who send files with an SFTP program, Syncthing for keeping devices the same, and Nextcloud for a whole office suite. The first three have Fly.io templates.

## Deploy FileBrowser Quantum on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. In a minute or two you can drag in the first folder and send someone a link to it.

## Links

- [FileBrowser Quantum website](https://filebrowserquantum.com)
- [FileBrowser Quantum source on GitHub](https://github.com/gtsteffaniak/filebrowser)
- [FileBrowser Quantum docs](https://filebrowserquantum.com/en/docs/)
- [Options for share links](https://filebrowserquantum.com/en/docs/shares/options/)
- [WebDAV guide](https://filebrowserquantum.com/en/docs/features/webdav/)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
