# Monica

[Monica](https://www.monicahq.com) is a personal CRM: it keeps what you know about your family and friends, and reminds you of birthdays. This template runs Monica 4.1.2, the stable release, and its own MariaDB 11.8 database, as containers in one Machine. Both are Docker official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **Three containers on it:** `monica`, `mariadb`, and `cron`, which runs the Monica image's own `cron.sh` to send the reminders, as in [Monica's Compose example](https://github.com/monicahq/docker/blob/main/.examples/full/docker-compose.yml).
- **One volume:** 3 GB at `/var/www/html/storage`, for photos, documents and the database. The web server doesn't serve the database's folder. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `APP_KEY`, which encrypts sessions, `HASH_SALT`, which makes the addresses of your contacts hard to guess, and `DB_PASSWORD`. MariaDB listens only inside the Machine. Six more secrets, `MAIL_*`, wait for your mail server.
- **Two small settings files** in the containers' `files`, in base64. One puts the database on the volume. The other makes Apache read the visitor's address from Fly.io's own header, so faked headers don't get around the limit on wrong passwords.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. The first visitor gets it. After that, nobody else can sign up. The password needs 8 characters, with a capital letter, a number and a symbol.
2. Add a person and their birthday.
3. Set your time zone and the hour for reminders in **Settings**.

To share the account, invite someone under **Settings > Users**. For a separate account, set `APP_DISABLE_SIGNUP` in `fly.toml` to `"false"`, run `fly deploy`, let the person sign up, and set it back.

## Email

Monica sends reminders, invites and password resets when it has a mail server. This command connects yours and restarts the app:

```sh
fly secrets set -a <app> MAIL_MAILER=smtp MAIL_HOST=smtp.example.com MAIL_PORT=587 MAIL_USERNAME=<user name> MAIL_PASSWORD=<password> MAIL_FROM_ADDRESS=monica@example.com
```

To send a test: `fly ssh console -a <app> --container monica -C "php /var/www/html/artisan monica:test-email --email=<your email>"`

## Known limits

- **No email until you connect a mail server.** Reminders show on the dashboard only. Invites and password resets go to the app's logs. See [Email](#email).
- **A reminder that comes due while Monica is off is never sent.** Monica sends it only in the hour you chose, so keep the Machine on.
- **Each deploy takes Monica down for about 50 seconds,** because the database restarts with it.
- **One Machine only.** A second one would be a separate, empty Monica.
- **Never change `DB_PASSWORD`, `APP_KEY` or `HASH_SALT`.** MariaDB reads the password on its first start only, so a new one locks Monica out. A new `HASH_SALT` changes the address of every contact.
- **Uploads stop at 10 MB for each file and 512 MB in all.** `DEFAULT_MAX_UPLOAD_SIZE` (in KB) and `DEFAULT_MAX_STORAGE_SIZE` (in MB) in `[env]` raise that.
- **Each photo has a second address that needs no sign-in.** Its name is long and random, and only people who are signed in can see it.
- **Monica checks for updates once a day.** It sends its makers a random ID, its version and the number of contacts. `CHECK_VERSION = "false"` in `[env]` turns it off.
- **The next version is a preview.** Monica's website shows version 6, with vaults and possessions. This template has version 4.
- Not tested: a real email provider, sync with a real phone, S3 storage, a custom domain, restoring a backup, and the move to version 6.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Monica changes its database when it starts.
- **Update Monica:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Stay on version 4: version 6 is still a preview, and your data moves there with an import.
- **Back up the database:** `fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -h 127.0.0.1 -u monica -p\$MARIADB_PASSWORD monica > /var/www/html/storage/monica.sql'"`, then `fly ssh sftp get /var/www/html/storage/monica.sql -a <app>`.
- **Back up photos and documents:** `fly ssh sftp get -R /var/www/html/storage/app -a <app>`. Monica can also export your account under **Settings > Export data**.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Custom domain:** run `fly certs add <domain>` and point its DNS at the app. Set `APP_URL` in `fly.toml` to the new address, and run `fly deploy`.

## Troubleshooting

- **Locked out, with no email set up.** Ask for a new password on the sign-in page, then run `fly logs -a <app>`. The link in that message is split over several lines: join them, and leave out the `=` at the end of each line. Invites work the same way.
- **Emails don't arrive.** The scheduler hides its errors, so run the test command above.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 46 s |

The first visitor created the account, and a second visitor couldn't sign up. A person, a photo, a contact card, an export and the API worked, and a CardDAV client could read the contact. The scheduler sent a due reminder to a test mail server and planned the next one for a year later. With the command under Email, a password reset arrived there too. After 5 wrong passwords, the visitor had to wait, also with faked address headers. The data stayed after a restart, which took 45 seconds, a redeploy, and an update from 4.0.0. All 704 requests from 10 clients in 22 seconds worked, with 200 MB available.

The logo is [`public/img/monica.svg`](https://github.com/monicahq/monica/blob/32028ce3ce79cef38df5d27a297e5b20680f0065/public/img/monica.svg) from the Monica repo.
