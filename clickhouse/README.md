# ClickHouse

[ClickHouse®](https://clickhouse.com) is an analytics database that answers SQL questions over millions of rows. This template runs the official image, version 26.8, a long-term support (LTS) release.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on.
- **One volume:** 10 GB at `/var/lib/clickhouse`, for the tables, users and settings. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **A database** named `app`, and a user `app` who can do everything, including adding users.
- **One generated secret:** `CLICKHOUSE_PASSWORD`, for the user `app`.
- **An HTTPS address** for the query page and the HTTP interface. The native port, 9000, is private: your other apps reach it over your organization's network, and you reach it through a tunnel.
- **One settings file,** `clickhouse.xml`. It sets the memory limits for a small server, sends the log to `fly logs`, turns off the web terminal, the cluster port and four internal log tables, and keeps the other internal logs for 7 days.

## Monthly cost

About $14.89 in Ashburn (`iad`): $13.39 for the Machine and $1.50 for the volume.

## First connection

**In the browser,** open `https://<app>.fly.dev/play`. Enter `app` and the password at the top right, and run a query. After the first query, both fields are behind the key at the top right. This makes a first table that deletes rows after 90 days:

```sql
CREATE TABLE app.events (ts DateTime, page String, ms UInt32)
ENGINE = MergeTree ORDER BY (page, ts) TTL ts + INTERVAL 90 DAY
```

**From another app in the same Fly.io organization,** use host `<app>.internal`, database `app` and user `app`, with port `9000` for a native driver or port `8123` for an HTTP one, without TLS.

**From a tool outside Fly.io,** use `https://<app>.fly.dev`, port `443`, with the same user and password.

**From your computer with `clickhouse-client`,** you need [flyctl](https://docs.fly.io/flyctl/install) and the [ClickHouse client](https://clickhouse.com/docs/install):

1. Open the tunnel, and leave it running: `fly proxy 9000 -a <app>`. If port 9000 is in use on your computer, run `fly proxy 19000:9000 -a <app>` and use port 19000 below.
2. Read the password if you didn't save it: `fly ssh console -a <app> -C "printenv CLICKHOUSE_PASSWORD"`
3. Connect: `clickhouse-client --host 127.0.0.1 --port 9000 --user app --password --database app`, and paste the password.

**To load a file,** with the tunnel open:

```sh
clickhouse-client --host 127.0.0.1 --user app --password "<password>" --database app -q "INSERT INTO events FORMAT CSVWithNames" < events.csv
```

**To add a user for another app or a dashboard,** give it only what it needs:

```sql
CREATE USER dashboard IDENTIFIED BY '<password>';
GRANT SELECT ON app.* TO dashboard;
```

## Known limits

- **One Machine only.** The data is on one volume, with no replica and no failover. A deploy or a restart stops the database for up to about 40 seconds.
- **2 GB is a small ClickHouse.** Its makers recommend 32 GB or more for production. With 20 million rows loaded, six very large queries, eight readers and three writers ran at once for 40 seconds. Most of the large queries stopped with `MEMORY_LIMIT_EXCEEDED`, a few small ones and inserts got the same error, and the server stayed up with 280 MB free. Every insert that ClickHouse accepted was there afterwards.
- **Insert in batches,** not one row at a time. Each insert writes its own files, and ClickHouse merges them later.
- **Anyone can open the query page,** `/ping` and `/replicas_status`. They show no data, and every query needs a user and a password. ClickHouse doesn't limit wrong passwords, so keep the generated one, and give your own users long ones.
- **The user `app` comes from the secret,** so `ALTER USER app` is refused. To change the password, run `fly secrets set CLICKHOUSE_PASSWORD="<new>" -a <app>`. The database restarts, and the old password stops working.
- **Everyone in your Fly.io organization can reach the private ports,** which are 8123 and 9000, plus 9004 and 9005 for MySQL and Postgres clients. The password protects them too. ClickHouse's port for other servers of a cluster, 9009, has no password, so it is turned off.
- Not tested: replication, reading from S3 or Kafka, and the MySQL and Postgres ports.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up,** then download the file:

```sh
fly ssh console -C "clickhouse-client -q \"BACKUP DATABASE app TO File('app.zip')\"" && \
fly ssh sftp get /var/lib/clickhouse/backups/app.zip clickhouse-$(date +%F-%H%M).zip && \
fly ssh console -C "rm /var/lib/clickhouse/backups/app.zip"
```

  The file needs room on the volume until you remove it. If ClickHouse answers `BACKUP_ALREADY_EXISTS`, an earlier `app.zip` is still on the server: run the last line to delete it, then all three again. Users aren't in it. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Restore on a new server:** put the file in place, remove the empty database, and restore. In the second line, put the name of your backup file:

```sh
fly ssh console -C "install -d -o clickhouse -g clickhouse /var/lib/clickhouse/backups" && \
fly ssh sftp put clickhouse-<date>.zip /var/lib/clickhouse/backups/app.zip && \
fly ssh console -C "clickhouse-client -q \"DROP DATABASE app SYNC\"" && \
fly ssh console -C "clickhouse-client -q \"RESTORE DATABASE app FROM File('app.zip')\"" && \
fly ssh console -C "rm /var/lib/clickhouse/backups/app.zip"
```

- **Update:** make a backup, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Stay on 26.8 for fixes only, and go to the next LTS release when it is out.
- **Change ClickHouse's settings:** edit `clickhouse.xml`, then run `fly deploy`. After a dashboard launch, the file is the `raw_value` under `[[files]]` in the saved `fly.toml`. Edit it there, or move its text into `clickhouse.xml` and replace `raw_value` with `local_path = 'clickhouse.xml'`.
- **More memory:** change `memory` under `[[vm]]`, and run `fly deploy`. The memory limit follows it. From 16 GB, raise or remove the three cache sizes in `clickhouse.xml`.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.
- **Take it off the internet:** remove the `[http_service]` section, run `fly deploy`, then `fly ips list` and `fly ips release <address>` for each address. The tunnel and the private network keep working.

## Troubleshooting

- **`MEMORY_LIMIT_EXCEEDED`.** The query needs more memory than the server has. Read fewer rows or columns, add a `WHERE`, or give the Machine more memory. If a small query gets it, a large one was running at the same time, so run it again.
- **`Authentication failed` in the query page.** The user is `app`, not `default`. This template has no `default` user.
- **`ACCESS_STORAGE_READONLY` when you change the user `app`.** Change the secret instead, as in Known limits.
- **`UNKNOWN_TABLE` for a table you made.** The client started in another database. Add `--database app`, or write `app.events`.
- **`Connection refused` on 127.0.0.1.** The `fly proxy` command isn't running.
- **Four lines in `system.warnings`.** `Available memory at server startup is too low`, `Linux threads max count is too low`, `Maximum number of threads is lower than 30000` and `Delay accounting is not enabled` are normal on a Machine of this size.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 55 s |

A query without a password, with a wrong one, or as `default` was refused over HTTPS and over the native port. The query page, `clickhouse-client` through the tunnel, and another app on the private network all worked. Tables, a materialized view and a read-only user survived a restart, a redeploy and an update from 26.3 to 26.8, and a backup restored on a second server.

The logo is [`logo.svg`](https://github.com/ClickHouse/ClickHouse/blob/8a35a39cd3d10ff911d36d1c6d17fad258ef011e/docker/server/README.src/logo.svg) from the ClickHouse repository. ClickHouse is a registered trademark of ClickHouse, Inc. <https://clickhouse.com>
