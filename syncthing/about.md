Syncthing keeps folders the same on your computers, phones and servers. The devices send files to each other over encrypted connections, with no account. A server adds a device that is always on, so your laptop and your phone can sync even when they are never online together. It is open source under the MPL 2.0 license.

## What you can do with Syncthing

- Keep documents, notes or photos the same on several computers.
- Share a folder with someone else's Syncthing, once each side accepts the other device.
- Keep old versions of changed and deleted files on the server, with file versioning.
- Store a copy that the server can't read. Syncthing still calls this feature beta.

## Hosting Syncthing on Fly.io

Syncthing is one process with a sync port and a web page for settings. It needs a disk for the synced folders, its index and the keys that identify the device.

This template runs Syncthing on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for all of that. The sync port has a dedicated IPv4 address, billed monthly, because Syncthing does its own encryption. The web page has no public address.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Run `fly proxy 8384 -a <app>`, leave it running, and open `http://localhost:8384`. Set both a user and a password under Actions > Settings > GUI: a password alone leaves the page open. Until you do, anyone in your Fly.io organization who can run `fly proxy` can open the page, and so can the organization's other apps.
2. Copy the server's ID from Actions > Show ID. On your computer, select Add Remote Device and paste it. Under Advanced, set Addresses to `tcp://<app>.fly.dev:22000`, because automatic discovery may not find the server.
3. Accept your computer on the server's page. Share a folder from your computer, then accept it on the server with a path on the Volume, such as `~/Photos`.
4. To keep old files, edit the folder on the server and pick a type under File Versioning. It is off by default.
5. To back up the server's identity and settings, run `fly ssh sftp get -R /var/syncthing/config`. Keep that copy private: anyone who has it can pose as your server.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Syncthing on Fly.io

- **There is always a device to sync with.** The Machine stays on, so a change from your phone reaches your laptop later.
- **The settings page stays off the internet.** Only the sync port is public, and it accepts only devices you added.
- **The server's copy is on a Volume encrypted at rest.**

## Questions

### Is Syncthing a backup?

No. A file you delete or damage on one device changes on all of them. File versioning on the server helps, but Syncthing's docs advise a separate backup tool. Fly.io's daily snapshots of the Volume last only 5 days.

### Can the Syncthing server read my files?

Yes, unless you set an encryption password for it when you first share the folder, on the Sharing tab on your own computer. It then can't see the contents, names or dates of your files. It can still see file sizes, the folder's label and when files change.

### Is there a Syncthing app for phones?

Not from the Syncthing project, which ended its Android app in 2024. Others make apps with Syncthing inside: Syncthing-Fork for Android, and Synctrain or Möbius Sync for iPhone.

### What happens when two devices change the same file?

Syncthing keeps both. The older one gets `sync-conflict` in its name.

### How much can Syncthing store on the server?

As much as fits on the Volume. To add space, run `fly volumes extend <volume id> -s <size in GB>`. A Volume can't shrink.

## Links

- [Syncthing website](https://syncthing.net)
- [Syncthing source on GitHub](https://github.com/syncthing/syncthing)
- [Syncthing docs](https://docs.syncthing.net)
- [Untrusted devices](https://docs.syncthing.net/users/untrusted)
- [File versioning](https://docs.syncthing.net/users/versioning)
- [fly proxy](https://docs.fly.io/flyctl/cmd/fly_proxy)
- [Manage Fly Volumes](https://docs.fly.io/volumes/volume-manage)
