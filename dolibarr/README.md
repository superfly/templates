# Dolibarr

[Dolibarr](https://www.dolibarr.org) is an open source ERP and CRM for small businesses: customers, quotes, orders, invoices, products, stock and bank accounts in one place. This template runs the official image, version 24.0.4, and its own MariaDB 11.8 database.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on. It runs three containers: `dolibarr` (the site), `cron` (the same image, for scheduled jobs) and `mariadb`.
- **One volume:** 3 GB at `/var/www/documents`, for your PDFs and uploads, the database in the hidden folder `.mysql`, and add-on modules in `.custom`. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Five generated secrets:** `DOLI_ADMIN_PASSWORD` (your first password), `DOLI_DB_PASSWORD`, `MARIADB_ROOT_PASSWORD`, `DOLI_CRON_KEY` and `DOLI_INSTANCE_UNIQUE_ID` (encrypts the keys that Dolibarr stores).
- **Five small files,** in base64 in `containers.json`:
  - `fly.conf` tells Apache to take the visitor's address from Fly Proxy, marks each request as HTTPS so that the session cookie is Secure, and limits Apache to 20 processes.
  - `fly.cnf` puts MariaDB's files on the volume and keeps it on `127.0.0.1`.
  - `first-install.php` runs once, at the first install. It sets your country's currency. The image stores passwords as MD5, and this file also sets Dolibarr's recommended `password_hash` before anybody signs in. It is in `/var/www/scripts/docker-init.d`, the image's folder for such files.
  - `upgrade.sh` runs before the site opens, from the image's folder `/var/www/scripts/before-starting.d`. When the database is older than the image, it removes the lock file `install.lock` and lets the image do its own upgrade, which makes the lock file again.
  - `custom-modules.sh` runs from the same folder, in the `dolibarr` and `cron` containers. It puts Dolibarr's folder for add-on modules, `/var/www/html/custom`, on the volume.

MariaDB runs as user 33, the user of Dolibarr's web server, because Dolibarr's start gives every file on the volume to that user.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Copy the password that the launch shows, and open `https://<app>.fly.dev`.
2. Sign in as `admin`, or with the user name you chose at the launch.
3. Open **Setup**, **Company/Organization**. Set your address and logo. The currency is already your country's.

These modules are on: third parties, quotes, orders, invoices, products, services, banks, agenda and scheduled jobs. Turn on others, such as stock, projects or the point of sale, under **Setup**, **Modules/Applications**.

## Add-on modules

Download the module's ZIP file, for example from [DoliStore](https://www.dolistore.com), and check that it supports your Dolibarr version. Open **Setup**, **Modules/Applications**, **Deploy/install external app/module**, and upload the file. Then turn the module on in the list. It stays after a restart, a deploy and an update.

A module can run any code in your Dolibarr, so install only the ones you trust.

## Email

Dolibarr sends nothing until you add a mail server under **Setup**, **Emails**. Choose the SMTP method and enter your provider's details. Dolibarr sends as the person who is signed in, so add an email address to your own user first.

A recurring invoice makes a draft each time, and nobody gets it. To send each one to the customer, open the invoice template and set **Status of automatically generated invoices** to **Validated (needs to be paid) and sending**. Dolibarr sends it from the default sender address under **Setup**, **Emails**, so set that too.

## Known limits

- **Each restart or deploy takes the site down for about 20 to 30 seconds,** and everybody has to sign in again.
- **Wrong passwords aren't limited.** Dolibarr waits a second after each one. You can add a captcha to the sign-in page under **Setup**, **Security**.
- **One Machine only.** A second one would start with its own empty database.
- Not tested: a real mail provider, recurring invoices sent by email, online payments, the phone app, a custom domain and restoring a snapshot.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up the database:** this saves it on your computer.

  ```
  fly ssh console --container mariadb -C "sh -c 'mariadb-dump -u root -p\$MARIADB_ROOT_PASSWORD --single-transaction dolidb'" > dolibarr.sql
  ```

- **Back up the files:** this copies your PDFs, uploads and add-on modules.

  ```
  fly ssh console --container dolibarr -C "tar -cz --exclude=.mysql -C /var/www documents" > documents.tar.gz
  ```

- **Update Dolibarr:** back up first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. When the new version starts, it saves a copy of the database as `backup-before-upgrade.sql` on the volume and updates the tables, and then the site opens. If the update of the tables fails, it puts the copy back and tries again at the next start.
- **Update MariaDB:** change its `image` line in `containers.json`, and stay on version 11.8. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then run `fly secrets set DOLI_URL_ROOT=https://<domain>`.

## Troubleshooting

- **"The install/upgrade pages have been disabled" after an update.** The update of the tables failed. The reason is in `/var/www/documents/migration_error.html` in the `dolibarr` container.
- **Pages show an error after you add a module.** Remove its folder: `fly ssh console -a <app> --container dolibarr -C "rm -r /var/www/html/custom/<module>"`.
- **An invoice shows no address, or the wrong currency.** Set them under **Setup**, **Company/Organization**, and make the PDF again.
- **"Sender address invalid" on a test email.** Your own user has no email address.
- **A scheduled job didn't run.** Jobs run every 5 minutes. Look for `cron_run_jobs.php` in `fly logs -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 54 s |

The admin signed in with the password from the launch, and the installer pages were locked. A customer and a service became an invoice with its PDF. A new user without permissions couldn't open customers, invoices, users or settings. A visitor who wasn't signed in couldn't open the PDF. The scheduled jobs ran on time. A test email arrived in a test mailbox. Another Machine in the organization couldn't reach the database. After a restart and a new deploy, the data was still there and nothing was installed again. An update from Dolibarr 23.0.4 kept the customer, the invoice and the PDF. Updates from 23.0.4 and 24.0.3 needed only `fly deploy`, and a restart after that didn't update again. Companies in the United States, Canada and Switzerland started with their own currency. The admin and a new user both got bcrypt password hashes. An add-on module uploaded on the setup page still worked after a restart and a new deploy. Both backup commands worked, and "Delete all files" in Dolibarr's tools left the database and the module alone. 20 people at once opened pages in a third of a second.

The logo is [`dolibarr_256x256_color.png`](https://github.com/Dolibarr/dolibarr/blob/24.0.4/htdocs/theme/dolibarr_256x256_color.png) from the Dolibarr repo.
