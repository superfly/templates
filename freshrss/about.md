FreshRSS is an RSS reader you host yourself. It follows websites, blogs and podcasts, collects their new articles, and keeps what you have read in sync between your browser and your phone. It is free and open source under the AGPL-3.0 license, with no cost per account.

## What you can do with FreshRSS

- Read the blogs, news sites and release feeds you follow in one place, with categories, labels and search.
- Bring your subscriptions from another reader with an OPML file, and take them out the same way.
- Read on your phone in an app such as Capy Reader or Read You on Android, or Reeder Classic or lire on iPhone.
- Follow a page that has no feed: FreshRSS can build one from the page with XPath rules.
- Give family or teammates their own accounts and feeds.

## Hosting FreshRSS on Fly.io

FreshRSS is a PHP app on an Apache web server, with a scheduled job next to it that fetches the feeds. It needs little: the project tested it on a first-generation Raspberry Pi with 150 feeds and 22,000 articles.

This template runs FreshRSS on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the accounts, settings and SQLite databases. The first start installs FreshRSS and makes the user `admin`, so there is no setup wizard.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. There is no sign-up page. FreshRSS doesn't limit wrong passwords, so pick a long one under Profile.
2. Open Subscription management to add a feed, or Import / export to load an OPML file.
3. For a phone app, tick "Allow API access" under Administration > Authentication, and set an API password in Profile. In the app, enter `https://<app>.fly.dev/api/greader.php`, your username and the API password.
4. For your own domain, run `fly certs add <domain>` and point its DNS at the app. Then, in `fly ssh console`, run `cd /var/www/FreshRSS && ./cli/reconfigure.php --base-url https://<domain> && ./cli/access-permissions.sh`. Until then, FreshRSS gives out links with the fly.dev address.
5. For a backup, run `cd /var/www/FreshRSS && ./cli/db-backup.php` in `fly ssh console`. It saves a `backup.sqlite` for each user. Then copy the folder with `fly ssh sftp get -R /var/www/FreshRSS/data`.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io keeps snapshots for 5 days. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run FreshRSS on Fly.io

- **Feeds arrive while you're away.** The Machine stays on, so the fetch job runs with no page open.
- **Some sites can push to it.** The app has a public HTTPS address, which WebSub needs. WordPress.com and Medium blogs can then send new posts without waiting for the next fetch.
- **Your reading history is encrypted at rest.** Subscriptions, articles and stars are on the Volume.

## Questions

### How often does FreshRSS fetch my feeds?

The job runs every 20 minutes, but by default it fetches each feed at most about once an hour. To change that, set "Do not automatically refresh more often than" under Configuration > Archiving, or in one feed's settings.

### Why do old articles disappear?

By default FreshRSS keeps articles for 3 months, and at most 200 for each feed. Favorites and labeled articles stay, but unread ones don't. Change the limits under Configuration > Archiving.

### I forgot the admin password. How do I reset it?

In `fly ssh console`, run `cd /var/www/FreshRSS && ./cli/update-user.php --user admin --password '<new password>' && ./cli/access-permissions.sh`. The second command gives the files back to the web server, and the old password can work for a few seconds more.

### Can I install extensions?

Yes, but the default folder isn't on the Volume, so a deploy empties it. Set `THIRDPARTY_EXTENSIONS_PATH = "/var/www/FreshRSS/data/extensions"` under `[env]` in `fly.toml`, run `fly deploy`, and put the extensions there.

## Links

- [FreshRSS website](https://freshrss.org)
- [FreshRSS source on GitHub](https://github.com/FreshRSS/FreshRSS)
- [Phone apps and the API](https://freshrss.github.io/FreshRSS/en/users/06_Mobile_access.html)
- [Backup](https://freshrss.github.io/FreshRSS/en/admins/05_Backup.html)
- [WebSub](https://freshrss.github.io/FreshRSS/en/users/WebSub.html)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
