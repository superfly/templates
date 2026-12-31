# InfluxDB

[InfluxDB®](https://www.influxdata.com) is a time-series database: it stores readings with a time, such as server metrics and sensor data, and answers questions about them in SQL. This template runs the official image of InfluxDB 3 Core, the open source edition, version 3.12.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on.
- **One volume:** 10 GB at `/var/lib/influxdb3`, for the data, the tokens and the Python plugins. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **An HTTPS address,** `https://<app>.fly.dev`, for your devices and tools. Every request needs a token. Only `/health` answers without one. Your other apps on Fly.io can use a private address.
- **A generated admin token,** in the secret `INFLUXDB3_AUTH_TOKEN`. InfluxDB reads it from a file before it takes its first request, so nobody else can create one.

## Monthly cost

About $14.89 in Ashburn (`iad`): $13.39 for the Machine and $1.50 for the volume. For a few sensors, a 1 GB Machine is enough and brings it to about $8.20. See [Update and back up](#update-and-back-up).

## First connection

1. **Copy the admin token** from the page that the launch ends on. To read it later: `fly ssh console -a <app> -C "printenv INFLUXDB3_AUTH_TOKEN"`. You need [flyctl](https://docs.fly.io/flyctl/install).
2. **Write a reading and read it back.** The database `home` is created by the first write.

```sh
export INFLUXDB3_HOST_URL="https://<app>.fly.dev"
export INFLUXDB3_AUTH_TOKEN="<token>"
curl "$INFLUXDB3_HOST_URL/api/v3/write_lp?db=home" -H "Authorization: Bearer $INFLUXDB3_AUTH_TOKEN" --data-binary "climate,room=kitchen temp=21.5"
curl -G "$INFLUXDB3_HOST_URL/api/v3/query_sql" -H "Authorization: Bearer $INFLUXDB3_AUTH_TOKEN" --data-urlencode "db=home" --data-urlencode "q=SELECT * FROM climate"
```

**With the `influxdb3` command** ([install it](https://docs.influxdata.com/influxdb3/core/install/)) and the same two variables, make a database that deletes readings after 30 days, and query it:

```sh
influxdb3 create database --retention-period 30d metrics
influxdb3 query --database metrics "SHOW TABLES"
```

**From another app in the same Fly.io organization,** use `http://<app>.internal:8181` and the token, without TLS.

**Telegraf:** use its `influxdb_v2` output, with the address in `urls`, the token in `token`, a database name in `bucket`, and an empty `organization`.

**Grafana:** add an InfluxDB data source with the address, the query language SQL, a database name and the token. For the private `http://` address, turn on **Insecure Connection**.

**Clients for InfluxDB 1 and 2** can write with their own paths, `/write` and `/api/v2/write`. Queries use SQL or InfluxQL. InfluxDB 3 Core doesn't run Flux.

## Take it off the internet

If only your apps on Fly.io use it, remove `[http_service]` and `[http_service.http_options]` from the app's `fly.toml` (after a dashboard launch, `fly config save -a <app>` writes it) and run `fly deploy`. Then run `fly ips list -a <app>`, and `fly ips release <address> -a <app>` for each address. `fly proxy 8181 -a <app>` opens a tunnel from your computer, and the address is then `http://127.0.0.1:8181`.

## Known limits

- **One query can read about 3 days of data.** Core keeps one file or more for each 10 minutes, and refuses a query that needs more than 432 files. Ask for a shorter time range, or raise the limit with `INFLUXDB3_QUERY_FILE_LIMIT = "2000"` under `[env]`, which reads about 2 weeks and uses more memory. Very heavy writing makes more files, so the range gets shorter. InfluxData sells the Enterprise edition for long history.
- **Every token is an admin token.** It can read and delete everything, and run Python code on the server. Give each device or app a token of its own, so you can revoke one: `fly ssh console -a <app> -C "influxdb3 create token --admin --name <name>"`, and `influxdb3 delete token --token-name <name>`. Tokens with fewer rights are in the Enterprise edition.
- **One Machine only.** The data is on one volume, with no replica and no failover. A deploy or a restart stops the database for about 10 seconds, and Telegraf sends what it missed afterwards. InfluxData suggests Core for edge, single-server and non-critical work.
- **2 GB is a small server.** With 4 million rows loaded, six very large queries, four readers and four writers ran at once for 35 seconds. Most of the large queries and some small ones stopped with a memory error, and the server stayed up with 452 MB free. Every row it accepted was there afterwards.
- **No web interface.** Use Grafana, the `influxdb3` command, or InfluxData's separate [InfluxDB 3 Explorer](https://docs.influxdata.com/influxdb3/explorer/).
- **It sends usage numbers to InfluxData,** such as memory use and rows written. To stop that, add `INFLUXDB3_DISABLE_TELEMETRY_UPLOAD = "true"` under `[env]`, and run `fly deploy`.
- Not tested: object storage in place of the volume, moving data from InfluxDB 1 or 2, and InfluxDB 3 Explorer.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up** while nothing writes, then download the file:

```sh
fly ssh console -C "tar -czf /var/lib/influxdb3/backup.tgz -C /var/lib/influxdb3/data/node0 --ignore-failed-read snapshots dbs wal catalog"
fly ssh sftp get /var/lib/influxdb3/backup.tgz influxdb.tgz
fly ssh console -C "rm /var/lib/influxdb3/backup.tgz"
```

  On a new server, `snapshots` and `dbs` don't exist yet, and the two `Cannot stat` warnings are normal. The file holds the data and the tokens, but not your plugins. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Restore on a new server.** This replaces everything on it, and the tokens of the first server work afterwards:

```sh
fly ssh sftp put influxdb.tgz /var/lib/influxdb3/backup.tgz
fly ssh console -C "sh -c 'cd /var/lib/influxdb3 && rm -rf data/node0 && mkdir data/node0 && tar -xzf backup.tgz -C data/node0 && chown -R influxdb3:influxdb3 data && rm backup.tgz'"
fly secrets set INFLUXDB3_AUTH_TOKEN="<first server's token>" -a <app>
```

  Setting the token also restarts the server.

- **Update:** make a backup, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://docs.influxdata.com/influxdb3/core/release-notes/) first, because some updates change the files so that the older version can't read them.
- **A smaller Machine:** under `[[vm]]`, set `size = "shared-cpu-1x"` and `memory = "1gb"`. Under `[env]`, set `INFLUXDB3_FORCE_SNAPSHOT_MEM_SIZE = "50mb"`. Then run `fly deploy`.
- **A larger Machine:** change `memory` under `[[vm]]`, raise `INFLUXDB3_FORCE_SNAPSHOT_MEM_SIZE` in step with it, and run `fly deploy`. That setting is how much new data InfluxDB keeps in memory before it writes files.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`the request was not authenticated`.** The token is missing or wrong. Send it as `Authorization: Bearer <token>`.
- **Someone else has your admin token.** Make a new one, which stops the old one, and give it to the app:

```sh
fly ssh console -a <app> -C "sh -c 'echo yes | influxdb3 create token --admin --regenerate'"
fly secrets set INFLUXDB3_AUTH_TOKEN="<new token>" -a <app>
```

- **`Query would scan 432 Parquet files`.** The time range is too long. See Known limits.
- **`Not enough memory to continue external sort`** or **`Resources exhausted`.** The query needs more memory than the server has. Read a shorter time range, or give the Machine more memory. If a small query gets it, a large one was running at the same time, so run it again.
- **`ModuleNotFoundError` in the log after you add a plugin.** Install what it needs: `influxdb3 install package <name>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.43 | `iad` | 40 s |

Requests with no token asked for a new admin token and for the list of databases, again and again. All were refused, from the first answer after the launch, through a restart and through a deploy. The generated token wrote and read data, and after `--regenerate` only the new one worked.

On Dec 25, 2026, with HTTPS turned on by hand, 16 kinds of request without a token or with a wrong one were refused. The `influxdb3` command through the tunnel, the Python client, Telegraf, Grafana and another app on the private network all worked. Data and tokens survived a restart, a redeploy and an update from 3.11 to 3.12, and a backup restored on a second server.

The logo is [`influx-logo-cubo-dark.png`](https://github.com/influxdata/docs-v2/blob/c2911bf6b51838f3fd9fdb44383c9ed4529ee1da/static/img/influx-logo-cubo-dark.png) from the InfluxData docs repository. InfluxDB® is a trademark registered by InfluxData, and Telegraf™ is a trademark owned by InfluxData, which is not affiliated with, and does not endorse, this template.
