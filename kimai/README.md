# Kimai

[Kimai](https://www.kimai.org) is an open source time tracker: people log their hours on projects, and Kimai turns them into reports and invoices. This template runs the official image, version 2.77.0, and its own MariaDB 11.8 database, as two containers in one Machine.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/opt/kimai/var`, for the database, the saved invoices, your own invoice templates and your plugins. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `ADMINPASS` (your first password), `APP_SECRET` (signs sessions and links) and `MARIADB_ROOT_PASSWORD`.
- **Two small settings files,** in base64 in `containers.json`:
  - `fly.conf` tells Apache to take the visitor's address from Fly Proxy's `Fly-Client-IP` header. Kimai limits wrong passwords by address, and a visitor can fake the header it reads by itself.
  - `fly.cnf` puts MariaDB's files on the volume and keeps it on `127.0.0.1`.
- **One empty file,** `/var/run/apache2/.keep`. It makes a folder that Apache needs and that a Fly.io container starts without.

The password of the `kimai` database user is `kimai`, and it isn't a secret. MariaDB listens only inside the Machine, and that user can sign in only from there.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Copy the admin password that the launch shows, and open `https://<app>.fly.dev`.
2. Sign in as `admin`, or with the email you gave at the launch.
3. Choose your language and time zone.
4. Add a customer, a project and an activity under **Administration**. Then start the clock at the top of the page.

Change the password under **My profile**, **Password**. Kimai uses `ADMINPASS` only to create the account, so a new value there changes nothing.

## Add your team

Add people under **System**, **Users**. Sign-up is off, so nobody else can join. A user sees their own hours. Team leads, admins and super admins see more: see [Kimai's roles](https://www.kimai.org/documentation/users.html).

## Email

Kimai sends password resets and security notices by email. Without a mail server, nothing goes out.

```
fly secrets set MAILER_URL='smtps://user:password@smtp.example.com:465' MAILER_FROM=kimai@example.com -a <app>
```

In the user name and the password, write `@` as `%40`, `/` as `%2F` and `:` as `%3A`.

## Add a plugin

Expenses, holidays, custom fields and the CSV importer are plugins, from [Kimai's store](https://www.kimai.org/store/). They are on the volume, so they stay after a restart, a deploy and an update. Make a snapshot first: `fly volumes snapshots create <volume id>`.

1. Copy the plugin's ZIP file to the volume and unpack it:

   ```
   fly ssh sftp put -a <app> --container kimai <plugin>.zip /opt/kimai/var/plugin.zip
   fly ssh console -a <app> --container kimai -C "sh -c 'cd /opt/kimai/var && unzip plugin.zip -d plugins && rm plugin.zip && ls plugins'"
   ```

2. The folder must have the plugin's plain name. If it ends in a version, such as `CustomCSSBundle-2.2.0`, rename it: `fly ssh console -a <app> --container kimai -C "mv /opt/kimai/var/plugins/CustomCSSBundle-2.2.0 /opt/kimai/var/plugins/CustomCSSBundle"`.
3. Load it with `fly machine restart -a <app>`, then make its tables: `fly ssh console -a <app> --container kimai -C "/opt/kimai/bin/console kimai:plugins --install"`.

## Known limits

- **Each restart or deploy takes the site down for 30 to 60 seconds,** because Kimai rebuilds its caches when it starts. With `shared-cpu-1x`, a restart after a busy period had no CPU credit left and took minutes. Keep the two CPUs.
- **One Machine only.** A second one would start with its own empty database.
- **Kimai answers only on the address in `TRUSTED_HOSTS`.** See Your own domain.
- **Kimai runs as user 999,** MariaDB's user, because Kimai's start changes the owner of every file on the volume.
- Not tested: a real mail provider, sign-in with SAML or LDAP, phone apps, a paid plugin and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** this saves the whole database on your computer.

  ```
  fly ssh console --container mariadb -C "sh -c 'mariadb-dump -u root -p\$MARIADB_ROOT_PASSWORD --single-transaction kimai'" > kimai.sql
  ```

  Saved invoices, your templates and your plugins are files, so copy them too: `fly ssh sftp get --container kimai -R /opt/kimai/var/data/invoices`, and the same for `/opt/kimai/var/invoices` and `/opt/kimai/var/plugins`.
- **Update Kimai:** back up first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Kimai updates its database when it starts. If you have plugins, check in the store that they support the new version.
- **Update MariaDB:** change its `image` line in `containers.json`, and stay on version 11.8. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then run `fly secrets set TRUSTED_HOSTS='^(<app>.fly.dev|<domain>)$'`.

## Troubleshooting

- **"400 Bad Request" on every page.** The address isn't in `TRUSTED_HOSTS`.
- **"Too many failed login attempts".** After 5 wrong passwords, Kimai blocks that name from your address for 5 minutes.
- **You lost the admin password.** Set a new one: `fly ssh console --container kimai -C "/opt/kimai/bin/console kimai:user:password admin <password>"`.
- **Every page shows an error after you add a plugin.** The plugin doesn't fit this version of Kimai. Remove its folder and restart: `fly ssh console -a <app> --container kimai -C "rm -r /opt/kimai/var/plugins/<plugin>"`.
- **The site doesn't answer after a deploy.** Wait for `resuming normal operations` in `fly logs -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 1 min 7 s |

The admin signed in with the password from the launch, and a stranger found no sign-up page. A customer, a project and time entries became a PDF invoice. A member saw their own hours and got a 403 on users, settings and invoices. After 5 wrong passwords Kimai refused more, also with a faked address. A forged host name got a 400. A password reset email arrived in a test mailbox with the right link. Another Machine in the organization couldn't reach the database. After a restart, the hours, the invoice and an uploaded template were still there. Two free plugins stayed after a restart, a deploy and an update from 2.76 to 2.77. 20 people at once opened pages in half a second.

The logo is [`touch-icon-512x512.png`](https://github.com/kimai/kimai/blob/2.77.0/public/touch-icon-512x512.png) from the Kimai repo.
