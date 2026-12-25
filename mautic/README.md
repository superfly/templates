# Mautic

[Mautic™](https://www.mautic.org) is open source marketing automation: email campaigns, forms, landing pages, contact tracking and lead scores. This template runs the official image, version 7.2.4, as three containers for the website, the scheduled jobs and the queue, with its own MariaDB 11.8 database next to them in one Machine.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on.
- **One volume:** 5 GB at `/var/www/html/config`, for the settings, the database, uploaded images and files, your themes and plugins, and Mautic's log. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `MAUTIC_DB_PASSWORD` and `MARIADB_ROOT_PASSWORD`.
- **Two fixed ones,** `ROLE_CRON` and `ROLE_WORKER`. They tell two of the containers which job to do. The image sets that value itself, and only a secret can replace it. Don't change them.
- **Five small settings files,** in base64 in `containers.json`:
  - `paths_local.php` keeps uploaded images, files and themes on the volume, and copies your plugins from there into Mautic at each start. With plugins, Mautic's cache is on the volume too, because building it at each start uses up the Machine's burst CPU. It also puts the database password back in the settings, because the installer saves an empty one when you leave its field empty.
  - `fly.conf` tells Apache that visitors come over HTTPS, and takes their address from Fly Proxy's `Fly-Client-IP` header. Mautic would otherwise believe any address that a visitor sends.
  - `cron` is the schedule below.
  - `supervisord.conf` runs two email workers and one for visits. Each starts again every minute, so it always has your latest mail settings.
  - `fly.cnf` puts MariaDB's files on the volume and keeps it on `127.0.0.1`.

## Monthly cost

About $14.14 in Ashburn (`iad`): $13.39 for the Machine and $0.75 for the volume. Outbound data and your mail provider are extra.

## First sign-in

1. Open `https://<app>.fly.dev/installer` right away. Until the installer is done, anyone who opens the address can take the site.
2. Choose **Next Step** on the first page. On **Database Setup**, change nothing, and choose **Next Step** again.
3. Choose your admin username, password and email. Then sign in.

The scheduled jobs and the queue start by themselves when the installer is done, and the installer closes.

## Connect your mail server

Mautic writes the email, and a provider such as Amazon SES, Postmark, Mailgun or Brevo delivers it.

1. Open **Settings** (the gear), **Configuration**, **Email Settings**.
2. Set the name and address that your email comes from.
3. Enter your provider's SMTP host, port (587 or 465), user and password, and save. Then choose **Send test email**.

The queue uses new settings within a minute, with no restart.

## What runs when

| Job | When |
|---|---|
| Email and visits in the queue | At once |
| Scheduled segment emails | Every 5 minutes |
| CSV imports, contact exports and scheduled reports | Every 5 minutes |
| Segments, then campaigns | Every 15 minutes |

A segment email goes to the people who are in the segment at its start time. So give a new segment 15 minutes to fill before the email starts.

## Add themes and plugins

They are on the volume, so they stay after a restart, a deploy and an update. Choose ones that support Mautic 7: a page that uses an older theme can show an error.

**A theme:** open **Settings**, **Themes**, and upload its ZIP file. You can use it at once.

**A plugin:**

1. Unpack its ZIP file on your computer. Give the folder the plugin's own name, which is the name of the `...Bundle.php` file in it, such as `LeuchtfeuerHousekeepingBundle`.
2. Copy the folder to the volume, and restart:

   ```
   fly ssh sftp put -a <app> --container mautic -R <plugin> /var/www/html/config/plugins/<plugin>
   fly apps restart <app>
   ```
3. Open **Settings**, **Plugins**, and choose **Install/Upgrade Plugins**.

To remove a plugin, delete its folder with `fly ssh console -a <app> --container mautic -C "rm -r /var/www/html/config/plugins/<plugin>"`, and restart.

## Known limits

- **A plugin that needs extra Composer packages won't load.** Its page or its `composer.json` lists them under `require`, next to `php` and `mautic/core-lib`.
- **A restart or deploy takes the site down for about 40 seconds.** The first one after you add or remove a plugin takes about a minute.
- **One Machine only.** A second one would start with its own empty database.
- **Many people sending the same form in the same second** can block each other in the database, and a few of them get an error page.
- **Three wrong passwords** lock that sign-in for 30 minutes.
- Not tested: a real mail provider, reading bounces from a mailbox, text messages, CRM plugins, a custom domain and an update to a version after 7.2.4.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up the database:** this saves all of it on your computer.

  ```
  fly ssh console --container mariadb -C "sh -c 'mariadb-dump -u root -p\$MARIADB_ROOT_PASSWORD --single-transaction mautic'" > mautic.sql
  ```

  The settings and uploads are files, so copy them too: `fly ssh sftp get --container mautic /var/www/html/config/local.php` and `fly ssh sftp get --container mautic -R /var/www/html/config/media`. Do the same for `/var/www/html/config/plugins`, and for each theme that you uploaded, such as `/var/www/html/config/themes/<theme>`. `local.php` holds passwords and the key that Mautic encrypts with, so keep it safe.
- **Restore the database:** `fly ssh console --container mariadb -C "sh -c 'mariadb -u root -p\$MARIADB_ROOT_PASSWORD mautic'" < mautic.sql`.
- **Update Mautic:** back up first, and check that your plugins support the new version. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. All three Mautic containers use that line. A new tag with the old digest deploys the old version. Mautic updates its database when it starts.
- **Compare the worker's settings on each update.** The template replaces the image's `/etc/supervisor/conf.d/supervisord.conf` with its own copy. Read the new image's file with `docker run --rm --entrypoint cat <image> /etc/supervisor/conf.d/supervisord.conf`, and copy over anything new.
- **Update MariaDB:** change its `image` line in `containers.json`, and stay on version 11.8. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change **Site URL** under **Configuration**, **System Settings**, because links in your emails use it.

## Troubleshooting

- **An email says it was sent but didn't arrive.** Check the mail settings first. Mautic tries each email 4 times, then keeps it. When the settings are right, this sends everything it kept:

  ```
  fly ssh console --container worker -C "su -s /bin/sh www-data -c 'php /var/www/html/bin/console messenger:failed:retry --force'"
  ```
- **The reason for a failed email** is in the worker's log, which exists once something went wrong and starts empty after each deploy: `fly ssh console --container worker -C "sh -c 'tail -n 20 /var/www/html/var/logs/prod-*.php'"`.
- **Every page shows an error after you add a plugin.** The plugin doesn't fit this version of Mautic. Remove its folder and restart, as above.
- **You lost the admin password.** Use **Forgot your password?** on the sign-in page. It needs a working mail server.
- **Imports or big sends are slow.** Give the Machine more memory: change `memory` in `fly.toml` and run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 15 s |
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 10 s |

The installer ran in a browser with nothing changed on the database page, and afterwards its address led to the sign-in page. The session cookie has the Secure flag. The schedule sent a segment email by itself, and a test mailbox got all 50. An import of 400 contacts and an export ran from the schedule too. With the mail server down, all 20 emails were kept, and one command sent them later. A form and two visits were saved with the visitor's real address, also when the visitor sent a fake one. Another Machine in the organization couldn't reach the database. An update from 7.2.3 kept the contacts, emails, forms and pages. A theme and two free plugins from other makers stayed after a restart and a deploy, and the scheduled jobs ran with the plugins loaded. After a restart, the contacts and an uploaded image were the same, and deleted tables came back from the backup. 20 people at once opened pages and sent forms for 45 seconds. Half of the 537 answers took under 1.5 seconds, and 8 forms sent in the same second got an error page.

The logo is [`Mautic_Logo_LB.png`](https://mautic.org/wp-content/uploads/2020/03/Mautic_Logo_LB.png) from [Mautic's brand page](https://mautic.org/about/brand-logos-graphics/), unchanged. Mautic™ is a trademark of the Mautic project of the Open Source Collective.
