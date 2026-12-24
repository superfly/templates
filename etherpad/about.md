Etherpad is a text editor in the browser where several people write in one document at the same time. Each person's text has its own color, a chat sits beside the document, and a slider plays back every change since the first letter. It suits meeting notes, drafts and workshops, because nobody needs an account to join. It is open source under the Apache License 2.0.

## What you can do with Etherpad

- Take meeting notes together: open a pad, send the link, and everyone types at once.
- See who wrote each line, and play back the pad's history to find when a sentence changed.
- Send a read-only link to people who should follow the text but not edit it.
- Import a Word (`.docx`), HTML or text file, and export a pad as Word, PDF, HTML or text.
- Add comments, headings or tables with plugins from the admin page.

## Hosting Etherpad on Fly.io

Etherpad is a Node.js server on one port. It uses WebSockets for live typing and a database for the pads and their history. A pad has no owner to ask for access: anyone who knows its name can open it, so a public server needs pad names that are hard to guess, or a password.

This template runs Etherpad on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the pads in a SQLite database. The launch sets the admin password you choose.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create a pad. For private text, let Etherpad generate the name, because `meeting` is easy to guess.
2. Open `/admin` and sign in as `admin` to manage pads and plugins.
3. Change settings under `[env]` in `fly.toml` and deploy, such as `TITLE` for the site's name. An edit on the admin page's Settings tab is lost when the Machine stops, because that file isn't on the Volume.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open the app while nobody is writing and run `fly ssh sftp get /opt/etherpad-lite/var/etherpad.sq3`. It holds every pad with its history. To keep one pad, export it as an Etherpad file.

## Why run Etherpad on Fly.io

- **Between meetings, you pay only for storage.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The next visit starts it again.
- **Live typing works with no proxy to set up.** Fly Proxy passes WebSockets through and doesn't close idle ones.
- **Every pad and its history are on a Volume encrypted at rest.** Fly.io snapshots it each day and keeps each snapshot for 5 days.

## Questions

### Can I put a password on the whole site?

Yes. Run `fly secrets set USER_PASSWORD=<password>`, add `REQUIRE_AUTHENTICATION = "true"` under `[env]` in `fly.toml`, and deploy. Everyone then signs in with the username `user` and that password before they can open a pad.

### Do plugins survive a deploy?

Yes. Etherpad keeps its list of installed plugins on the Volume and downloads them again each time it starts.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change `PUBLIC_URL`, `SSO_ISSUER`, `ADMIN_REDIRECT` and `USER_REDIRECT` in `fly.toml` to the new address and deploy, or link previews and the sign-in service keep the old one.

### Which files can't it open?

PDF, ODT, RTF and old Word (`.doc`) files need LibreOffice, which Etherpad's official image doesn't include. Save them as `.docx` or text first.

## Links

- [Etherpad website](https://etherpad.org)
- [Etherpad source on GitHub](https://github.com/ether/etherpad)
- [Etherpad docs](https://docs.etherpad.org)
- [Settings for the Docker image](https://docs.etherpad.org/docker.html)
- [Etherpad plugins](https://etherpad.org/plugins)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
