# Invoice Ninja

[Invoice Ninja](https://invoiceninja.com) sends invoices and quotes, takes payments online, and tracks expenses, time and projects. This template runs version 5.14.1 from the makers' own `octane` image, with MariaDB, Valkey and Gotenberg beside it.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on, with six containers. `invoice-ninja` has the site and the API. `worker` sends email and makes reports. `scheduler` starts recurring invoices and reminders. `mariadb` holds your data, `valkey`, a free Redis-compatible store, holds the job queue, and `gotenberg` makes the PDFs.
- **One volume:** 3 GB at `/app/storage`, for the database (`mysql`), the queue (`valkey`), and logos and files (`app`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Your admin account,** made from the email you enter and a generated password.
- **Four more generated secrets:** `APP_KEY`, which encrypts data such as payment keys, `UPDATE_SECRET`, which closes the `/update` address to strangers, and two passwords for MariaDB.
- **Five mail settings,** also as secrets, with placeholder values until you connect a mail server.

MariaDB, Valkey and Gotenberg listen on `127.0.0.1` only, so nothing outside the Machine can reach them. Destroying the app also destroys the volume.

## Monthly cost

About $13.84 in Ashburn (`iad`): $13.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Copy the admin password from the first step after the launch.
2. Open the app, enter your email, choose **Continue**, and enter the password. Set your own password under **Settings > User Details**.
3. Set your time zone under **Settings > Localization**. Until you do, a new invoice can show yesterday's date.
4. Connect a mail server before you send an invoice: see below. Until you do, Invoice Ninja writes each email to its log and shows no error.

Nobody can sign up. Add people under **Settings > User Management**.

## Known limits

- **A restart or a deploy takes the site down for about 30 seconds.** Right after the launch or heavy use, it can take up to about 2.5 minutes, because the shared CPUs have used up their burst time. A page can show an error until then. Emails that wait in the queue are kept.
- **One Machine only.** A second one would be a separate, empty Invoice Ninja.
- **Never change `APP_KEY`, `MARIADB_PASSWORD` or `MARIADB_ROOT_PASSWORD`.** A new `APP_KEY` makes encrypted data unreadable. MariaDB reads its two on its first start only, so a new one locks Invoice Ninja out.
- **Your clients see "Invoice Ninja"** on PDFs and in their portal. A yearly [white-label license](https://invoiceninja.github.io/docs/self-host/self-host-white-labeling) from its makers removes it.
- **E-invoices over the Peppol network need that license too,** and a registration with the makers. Set `LICENSE_KEY = "<key>"` under `[env]` in `fly.toml` and run `fly deploy`. Downloading an e-invoice as a file needs no license. Every other feature is included.
- **Documents from the template designer are slow with 2 GB.** Gotenberg makes the normal invoices, quotes and client statements. Custom templates, and reports saved as PDF, use a second Chrome inside the Invoice Ninja image. In the test they took about 50 seconds each, and one of three failed. With `memory = "4gb"` under `[[vm]]` in `fly.toml` and a `fly deploy`, only the first after a restart was slow, and the next ones took 2 seconds. The Machine then costs more.
- Not tested: a public mail provider, live payments, a recurring invoice or a reminder that comes due, the Peppol network, bank sync, the phone apps, a custom domain, and an upgrade.

## Email

Connect your mail server in the app, with no restart:

1. Open **Settings > Email Settings** and set **Email Provider** to **SMTP**.
2. Fill in **From Email**, **Host**, **Port**, **Encryption**, **Username** and **Password** from your mail provider.
3. Choose **Send Test Email**. When it arrives, choose **Save**.

Invoices, reminders and password resets then go through that server.

**Or set it with a command,** for every company in this Invoice Ninja. It uses port 587 with TLS. Set all five values at once, and the app restarts with them:

```
fly secrets set -a <app> MAIL_MAILER=smtp MAIL_HOST=<server> MAIL_USERNAME=<user> MAIL_PASSWORD=<password> MAIL_FROM_ADDRESS=<address>
```

The sender's name and the port are `MAIL_FROM_NAME` and `MAIL_PORT` under `[env]` in `fly.toml`. Run `fly deploy` after you change them.

## Payments

Under **Settings > Online Payments**, add Stripe, PayPal or another provider with the keys from your own account. Clients then get a **Pay Now** button on their invoice.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Copy the database to your computer:**

  ```
  fly ssh console -a <app> --container mariadb -C "sh -c 'mariadb-dump -u root -p\$MARIADB_ROOT_PASSWORD ninja'" > invoice-ninja.sql
  ```

  It holds your clients, invoices and payments. Logos and uploaded files are only in the volume and its snapshots.
- **Keep a copy of `APP_KEY` with your backups.** `fly ssh console -a <app> --container invoice-ninja -C "printenv APP_KEY"` shows it. Store it like a password.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update Invoice Ninja:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Use a tag of `invoiceninja/invoiceninja-octane`. Invoice Ninja changes its database when it starts.
- **Update MariaDB, Valkey or Gotenberg:** take a snapshot first, then change the version and the digest in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch, and run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `APP_URL = "https://<domain>"` under `[env]` in `fly.toml` and run `fly deploy`. Links in emails use that address.

## Troubleshooting

- **You lost the admin password and have no mail server.** Open a shell with `fly ssh console -a <app> --container invoice-ninja`, then run this with your email and a new password:

  ```
  cd /app
  php artisan tinker --execute="App\Models\User::where('email', '<email>')->first()->forceFill(['password' => Hash::make('<new password>')])->save();"
  ```

- **An email doesn't arrive.** `fly logs -a <app>` shows each job the worker runs, and why one failed.
- **A PDF fails right after a restart.** Gotenberg is still starting. Try again after a few seconds.
- **Recurring invoices don't go out.** Check that `PHP_BINARY` is still under `[env]` in `fly.toml`. The scheduler in this image can't start its jobs without it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 46 s |

The admin signed in with a browser, and a stranger couldn't sign up. A client, an invoice with a logo, its PDF and an uploaded file survived a restart and a redeploy. The client's link opened the invoice without a sign-in. The worker made a report, and the scheduler ran its jobs. A restart 5 minutes after a launch took 138 seconds. Forty invoice emails were asked for, Valkey was stopped hard and the Machine was restarted, and the log had each email once. With a test mail server set under **Email Settings**, the test email, an invoice to a client and a password reset arrived. Mail settings also reached Invoice Ninja after `fly secrets set`. An e-invoice was downloaded as a file. A database copy and a password reset worked with the commands above.

Load: five people who listed and created invoices and opened PDFs without a pause got no errors from the app. Half of the PDFs took 2.3 seconds or less, and 600 MB of memory stayed free. The client portal's own rate limit refused 5 of 35 page loads from one address.

The logo is [`Icon-512.png`](https://github.com/invoiceninja/invoiceninja/blob/9761d95a1126ba638b41a0201648948731b502a7/public/icons/Icon-512.png) from the Invoice Ninja repo.
