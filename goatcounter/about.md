GoatCounter is web analytics that counts visits without cookies. It shows which pages people read, where they came from, and which browsers, countries and screen sizes they use. You add one small script to your site, or a tracking pixel for readers without JavaScript. It is open source under a slightly modified EUPL 1.2 license.

## What you can do with GoatCounter

- See which posts people read this week, and which site, search engine or newsletter sent them.
- Count clicks on a download button or an outbound link with one HTML attribute.
- Show each page's view count to your readers, once you allow it in the settings.
- Count a site with no script at all, by importing its web server logs.
- Keep the dashboard to yourself, share it with a secret link, or open it to everyone.

## Hosting GoatCounter on Fly.io

GoatCounter is one Go program with a SQLite database. It also supports PostgreSQL, which its author recommends for sites with millions of pageviews.

This template runs GoatCounter on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. A visit that can't reach it isn't counted.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create your site and account right away. Until you do, anyone who opens the URL can. Keep the domain in the form: it's GoatCounter's, not your website's. After that, add people under Settings > Users.
2. Copy the script the dashboard shows into every page of your site.
3. To email password resets and reports, set `GOATCOUNTER_EMAIL_FROM` under `[env]`, then run `fly secrets set GOATCOUNTER_SMTP=smtp://<user>:<password>@<host>:587` and `fly deploy`.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. GoatCounter updates its database when a new version starts.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, open `fly ssh console` and run:

   ```
   goatcounter db query -db sqlite+/home/goatcounter/goatcounter-data/db.sqlite3 -format=exec "vacuum into '/tmp/stats.sqlite3'"
   ```

   Then run `fly ssh sftp get /tmp/stats.sqlite3` on your computer. Delete the old copy before you make the next one.

## Why run GoatCounter on Fly.io

- **Visitors are counted one by one.** Fly.io passes on each visitor's address, and GoatCounter reads it to tell visitors and countries apart.
- **Nothing loads from goatcounter.com.** The script and every count use your app's address. Some ad blockers still block the count.
- **Your visit history is on an encrypted disk.** The database is on a Volume encrypted at rest.

## Questions

### Does GoatCounter need a cookie banner?

It sets no cookies for your visitors. To count unique visits, it keeps each visitor's address and browser in memory until 8 hours after their last visit. At a restart it saves them in its database, and deletes them once it is up again. Its author thinks it probably needs no GDPR consent notice, but says he isn't a lawyer.

### Can I track more than one website?

Yes. Add a site under Settings > Sites. Each site needs its own domain: run `fly certs add <domain>` and point its DNS at the app. If two websites share one GoatCounter site, their pages mix, because it stores the path and not the domain.

### How do I use my own domain?

Run `fly certs add <domain>`, point its DNS at the app, and set the domain under Settings > Domain settings. Then update the script on your pages, so they send visits to the new address.

### What if I forget my password without a mail server?

Ask for a reset on the sign-in page. With no mail server set, GoatCounter prints the email in its log, and `fly logs` shows the link.

### How long does it keep statistics?

Forever, unless you set a limit under Settings > Tracking.

## Links

- [GoatCounter website](https://www.goatcounter.com)
- [GoatCounter source on GitHub](https://github.com/arp242/goatcounter)
- [GoatCounter help](https://www.goatcounter.com/help)
- [How GoatCounter counts visitors](https://www.goatcounter.com/help/sessions)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
