# Snipe-IT

[Snipe-IT](https://snipeitapp.com) tracks an organization's laptops, phones, licenses and accessories, and who has each one. This template runs Snipe-IT v8.8.7 with its own MariaDB 11.8, as two containers in one Machine. Both images come from the apps' makers or Docker's official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 5 GB at `/var/lib/snipeit`, for the database (`mysql`), photos and files (`data`), backups (`dumps`) and the API's keys (`keys`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `APP_KEY`, which encrypts sign-in cookies, two-factor secrets and encrypted fields, `MARIADB_PASSWORD`, which Snipe-IT uses, and `MARIADB_ROOT_PASSWORD`. MariaDB listens only inside the Machine.
- **Five mail settings,** also as secrets, with placeholder values until you connect a mail server.

Destroying the app also destroys the volume.

## Monthly cost

About $4.44 in Ashburn (`iad`): $3.69 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/setup` right after the deploy. The first page checks the setup, and each line should be green. Choose the button at the bottom to go on. Until you finish, anyone who opens the site can make the admin account.
2. Create your admin account, with a password of 8 characters or more. The setup closes after that.
3. Connect a mail server before you invite people: see below. Until you do, Snipe-IT sends no email and shows no error, even when somebody asks for a password reset.

Nobody can sign up. Add people under **People**, by hand, from a CSV file or from LDAP.

## Known limits

- **Each deploy takes the site down for about 20 seconds,** because the database restarts with Snipe-IT.
- **One Machine only.** A second one would be a separate, empty Snipe-IT.
- **512 MB fits a small team.** With 1,000 assets, a page took about half a second. With 10 people loading pages at the same moment, some took 6 seconds, with no errors. For a larger team, set `memory = "1gb"` in `fly.toml` and run `fly deploy`: about $7.45 a month.
- **Never change `APP_KEY`, `MARIADB_PASSWORD` or `MARIADB_ROOT_PASSWORD`.** A new `APP_KEY` makes encrypted fields and two-factor secrets unreadable. MariaDB reads its two on its first start only, so a new one locks Snipe-IT out.
- **No network discovery.** Snipe-IT has no agent that finds computers. It can sync from a device manager, or take assets from a CSV file or its API.
- Not tested: real mail, LDAP, SAML, the device sync, a custom domain, and an upgrade.

## Email

Snipe-IT uses port 587 with TLS. Set all five values at once, and the app restarts with them:

```
fly secrets set -a <app> MAIL_MAILER=smtp MAIL_HOST=<server> MAIL_USERNAME=<user> MAIL_PASSWORD=<password> MAIL_FROM_ADDR=<address>
```

Then open **Admin Settings > General Settings** and choose **Send Test**. For another port, change `MAIL_PORT` under `[env]` in `fly.toml` and run `fly deploy`.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** under **Admin Settings > Backups & Restore**, choose **Generate Backup**, then download the file. It holds the database, photos and files. Snipe-IT also makes one each week. Backups stay on the volume, so keep a copy elsewhere. Snipe-IT removes the oldest ones when all of them together pass 2 GB (`BACKUP_PURGE_OLDEST_AT_MEGS`).
- **Restore:** on the same page, choose the orange button next to a backup. Snipe-IT saves a copy of the current data first, puts the backup in its place and signs everyone out. You can upload a backup of up to 100 MB there (`PHP_UPLOAD_LIMIT`).
- **Keep a copy of `APP_KEY` with your backups.** Without it, a restored Snipe-IT can't read encrypted fields. `fly ssh console --container snipe-it -C "printenv APP_KEY"` shows it. Store it like a password.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update Snipe-IT:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Snipe-IT changes its database when it starts.
- **Update MariaDB:** take a snapshot first, then change the version and the digest on its `image` line in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch, and run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `APP_URL = "https://<domain>"` under `[env]` in `fly.toml` and run `fly deploy`. Print new QR labels after that, because old ones open the old address.

## Troubleshooting

- **You lost the admin password and have no mail server.** Make a second admin with `fly ssh console --container snipe-it`, then `cd /var/www/html && php artisan snipeit:create-admin --first_name=<name> --last_name=<name> --email=<email> --username=<name> --password=<password>`. Sign in with it, and set a new password for the first one under **People**.
- **The log repeats `mktemp: failed to create directory via template '/run/lock/apache2'`.** `APACHE_ENVVARS` is gone from `fly.toml`. Fly.io starts each container with an empty `/run`, so Apache needs another place for its lock folder.
- **`Could not reliably determine the server's fully qualified domain name`** in the log is normal.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 6 s |
| Dec 25, 2026 | v0.5.42 | `iad` | 1 min 3 s |

The setup made the admin and then closed. An asset with a photo, checked out to a person, survived a restart and a redeploy. The activity report showed the visitor's own address, 1,000 assets came in from a CSV file, the mail settings reached Snipe-IT after `fly secrets set`, and a backup copied off the volume. MariaDB refused connections without the password. A restore in the browser brought back the data and a deleted picture, also from a 5 MB file that was downloaded and uploaded again. A 12-megapixel photo saved, and the cleanup removed only the oldest backup above 2 GB.

The logo is [`snipe-logo-bug.png`](https://github.com/grokability/snipe-it/blob/8593df3a7e6955cac1b47fce1833e568c68d1113/public/img/snipe-logo-bug.png) from the Snipe-IT repo, on a square canvas and scaled up.
