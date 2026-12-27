# WordPress

[WordPress](https://wordpress.org) is a website builder and blog, with themes for the design and plugins for shops, forms and nearly anything else. This template runs WordPress 7.2 on PHP 8.3 and its own MariaDB 11.8 database, as two containers in one Machine. Both are Docker official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 5 GB at `/var/www`, for the site's files (`html`) and the database (`mysql`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `MARIADB_PASSWORD`, which WordPress uses, and `MARIADB_ROOT_PASSWORD`. MariaDB listens only inside the Machine.

Destroying the app also destroys the volume.

## Monthly cost

About $4.44 in Ashburn (`iad`): $3.69 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/wp-admin/install.php` right after the deploy, choose a language, and create your admin account. Until you do, anyone who opens the site can. Don't use `admin` as the username: bots try it first.
2. Later, sign in at `https://<app>.fly.dev/wp-admin/`.
3. Set up email before you need it. The image has no mail server, so WordPress can't send password resets, form messages or comment notices yet. Add an SMTP plugin, such as WP Mail SMTP, and give it the details of your mail service.

## Known limits

- **Each deploy takes the site down for about 20 seconds,** because the database restarts with WordPress.
- **One Machine only.** A second one would be a separate, empty WordPress.
- **Uploads stop at 64 MB.** PHP's own limit is 2 MB, so `containers.json` holds a small settings file that raises it. For another limit, see below.
- **512 MB fits a blog or a small site.** With WooCommerce on, 10 visitors at a time got no errors and left about 150 MB free, but pages took a second or more. For a shop or a busy site, use 1 GB, about $7.45 a month, and a cache plugin.
- **Never change `MARIADB_PASSWORD` or `MARIADB_ROOT_PASSWORD`.** MariaDB reads them on its first start only, so a new one locks WordPress out.
- **Planned posts and update checks run when someone visits the site,** as on any WordPress. On a quiet site, a planned post can be late.
- Not tested: real mail, a custom domain, multisite, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **WordPress updates itself.** It installs new WordPress versions on its own. Update themes and plugins under **Dashboard > Updates**, or turn on automatic updates for each one. WordPress lives on the volume, so a newer image doesn't change it.
- **Update PHP and Apache:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Update MariaDB:** take a snapshot first, change the version and the digest on its `image` line in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Then run `fly deploy`. `MARIADB_AUTO_UPGRADE` updates the database's own tables.
- **Snapshot:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Back up:** a full backup is the database and `wp-content`. Run `fly ssh console --container mariadb`, then `mariadb-dump -h 127.0.0.1 -u wordpress -p"$MARIADB_PASSWORD" wordpress > /var/www/wordpress.sql`. Copy both off with `fly ssh sftp get /var/www/wordpress.sql` and `fly ssh sftp get -R /var/www/html/wp-content`. Visitors can't open `/var/www/wordpress.sql`: only the `html` folder is on the web.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. When the certificate is ready, change both addresses under **Settings > General** to `https://<domain>`.
- **Another upload limit:** the PHP settings file is the `wordpress` container's `raw_value`, in base64. It is in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Make a new one with `printf 'upload_max_filesize = 256M\npost_max_size = 256M\n' | base64`, replace the value, and run `fly deploy`.

## Troubleshooting

- **`Error establishing a database connection`.** MariaDB isn't running or has another password. Its reason is in `fly logs -a <app>`.
- **You changed the address under Settings and can't get in.** Add `WP_HOME` and `WP_SITEURL` to the end of `WORDPRESS_CONFIG_EXTRA` in `fly.toml`, such as `define('WP_HOME', 'https://<app>.fly.dev');`, and deploy.
- **MariaDB stops with `/run/mysqld: No such file or directory`.** MariaDB's settings file, `/etc/mysql/conf.d/fly.cnf`, lost its `socket` and `pid-file` lines. It is in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Fly.io starts each container with an empty `/run`, so both files must be on the volume.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 53 s |

The setup page made the admin. A post and a 6 MB image survived a restart and a redeploy, WooCommerce installed from the plugin directory, a comment showed the visitor's own address, and the database dump copied off.

The logo is [`wordpress-logo.svg`](https://github.com/WordPress/WordPress/blob/911ec97ba04253128a0d7c90a0dad65341a33ca4/wp-admin/images/wordpress-logo.svg) from the WordPress repo.
