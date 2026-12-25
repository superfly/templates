# BookStack

[BookStack](https://www.bookstackapp.com) is a wiki for teams that keeps pages in books, and books on shelves. This template runs BookStack 26.12.1 and its own MariaDB 11.8 database, as two containers in one Machine. Both images are from LinuxServer.io, whose BookStack image is listed in [BookStack's docs](https://www.bookstackapp.com/docs/admin/installation/).

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/config`, for the database, pictures, attachments and themes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `APP_KEY`, which protects sessions and two-factor codes, and `DB_PASSWORD`. MariaDB listens only inside the Machine.
- **Five mail settings,** also as secrets, with BookStack's default values until you connect a mail server.
- **One setting that differs from BookStack's default:** `STORAGE_TYPE = "local_secure"`. A picture needs a sign-in, the same as the page it is on. By default, anyone with a picture's address can open it.
- **One open port on the private network:** the image always starts memcached, a cache that BookStack doesn't use here. Other apps in your Fly.io organization can reach it on port 11211 without a password. It holds none of your data.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/my-account/auth` right after the deploy. Sign in as `admin@admin.com` with the password `password`, and set your own password. Until you do, anyone who knows BookStack's default login can sign in.
2. Open **Profile** in the same menu, and set your own email. It replaces `admin@admin.com` as the login.
3. Create a shelf, a book and a page.

Registration is closed. Add people under **Settings > Users**, or open registration under **Settings > Registration**. To let everyone read the wiki, turn on **Allow public access** under **Settings > Features & Security**.

## Known limits

- **Each deploy takes the wiki down for about 30 seconds,** because the database restarts with BookStack.
- **One Machine only.** A second one would be a separate, empty wiki.
- **Never change `DB_PASSWORD` or `APP_KEY`.** MariaDB reads the password on its first start only, so a new one locks BookStack out. A new key locks out everyone who uses two-factor codes.
- **No email until you connect a mail server.** Invites, password resets and page notifications need it. See [Email](#email).
- **Uploads can be up to 50 MB.** `FILE_UPLOAD_SIZE_LIMIT` in `[env]` raises that to at most 100, the web server's own limit.
- **Drawings use diagrams.net.** The editor loads from that website, and the drawing is saved in your wiki.
- Not tested: port 587 with TLS, single sign-on, S3 storage, a custom domain, and a large wiki.

## Email

Set your mail server's values with one command, and the app restarts with them:

```
fly secrets set -a <app> MAIL_HOST=<server> MAIL_PORT=587 MAIL_USERNAME=<user> MAIL_PASSWORD=<password> MAIL_FROM=<address>
```

Then open **Settings > Maintenance** and choose **Send test email**. It goes to the address in your profile. Port 465 works too. [BookStack's email guide](https://www.bookstackapp.com/docs/admin/email-webhooks/) lists more settings.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. BookStack changes its database when it starts.
- **Update BookStack:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read [the update notes](https://www.bookstackapp.com/docs/admin/updates/) first.
- **Back up the database:** `fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -u root bookstack > /config/backups/bookstack.sql'"`, then `fly ssh sftp get -R /config/backups -a <app>`.
- **Back up the files:** `fly ssh sftp get -R /config/www -a <app>`. Keep a copy of the key too: `fly ssh console -a <app> -C "printenv APP_KEY"`.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Custom domain:** run `fly certs add <domain>` and point its DNS at the app. Set `APP_URL` in `fly.toml` to the new address, and run `fly deploy`. Then change the links in your pages: `fly ssh console -a <app> --container bookstack -C "php /app/www/artisan bookstack:update-url https://<app>.fly.dev https://<domain> --force"`.

## Troubleshooting

- **Locked out.** Make a new admin: `fly ssh console -a <app> -C "php /app/www/artisan bookstack:create-admin --email=<email> --name=<name> --generate-password"`. It prints the password.
- **A setting in `/config/www/.env` does nothing.** The settings in `fly.toml` and the secrets win over that file.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 47 s |

The default login stopped working after the password and email change. A shelf, a book, a page with a picture, the search and a PDF of the book worked. A visitor who wasn't signed in got the sign-in page for all of them, the picture included. After 7 wrong passwords, the right one was refused for a while too, and the audit log had the visitor's own address. Everything stayed after a restart, which took 20 seconds, and a redeploy. All 414 requests from 10 clients in 20 seconds worked, with 227 MB available. An update from 26.09.3 took 29 seconds and kept the page and the picture. After the one email command, a test mail and a password reset reached a mail server that asks for a password, on port 587 without TLS and on port 465 with it.

The logo is [`public/icon.png`](https://github.com/BookStackApp/BookStack/blob/173fd868bc41f676d291984c444b8acca4537c36/public/icon.png) from the BookStack repo.
