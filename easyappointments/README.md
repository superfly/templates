# Easy!Appointments

[Easy!Appointments](https://easyappointments.org) is an open source booking page: people pick a service and a time, and the appointment lands in your calendar. This template runs the official image, version 1.6.1, and its own MySQL 8.4 database, as two containers in one Machine.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/var/lib/mysql`, for the database. Easy!Appointments keeps everything there: bookings, customers, accounts and settings. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `MYSQL_PASSWORD` and `MYSQL_ROOT_PASSWORD`. MySQL listens only inside the Machine.
- **Two small settings files,** in base64 in `containers.json`:
  - `fly.conf` tells Apache to take the visitor's address from Fly Proxy's `Fly-Client-IP` header. Easy!Appointments limits requests and wrong passwords per address, and a visitor can fake the header it reads by itself.
  - `fly.cnf` keeps MySQL on `127.0.0.1` and turns off parts that this app doesn't use.

## Monthly cost

About $7.15 in Ashburn (`iad`): $6.70 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy. Fill in your admin account and your company, and choose **Install Easy!Appointments**. Until you do, anyone who opens the address can. It takes a few seconds, then your calendar opens.
2. Change what the setup made as an example: the service named **Service** under **Services**, the provider **Jane Doe** under **Users**, and the customer **James Doe**.
3. Set your working hours under **Settings**, **Business Logic**, and each provider's own hours under **Users**, **Providers**.
4. Open `https://<app>.fly.dev` in a private window and book a time. That address is the page you share.

Later, sign in at `https://<app>.fly.dev/index.php/login`.

## Email

Easy!Appointments emails the customer and the provider about each booking, with a calendar file and a link to change or cancel it. It needs a mail server for that. The launch form asks for one, and you can add or change it later:

```
fly secrets set -a <app> MAIL_SMTP_HOST=<server> MAIL_SMTP_USER=<username> MAIL_SMTP_PASS=<password>
```

- The emails come from the company email you gave at the setup. For another sender, add `MAIL_FROM_ADDRESS=<address>` to the command. Your mail provider must let you send from the address.
- The connection uses port 587 with TLS. If your provider gives you port 465, add `MAIL_SMTP_PORT=465 MAIL_SMTP_CRYPTO=ssl` to the command.
- The password can't contain a single quote (`'`).

## Known limits

- **Without a mail server, no email goes out,** not even a password reset. Bookings still work, but the page tells the visitor that an email was sent, and that isn't true.
- **Each deploy or restart takes the page down for about 45 seconds,** because the database restarts too. It also signs everyone out.
- **One Machine only.** A second one would start with its own empty database.
- **Google Calendar needs your own Google credentials.** Follow the project's [guide](https://github.com/alextselegidis/easyappointments/blob/main/docs/google-calendar-sync.md) and use `https://<app>.fly.dev/index.php/google/oauth_callback` as the redirect address. Bookings go out to the connected calendar when they change. Nothing pulls changes in on a schedule: start a sync from the **Calendar** page.
- **No reminders, texts or payments.** The project offers those as [paid work](https://easyappointments.org/premium).
- **Never change `MYSQL_PASSWORD`.** MySQL reads it on its first start only, so a new one locks the app out.
- Not tested: a real mail account, Google Calendar and CalDAV sync, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** this saves the whole database on your computer.

  ```
  fly ssh console --container mysql -C "sh -c 'mysqldump -u root -p\$MYSQL_ROOT_PASSWORD --single-transaction easyappointments'" > easyappointments.sql
  ```

- **Update Easy!Appointments:** back up first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`. A new tag with the old digest deploys the old version. Then run this in the same folder. It deploys, then updates the database:

  ```
  fly deploy && fly ssh console --container easyappointments -C "php /var/www/html/index.php console migrate"
  ```

  When a new version changes the database, the site and its booking page show an error until the command finishes.
- **Update MySQL:** change its `image` line in `containers.json`, and stay on version 8.4. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then run `fly secrets set BASE_URL=https://<domain>`.

## Troubleshooting

- **"Too Many Requests" (429).** Easy!Appointments allows 100 requests in 2 minutes from one address. Wait 2 minutes.
- **The page shows no free hours.** The provider's working hours or breaks leave no gap that is long enough for the service. Change them under **Users**, **Providers**.
- **Links and buttons open the wrong address.** The `BASE_URL` secret must hold the address you use, with `https://` and no `/` at the end.
- **Settings in `[env]` do nothing.** The image has its own value for `BASE_URL`, `DB_*`, `GOOGLE_*` and `MAIL_*`, and only a secret that the container lists replaces it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 55 s |

The setup made the admin account and then closed: a second visitor got the booking page. A wrong password was refused, and the admin pages sent a visitor to the sign-in page. A visitor booked a time, and it showed in the admin's calendar, also after a restart and after a redeploy. After 100 requests, more were refused, also with a faked address. With port 465 set as in [Email](#email), the app reached a public mail server, which refused the made-up password. The update command took version 1.5.2 to 1.6.1 in 54 seconds and kept the accounts.

The logo is the 256 px [icon](https://ps.w.org/easyappointments/assets/icon-256x256.gif?rev=3871229) of the Easy!Appointments plugin on WordPress.org. It is the frame where the icon's animation stops, saved as a PNG. It is by Alex Tselegidis. The same logo is in the [Easy!Appointments repo](https://github.com/alextselegidis/easyappointments/blob/8b5543a9576d8a05fa9a7103e6025b71854a4c23/logo.png), whose content is under the [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) license.
