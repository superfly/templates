# MySQL

[MySQL](https://www.mysql.com) is the SQL database behind WordPress, many Laravel and PHP apps, and a large part of the web. This template runs the Docker official image, version 9.7.4, a long-term support (LTS) release, with no public address.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/var/lib/mysql`, for the databases. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **A database** named `app`, and a user `app` who owns it.
- **Two generated secrets:** `MYSQL_PASSWORD` for the user `app`, and `MYSQL_ROOT_PASSWORD` for `root`.
- **No public address.** Your other apps connect over your organization's private network, and you connect through a tunnel.

## Monthly cost

About $7.15 in Ashburn (`iad`): $6.70 for the Machine and $0.45 for the volume.

## First connection

**From another app in the same Fly.io organization,** set the connection URL as a secret on that app:

```sh
fly secrets set DATABASE_URL="mysql://app:<password>@<app>.internal:3306/app" -a <your other app>
```

For an app that wants the parts: host `<app>.internal`, port `3306`, database `app`, user `app`.

**From your computer,** you need [flyctl](https://docs.fly.io/flyctl/install) and a MySQL client, such as `mysql`, TablePlus or DBeaver.

1. Open the tunnel, and leave it running: `fly proxy 3306 -a <app>`. If port 3306 is in use on your computer, run `fly proxy 13306:3306 -a <app>` and use port 13306 below.
2. Read the password if you didn't save it: `fly ssh console -a <app> -C "printenv MYSQL_PASSWORD"`
3. Connect: `mysql -h 127.0.0.1 -u app -p app`, and paste the password. Use `127.0.0.1`, not `localhost`: `mysql` takes `localhost` to mean a socket file on your computer.

**To add a database and a user for another app,** connect as `root` with `mysql -h 127.0.0.1 -u root -p`:

```sql
CREATE DATABASE shop;
CREATE USER 'shop'@'%' IDENTIFIED BY '<password>';
GRANT ALL PRIVILEGES ON shop.* TO 'shop'@'%';
```

## Known limits

- **One Machine only.** The data is on one volume, with no replica and no failover. A deploy or a restart stops the database for a few seconds.
- **The passwords are set once.** MySQL reads both secrets only on its first start. To change one, run `ALTER USER 'app'@'%' IDENTIFIED BY '<new>';` as `root`, then set the secret to the same value.
- **Everyone in your Fly.io organization can reach the ports,** so the passwords matter. They are 3306, and 33060 for MySQL's newer X Protocol, which asks for the same sign-in. `root` can sign in over the network too.
- **MySQL keeps a log of every change for 3 days,** and it can fill the volume on a busy database. MySQL's own default is 30 days. To keep 1 day, run `SET PERSIST binlog_expire_logs_seconds = 86400;` as `root`.
- **1 GB is the size.** Twenty clients that sent 6,000 reads and writes left 300 MB free, with no errors. At 512 MB MySQL started, but with only 45 MB free and part of it in swap before any load. To free about 250 MB, turn off MySQL's own statistics as `root` with `SET PERSIST_ONLY performance_schema = OFF;`, then run `fly machine restart <machine id>`.
- Not tested: an upgrade, restoring a dump, and a real app on top.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. MySQL changes the data files when it upgrades, and an older version can't open them again.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Stay on 9.7 for fixes only.
- **Back up:** write a dump on the Machine, then download it:

```sh
fly ssh console -C "sh -c 'MYSQL_PWD=\$MYSQL_ROOT_PASSWORD mysqldump -uroot --single-transaction --routines --set-gtid-purged=OFF --result-file=/tmp/app.sql app'"
fly ssh sftp get /tmp/app.sql
```

  Change `app` at the end of the first command for another database. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Move a database in:** with the tunnel open, run `mysql -h 127.0.0.1 -u app -p app < dump.sql`.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`Public Key Retrieval is not allowed`** in DBeaver or a Java app. Add `allowPublicKeyRetrieval=true` to the connection settings.
- **An old client can't sign in, or names `mysql_native_password`.** MySQL 9 removed that sign-in method. Update the client or its MySQL driver.
- **`Can't connect to local MySQL server through socket`.** The client used `localhost`. Use `127.0.0.1`.
- **`Connection refused` on 127.0.0.1.** The `fly proxy` command isn't running.
- **An app can't find `<app>.internal`.** It runs outside your Fly.io organization. The address works only inside it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 48 s |

The user `app` signed in through the tunnel, and a wrong password was refused. A table and its row survived a restart and a redeploy, and MySQL shut down cleanly each time. Another app reached port 3306 on the private network, and the app had no public IP address. The dump held the table. Port 33060 refused a wrong password.

On Dec 25, 2026, MySQL moved into a container with its own stop signal, restart policy and 3-day change log. A new launch was healthy in 50 seconds, and `fly machine restart` took 9 seconds. The table survived that restart, a redeploy and a shutdown from inside MySQL, which came back by itself.

The logo is [`mysql-logo.svg`](https://labs.mysql.com/common/logos/mysql-logo.svg) from MySQL's website. Oracle and MySQL are registered trademarks of Oracle and/or its affiliates. Other names may be trademarks of their respective owners.
