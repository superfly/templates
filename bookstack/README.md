# BookStack

[BookStack](https://www.bookstackapp.com) is a wiki for teams that keeps pages in books, and books on shelves. This template runs BookStack 26.12.1 and its own MariaDB 11.8 database, as two containers in one Machine. Both images are from LinuxServer.io, whose BookStack image is listed in [BookStack's docs](https://www.bookstackapp.com/docs/admin/installation/).

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/config`, for the database, pictures, attachments and themes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `APP_KEY`, which protects sessions and two-factor codes, and `DB_PASSWORD`. MariaDB listens only inside the Machine.
- **One setting that differs from BookStack's default:** `STORAGE_TYPE = "local_secure"`. A picture needs a sign-in, the same as the page it is on. By default, anyone with a picture's address can open it.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/my-account/auth` right after the deploy. Sign in as `admin@admin.com` with the password `password`, and set your own password. Until you do, anyone who knows BookStack's default login can sign in.
2. Open **Profile** in the same menu, and set your own email. It replaces `admin@admin.com` as the login.
3. Create a shelf, a book and a page.

Registration is closed. Add people under **Settings > Users**, or open registration under **Settings > Registration**. To let everyone read the wiki, turn on **Allow public access** under **Settings > Features & Security**.

## Known limits

- **Each update takes the wiki down for about 30 seconds,** because the database restarts with BookStack.
- **One Machine only.** A second one would be a separate, empty wiki.
- **Never change `DB_PASSWORD` or `APP_KEY`.** MariaDB reads the password on its first start only, so a new one locks BookStack out. A new key locks out everyone who uses two-factor codes.
- **No email until you set it up.** Invites, password resets and page notifications need it.
- **Uploads can be up to 50 MB.** `fly machine update <machine id> -a <app> --env FILE_UPLOAD_SIZE_LIMIT=100` raises that to 100, the web server's own limit.
- **Drawings use diagrams.net.** The editor loads from that website, and the drawing is saved in your wiki.
- Not tested: email, single sign-on, S3 storage, a custom domain, and a large wiki.

## Update and back up

- **After a dashboard launch, change the app with `fly machine update`.** `fly deploy` also needs the template's `containers.json`, which isn't public yet, and `fly config save` doesn't write it. `fly machine list -a <app>` shows the machine ID. The commands below keep every setting they don't name.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. BookStack changes its database when it starts.
- **Update BookStack:** `fly machine update <machine id> -a <app> --container bookstack --image lscr.io/linuxserver/bookstack:<version>`. Read [the update notes](https://www.bookstackapp.com/docs/admin/updates/) first.
- **Back up the database:** `fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -u root bookstack > /config/backups/bookstack.sql'"`, then `fly ssh sftp get -R /config/backups -a <app>`.
- **Back up the files:** `fly ssh sftp get -R /config/www -a <app>`. Keep a copy of the key too: `fly ssh console -a <app> -C "printenv APP_KEY"`.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Email:** run `fly ssh console -a <app> --container bookstack`, then `nano /config/www/.env`, and fill in the lines that start with `MAIL_`. Then run `fly machine restart <machine id> -a <app>`. [BookStack's email guide](https://www.bookstackapp.com/docs/admin/email-webhooks/) explains the values.
- **Custom domain:** run `fly certs add <domain> -a <app>`, point its DNS at the app, and run `fly machine update <machine id> -a <app> --env APP_URL=https://<domain>`. Then change the links in your pages: `fly ssh console -a <app> --container bookstack -C "php /app/www/artisan bookstack:update-url https://<app>.fly.dev https://<domain> --force"`.

## Troubleshooting

- **Locked out.** Make a new admin: `fly ssh console -a <app> -C "php /app/www/artisan bookstack:create-admin --email=<email> --name=<name> --generate-password"`. It prints the password.
- **A setting in `/config/www/.env` does nothing.** The app's environment variables, such as `APP_URL`, win over that file.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 49 s |

The default login stopped working after the password and email change. A shelf, a book, a page with a picture, the search and a PDF of the book worked. A visitor who wasn't signed in got the sign-in page for all of them, the picture included. After 7 wrong passwords, the right one was refused for a while too, and the audit log had the visitor's own address. Everything stayed after a restart, which took 20 seconds, and a redeploy. All 414 requests from 10 clients in 20 seconds worked, with 227 MB available. An update from 26.09.3 with `fly machine update` took 29 seconds and kept the page and the picture.

The logo is [`public/icon.png`](https://github.com/BookStackApp/BookStack/blob/173fd868bc41f676d291984c444b8acca4537c36/public/icon.png) from the BookStack repo.
