PrivateBin, a fork of ZeroBin, is a pastebin for text that the server can't read. Your browser encrypts each paste before it sends it, and the key is in the link you share, after the `#`. Developers and support teams use it to pass on logs, code and passwords that don't belong in a chat history. It is open source under the zlib license.

## What you can do with PrivateBin

- Send a password as a paste that is deleted after one read.
- Share a log or a config file for 5 minutes, a week or a year, with source code highlighted.
- Add a password to a paste, so the link alone doesn't open it.
- Turn on a discussion under a paste, with encrypted comments.

## Hosting PrivateBin on Fly.io

PrivateBin is a PHP app behind nginx. It keeps each paste as an encrypted file in one data folder. The project says it has to run over HTTPS, or you would also have to trust your internet provider.

This template runs PrivateBin on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. Its settings are in one file, `conf.php`. The template changes one: PrivateBin reads each visitor's address from Fly.io's proxy, so its limit of one new paste every 10 seconds counts for each address.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Write a paste, change the expiry if a week isn't right, and select Create. Copy the whole link: without the part after the `#`, nobody can read the paste.
2. To change settings, edit `conf.php` and run `fly deploy`. In a saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `conf.php` and replace `raw_value` with `local_path = 'conf.php'`.
3. File uploads are off. Add `fileupload = true` under `[main]` to turn them on. `sizelimit` there caps the encrypted paste and files: 10 MB by default, 15 MB at most.
4. To back up, open the app so the Machine runs, then run `fly ssh sftp get -R /srv/data`. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run PrivateBin on Fly.io

- **HTTPS works from the first deploy.** PrivateBin isn't safe without it.
- **You decide who serves the code.** Readers must trust whoever runs a PrivateBin server, and PrivateBin's FAQ recommends hosting your own.
- **Pastes are encrypted twice on disk.** The browser encrypts the text, and the Volume is encrypted at rest.

## Questions

### What can the server see?

Not the text, the comments or the key. It sees each paste's size, format and expiry time, and its access log holds visitors' addresses and paste IDs. The project warns that a server admin, or someone who breaks in, could change the page so that it sends the key to them.

### Who can read a paste?

Anyone who has the whole link. If you set a password, they need that too, so send it another way.

### Can anyone create pastes on my server?

Yes, anyone who has the URL, because PrivateBin has no accounts. To allow only your own network, add `creators = "<your IPv4 address>,<your IPv6 prefix>::/64"` under `[traffic]` in `conf.php` and deploy. Others can still read a paste by its link, but not comment.

### Are expired pastes deleted while the Machine is stopped?

No, but nobody can open them. PrivateBin deletes an expired paste when someone opens its link, and up to 10 at a time as people create new ones. To delete all of them now, open the app, then run `fly ssh console -C "/srv/bin/administration --purge"`. A deleted paste can stay in a snapshot, encrypted, for up to 5 days.

## Links

- [PrivateBin website](https://privatebin.info)
- [PrivateBin source on GitHub](https://github.com/PrivateBin/PrivateBin)
- [PrivateBin configuration](https://github.com/PrivateBin/PrivateBin/wiki/Configuration)
- [PrivateBin FAQ](https://github.com/PrivateBin/PrivateBin/wiki/FAQ)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Copy files off a Machine](https://docs.fly.io/flyctl/cmd/fly_ssh_sftp_get)
