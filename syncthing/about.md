Keep the same folders on all your computers and your phone, without giving the files to a cloud company. Syncthing is a free, open source alternative to Dropbox for sync. Your devices send changes straight to each other over encrypted connections, with no account and no storage plan. It has one weak spot. Two devices only sync while both are on.

This template fixes that. It runs Syncthing on Fly.io as the device that never sleeps, so your laptop's changes are ready when your phone wakes up.

## What you can do with Syncthing

- **Leave the office, go on at home.** The folder on your desktop is the folder on your laptop.
- **Bring your notes along.** Keep an Obsidian vault or a password database the same on each device.
- **Get photos off your phone.** Camera pictures arrive on your computer by themselves.
- **Go back to yesterday's file.** Turn on versioning on the server, and it keeps the old copies.
- **Share a folder with a friend.** Both sides accept once, and it stays in sync.
- **Hide files from your own server.** Set a password on a shared folder, and the server stores only encrypted data. Syncthing calls this feature beta.

## Syncthing compared with other tools

### Syncthing vs Dropbox

Dropbox works at once, has a web page for your files, share links for anyone, and apps for each phone. It also has a storage limit per plan, and your files are on its servers. Syncthing has no web page for the files and no links. Pick Dropbox to share with people who have no patience for software. Pick Syncthing to keep your own devices in step, with as much data as your disks hold.

### Syncthing vs Google Drive

Google Drive is about working together in the browser, in Docs and Sheets. Syncthing never opens a file, it only moves it. If your files are code, photos, music or notes, sync is all they need.

### Syncthing vs Resilio Sync

Resilio Sync works in a similar way, device to device, with good phone apps and folders that download on demand. It isn't open source. Syncthing publishes its code and its protocol, so anyone can check how it protects your files. Pick Resilio Sync for on-demand folders on a phone. Pick Syncthing for open software.

### Syncthing vs Nextcloud

Nextcloud is a server with a web page, users, a calendar and much more, and all devices sync with that server. Syncthing has no center, so your devices still sync with each other if the server is off. Pick Nextcloud for a team. Pick Syncthing for your own machines.

## Hosting Syncthing on Fly.io

Any computer that stays on can be the meeting point, but a machine at home sits behind a router, and other devices often reach it only through slow relays. This template runs Syncthing on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the folders, the index and the server's identity. The sync port has a dedicated IPv4 address, billed monthly, so your devices connect to it directly. The page with the settings has no public address. You open it through a tunnel from your own computer.

## Why run Syncthing on Fly.io

- **There is always someone to sync with.** The Machine stays on, so changes don't wait for two devices to meet.
- **A copy in another place.** If the laptop is stolen or the house has a power cut, the folder is still on an encrypted Volume.
- **Direct and quick.** The server has a fixed address, so your devices don't need a relay to find it.
- **Closed by default.** The settings page isn't on the internet, and the sync port only talks to devices that you accepted.

## After you deploy

1. Open the tunnel with the command from the deploy, then open the settings page and set a user name and password.
2. Copy the server's device ID and add it in Syncthing on your computer, with the address from the deploy notes.
3. Accept your computer on the server.
4. Share a folder and accept it on the server. Then add your phone the same way.

The deploy notes below cover the exact addresses, versioning, updates and backups.

## Questions

### Is Syncthing free?

Yes. It is free and open source under the MPL-2.0 license, with no paid plan and no limit on devices or data. Fly.io bills for the server.

### How much does it cost to self-host Syncthing?

The software costs nothing, so the cost is one small Machine, a Volume the size of your folders and the IPv4 address. This page shows that monthly cost before you deploy. Data that your devices download from the server is billed too.

### What are the alternatives to Syncthing?

Dropbox or Google Drive, for a hosted drive with links and apps. Resilio Sync, for a similar tool with on-demand folders. Nextcloud or Cloudreve, for a self-hosted drive with a web page.

### Do I need a server for Syncthing?

No, two devices are enough. A server helps when they are rarely on at the same time, for example a phone and a laptop.

### Is Syncthing a backup?

Not by itself. If you delete a file on one device, it goes on the others too. Versioning on the server keeps old copies, and a separate backup tool is still a good idea for files you can't lose.

### Does Syncthing work on Android and iPhone?

Yes, with apps by other makers. Syncthing-Fork is one for Android, and Synctrain and Möbius Sync are for the iPhone. iPhones limit work in the background, so open the app now and then.

### Can the server read my files?

Yes, like any device that has a normal copy. If you don't want that, set an encryption password for the server when you share the folder.

## Deploy Syncthing on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the sync address. A few minutes later you connect your laptop, share a folder and watch it arrive.

## Links

- [Syncthing website](https://syncthing.net)
- [Syncthing source on GitHub](https://github.com/syncthing/syncthing)
- [Syncthing docs](https://docs.syncthing.net)
- [Encrypted folders on an untrusted device](https://docs.syncthing.net/users/untrusted)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
