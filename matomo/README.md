# Matomo

[Matomo](https://matomo.org) is open source web analytics on your own server, and people use it in place of Google Analytics. This template runs Matomo 6.0.1 and its own MariaDB 11.8 database, as two containers in one Machine. Both are Docker official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 5 GB at `/var/www`, for Matomo with its settings and plugins (`html`) and the database (`mysql`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `MARIADB_PASSWORD`, which Matomo uses, and `MARIADB_ROOT_PASSWORD`. MariaDB listens only inside the Machine.

Destroying the app also destroys the volume.

## Monthly cost

About $7.45 in Ashburn (`iad`): $6.70 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy, **before you share the address**. Until the setup is done, anyone who opens it can make the superuser.
2. Choose **Next** through the first pages. On **Database Setup**, keep the values that are there. Matomo fills them in from the app's settings.
3. Make the superuser with a login, a password and an email address. Then enter your website's name, address and time zone.
4. Copy the tracking code into every page of your site, just before `</head>`. For WordPress and other site builders, use a [Matomo integration](https://matomo.org/integrate/) instead.
5. Choose **Next**, then press **Continue to Matomo** on the last page. Until you do, the setup stays open: anyone who opens the address can delete the tables, and Matomo counts no visits.

The last page has two options that are on: visitor locations, and hiding the last part of each visitor's IP address. Keep the second one on unless you know that you need full addresses.

## Optional settings

- **Email,** for password resets and scheduled reports: the image has no mail server. In Matomo, open **Administration > System > General settings** and fill in the SMTP server. **Without email, nobody can reset a lost password.**
- **More people:** add them in **Administration > System > Users**. Nobody can sign up.
- **Heatmaps, funnels, A/B tests and some other menu items** are paid plugins from Matomo's Marketplace. The menu shows them before you buy.

## Known limits

- **Matomo makes a report when you open it.** That is its default, and it needs no scheduled job. When reports get slow, usually past a few hundred visits a day, make them on a schedule. See the next section.
- **Each deploy stops Matomo for about 15 seconds.** Visits in that time aren't counted.
- **One Machine only.** A second one would be a separate, empty Matomo.
- **1 GB fits a small site.** Matomo's [sizing guide](https://matomo.org/faq/on-premise/matomo-requirements/) starts at 2 GB. Ten callers that sent visits without a pause got about 24 a second with no errors, and left about 270 MB free.
- **Ad blockers stop Matomo's script** for some visitors, as they do for other analytics.
- **Never change `MARIADB_PASSWORD` or `MARIADB_ROOT_PASSWORD`.** MariaDB reads them on its first start only, so a new one locks Matomo out.
- Not tested: real mail, paid plugins and the Google Analytics import.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update Matomo in the browser.** Matomo lives on the volume, so a newer image doesn't change it. The superuser presses **Update Automatically** when Matomo offers a new version, which brings the new files. If that version also needs a database upgrade, Matomo shows an **Upgrade Matomo** button: press it too. The app stays online, apart from a few seconds while the new files arrive. Matomo advises a command for a large database, because the browser can stop waiting:

  ```
  fly ssh console -a <app> --container matomo -C "su -s /bin/sh www-data -c 'php /var/www/html/console core:update --yes'"
  ```

- **Back up first:** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update PHP, Apache or MariaDB:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, or for `mariadb` in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Your own copy:** make a dump, then copy it off with the settings file. Visitors can't open the dump.

  ```
  fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -u matomo -p\"\$MARIADB_PASSWORD\" matomo > /var/www/matomo.sql'"
  fly ssh sftp get /var/www/matomo.sql -a <app>
  fly ssh sftp get /var/www/html/config/config.ini.php -a <app>
  ```

- **Make reports on a schedule:** run this each hour from a scheduler you already use. Then, in **General settings**, turn off archiving when reports are viewed from the browser.

  ```
  fly ssh console -a <app> --container matomo -C "su -s /bin/sh www-data -c 'php /var/www/html/console core:archive'"
  ```

- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. In **General settings**, add the domain under **Trusted Matomo Hostname**. Then copy the tracking code again and replace the old one on your sites.

## Troubleshooting

- **"Matomo is accessed from an untrusted hostname".** Matomo doesn't know the address you opened. Sign in at `https://<app>.fly.dev` and add the new one, as above.
- **All visits come from one place.** The Apache setting that passes on each visitor's address is gone from the `matomo` container. Don't remove its `files` entry.
- **The site answers with a database error.** MariaDB isn't running or has another password. Its reason is in `fly logs -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | `fly launch --template`, development build | `iad` | 44 s |

The setup made the superuser and a website, and a second visit to the setup was refused. A page with the tracking code sent visits from a real browser, the Pages report showed them, and Matomo stored the visitor's own address. The visits survived a restart, an image update of each container, and an update of Matomo from 5.14.3 to 6.0.1 with its database upgrade, done with the two buttons while the health check kept passing. The dump and the settings file copied off, and the archive command ran.

The logo is [`applogo_732.png`](https://github.com/matomo-org/matomo/blob/6.0.1/plugins/CoreHome/images/applogo_732.png) from Matomo's repo.
