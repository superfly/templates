# PrestaShop

[PrestaShop](https://www.prestashop-project.org) is an open source online store with a catalog, a cart, checkout and an admin. This template runs the official image, version 9.2.2, and its own MariaDB 11.8 database, as two containers in one Machine.

## What it creates

- **One Machine:** `shared-cpu-4x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 5 GB at `/var/www`, for the store (`html`: PrestaShop itself, modules, themes and product images) and the database (`mysql`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `ADMIN_PASSWD` (your first password), `DB_PASSWD` and `MARIADB_ROOT_PASSWORD`.
- **Two small settings files,** in base64 in `containers.json`:
  - `fly.conf` tells Apache which address each visitor has and that the visit uses HTTPS. It also stops Apache at 20 processes, so a busy hour makes visitors wait and doesn't use up the memory.
  - `fly.cnf` puts MariaDB's files on the volume and keeps it on `127.0.0.1`.

MariaDB listens only inside the Machine, and PrestaShop's database user can sign in only from there. Apache serves only `/var/www/html`, so the database isn't on the web.

## Monthly cost

About $9.52 in Ashburn (`iad`): $8.77 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

The first start copies PrestaShop to the volume and installs it, which takes 1 to 2 minutes. One restart in the log at the end is normal: the image tries to delete an install folder that PrestaShop already deleted.

1. Copy the admin password that the launch shows.
2. Find your admin page. PrestaShop gives its folder a random name, such as `admin123abcdefgh`. This command shows it, and it needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

   ```
   fly ssh console -a <app> --container prestashop -C 'find /var/www/html -maxdepth 1 -name admin[0-9]*'
   ```

   The page is `https://<app>.fly.dev/<that name>/`. Bookmark it, and don't publish it.
3. Sign in with the email you gave at the launch.
4. Change your name and password at the top right, under **Your profile**. The account starts as John Doe.

PrestaShop uses the launch's settings only once, so a new value for `ADMIN_PASSWD` or `PS_COUNTRY` changes nothing later.

`PS_COUNTRY` must be in small letters (`us`, not `US`). With capital letters, PrestaShop doesn't find the country's file, and the store starts with euros and no taxes.

## Before you sell

- **Time zone:** the store starts on Paris time in every country. Change it under **International > Localization**. The currency and the taxes come from the country you chose at the launch, and the same page adds others.
- **Email:** nothing goes out until you add a mail server under **Advanced Parameters > E-mail**. Choose your own SMTP settings, and send a test email from the same page. Without it, buyers get no order confirmation.
- **Shipping:** set where you deliver and what it costs under **Shipping > Carriers**. The sample carriers don't reach every country, and a buyer they don't reach can't finish the order.
- **Payments:** a new store takes bank transfer, check and cash on delivery. Cards and PayPal need a module, such as PrestaShop Checkout, and an account with the payment company.
- **Sample products and orders:** delete them under **Catalog > Products** and **Orders**.

## Known limits

- **PrestaShop doesn't limit wrong passwords** on the admin page. The random folder name and a long password protect it, so keep both.
- **Don't set `PS_FOLDER_ADMIN`.** With PrestaShop 9 the installation then stops before it ends ([issue 40348](https://github.com/PrestaShop/PrestaShop/issues/40348)).
- **A restart or a deploy takes the store down for 20 to 30 seconds,** and signs you out of the admin.
- **One Machine only.** A second one would start with its own empty store.
- Not tested: card payments, a real mail provider, a custom domain, paid modules and an update to a newer version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** a full backup is the database and the store's files. The first command saves the database on your computer. The second one saves all files, with your images, themes and modules.

  ```
  fly ssh console --container mariadb -C "sh -c 'mariadb-dump -u root -p\$MARIADB_ROOT_PASSWORD --single-transaction prestashop'" > prestashop.sql
  fly ssh console --container prestashop -C "tar -cz -C /var/www html" > html.tar.gz
  ```

- **Snapshot:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID).
- **Update PrestaShop:** back up first, then use the [Update Assistant](https://devdocs.prestashop-project.org/9/basics/keeping-up-to-date/update/) module in the admin. PrestaShop lives on the volume, so a newer image doesn't change it.
- **Update PHP and Apache:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Update MariaDB:** back up first, then change its `image` line in `containers.json`. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then put the domain in both fields of **Shop Parameters > Traffic & SEO > Set shop URL**. The store sends every other address to that one.

## Troubleshooting

- **The first start stopped halfway,** and the log repeats `Another setup is currently running`. Run `fly apps destroy <app>` and launch again. The store is still empty at that point.
- **You lost the admin password.** Once email works, use "I forgot my password" on the admin page.
- **Slow pages after a busy hour.** The Machine used up its CPU burst. Raise `size` in `fly.toml` and run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 34 s |

The admin signed in with the password from the launch, and the install page was gone. A guest put a product in the cart and ordered it, the admin listed the order, and the confirmation email arrived in a test mailbox. Stores for the United States and the United Kingdom started with their own currency and taxes. A faked visitor address didn't reach the log, and a forged host name went to the store's own address. Another Machine in the organization couldn't reach the database. After a restart and a redeploy, the order, the admin page's name and the settings were still there. With 40 visitors loading pages without a pause, 95% of the pages came within 2.3 seconds.

The logo is PrestaShop's own, from its [GitHub page](https://github.com/PrestaShop).
