linkding is a bookmark manager you host yourself. It keeps your links in one searchable list with tags and notes, and saves new ones from a browser extension or your phone. It is open source under the MIT license, with no charge per user.

## What you can do with linkding

- Save the page you are on with the extension for Firefox or Chrome, or a bookmarklet elsewhere. linkding fills in the title and description.
- Find a link again by words and tags, with `and`, `or` and `not`.
- Save from an Android phone's share menu after you install linkding as an app from the browser. On an iPhone, use a shortcut or an app from its community.
- Mark links to read later, and let rules tag new bookmarks by their address.
- Share chosen bookmarks with other users, or on a public page with an RSS feed.

## Hosting linkding on Fly.io

linkding is a Python app with a small background worker. It keeps everything in one data folder: a SQLite database, site icons, preview images and pages you upload. linkding accepts sign-ins only from the addresses in its settings.

This template runs linkding on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. The launch creates the admin with the name and password you enter, and lists the app's fly.dev address as trusted.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in, then install the extension from Settings > Integrations. It asks for the app's address and an API token, which you create on that page.
2. To bring your bookmarks over, export them from your browser as an HTML file and import it under Settings.
3. Use a long password, because linkding doesn't limit sign-in attempts. Keep the launch username: if you rename or delete that user, linkding creates it again with the launch password at its next start.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open linkding so the Machine runs, then run `cd /etc/linkding && .venv/bin/python manage.py full_backup /tmp/linkding.zip` in `fly ssh console`. Copy it off with `fly ssh sftp get /tmp/linkding.zip`. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.

## Why run linkding on Fly.io

- **Idle time costs only storage.** The Machine stops between saves. The next page view or save from the extension starts it again, so that one waits a moment.
- **Your phone and every browser reach the same list.** The app has a public HTTPS address, which the extension and the share menu need.
- **Your bookmarks sit on an encrypted disk.** Bookmarks, notes and API tokens are on a Volume encrypted at rest.

## Questions

### Can other people sign up or see my bookmarks?

No. There is no sign-up, and you add people under Users at `/admin`. Strangers see only bookmarks that a user shared after turning on public sharing.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then add `,https://<domain>` to the end of `LD_CSRF_TRUSTED_ORIGINS` in `fly.toml` and run `fly deploy`. Without that, sign-in on the domain fails with a 403 error.

### Does linkding save a copy of the page?

Not by itself in this setup. The SingleFile browser extension can upload a copy, or you can turn on Internet Archive snapshots in the settings. linkding's `-plus` image makes copies on the server, and its docs ask for at least 1 GB of memory.

### How do I reset a forgotten password?

Open linkding so the Machine runs. In `fly ssh console`, run `cd /etc/linkding && .venv/bin/python manage.py changepassword <username>`.

## Links

- [linkding website and docs](https://linkding.link)
- [linkding source on GitHub](https://github.com/sissbruecker/linkding)
- [linkding browser extension](https://linkding.link/browser-extension/)
- [Phone apps and other community projects](https://linkding.link/community/)
- [linkding backups](https://linkding.link/backups/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
