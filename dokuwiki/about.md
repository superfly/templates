DokuWiki is a wiki that keeps every page as a plain text file, with no database. It suits handbooks, manuals and notes that must stay readable for years, because any text editor can open the pages. It is open source under the GPL-2.0 license.

## What you can do with DokuWiki

- Write a team handbook, sorted into namespaces, which work like folders.
- Compare any two versions of a page, see who changed what, and bring an old version back.
- Give a group read or write access to one namespace or page, so staff notes and public docs share one wiki.
- Add features such as a visual editor or a blog from the Extension Manager.
- Write in Markdown: choose it as the wiki syntax flavor in the settings.

## Hosting DokuWiki on Fly.io

DokuWiki is a PHP app that needs a web server and a folder it can write to. The folder holds the pages, old versions, uploads, users, settings and plugins, so losing it loses the wiki.

This template runs DokuWiki on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. The official image keeps DokuWiki's own code apart from your files, so an update replaces the program and leaves your pages and plugins in place.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/install.php` right away and fill in the admin, which DokuWiki calls the superuser. Until you save, anyone who opens the URL can.
2. Before you press Save, change the access policy: the installer runs only once. It starts as Open Wiki, where anyone on the internet can write. Public Wiki lets everyone read, and Closed Wiki needs an account. For a private wiki, also change the preselected Creative Commons license.
3. Leave "Allow users to register themselves" off: it emails the password, and no mail server is set up. Add people under Admin > User Manager and type a password for each.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open the wiki to start the Machine. Run `tar czf /tmp/wiki.tgz -C / storage` in `fly ssh console`, then `fly ssh sftp get /tmp/wiki.tgz`.

## Why run DokuWiki on Fly.io

- **A wiki that nobody is reading costs only its storage.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The next reader starts it again.
- **Files are all there is to look after.** Pages, users and plugins are on one Volume, encrypted at rest. Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Can two people edit a page at the same time?

No. DokuWiki locks a page for up to 15 minutes while someone edits it, and saves drafts as they type. For live writing together, look at Etherpad or HedgeDoc.

### I lost the admin password and have no email. What now?

Open the wiki to start the Machine, then make a second admin in `fly ssh console`: `su www-data -s /bin/sh -c "php /var/www/html/bin/plugin.php usermanager add rescue <email> Rescue admin,user <password>"`. Sign in as `rescue`, set a new password for the old admin in the User Manager, then delete `rescue`.

### How do I turn on email?

Install the SMTP plugin from the Extension Manager and enter your mail server in the Configuration Settings. Password resets and change notices need it.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. DokuWiki takes its address from each request, so there is nothing to change in the wiki unless you filled in the `baseurl` setting.

## Links

- [DokuWiki website and docs](https://www.dokuwiki.org)
- [DokuWiki source on GitHub](https://github.com/dokuwiki/dokuwiki)
- [The official DokuWiki image](https://github.com/dokuwiki/docker)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
