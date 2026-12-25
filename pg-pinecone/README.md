# pg_pinecone

[pg_pinecone](https://github.com/pinecone-io/pg_pinecone) is a Postgres extension from Pinecone for vector search inside your own database, with the same SQL as pgvector. When a table outgrows one server, its search can move to an index in Pinecone's cloud while the rows stay in Postgres. This template runs Pinecone's official image, version 0.15.0, with Postgres 18 and pgvector, and no public address.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 3 GB at `/var/lib/postgresql`, for the database. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **One generated secret:** `POSTGRES_PASSWORD`, the password of the `postgres` user.
- **The `vector` and `pg_pinecone` extensions** in the `postgres` database, created on the first boot, with `pg_pinecone` preloaded.
- **No public address.** You connect through a tunnel from your computer. Other apps in your organization connect to `<app>.internal`, port 5432.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Pinecone bills its own usage if you add an API key.

## First connection

You need [flyctl](https://docs.fly.io/flyctl/install) and `psql` on your computer.

1. Open the tunnel: `fly proxy 5432 -a <app>`. If port 5432 is in use on your computer, run `fly proxy 15432:5432 -a <app>` and use port 15432 below.
2. Read the password: `fly ssh console -a <app> -C "printenv POSTGRES_PASSWORD"`
3. Connect: `psql postgres://postgres@localhost:5432/postgres`, and paste the password.
4. Check the setup: `SELECT * FROM pinecone.doctor();`. The `credentials` warning stays until you add an API key.
5. Try a search. The last query returns `4`, the nearest row.

```sql
CREATE TABLE items (id bigint PRIMARY KEY, embedding vector(3));
INSERT INTO items VALUES (1, '[0.1, 0.1, 0.9]'), (4, '[0.95, 0.05, 0.05]');
SELECT pinecone.create_index('items', 'embedding', engine => 'native');
SELECT id FROM items ORDER BY embedding <=> '[1, 0, 0]' LIMIT 1;
```

Another app connects with `postgres://postgres:<password>@<app>.internal:5432/postgres`. Set it as a secret on that app.

**A Pinecone API key is optional.** Search inside Postgres needs none. The remote engine, `embed()`, `rerank()`, and keyword and semantic search do. Get a key at [app.pinecone.io](https://app.pinecone.io), then store it in the database: `SELECT pinecone.set_api_key('YOUR_API_KEY');`. The [pg_pinecone docs](https://docs.pinecone.io/guides/pg-pinecone/overview) cover the rest.

## Known limits

- **One Machine only.** The data is on one volume, with no replica.
- **The password is set once.** The image reads `POSTGRES_PASSWORD` only on the first boot. To change it, run `ALTER USER postgres PASSWORD '<new>';`, then set the secret to the same value, so that step 2 still reads the right one.
- **The extensions are only in the `postgres` database.** In a database you create, run `CREATE EXTENSION vector;` and `CREATE EXTENSION pg_pinecone;`.
- **512 MB is the size.** Ten clients searching 20,000 vectors of 384 dimensions, with inserts, for 60 seconds: no errors, and 318 MB free. At 256 MB the same load passed with only 66 MB free, because Postgres keeps 128 MB of buffers. At 512 MB, 100,000 vectors and an index rebuild left 240 MB free.
- **The volume fills faster than the data.** Postgres keeps up to 1 GB of WAL. After 100,000 vectors, the database used 179 MB and the WAL 497 MB. To grow the volume: `fly volumes extend <volume id> -s <GB> -a <app>`.
- **An upgrade needs one more command.** After you change the image, run `ALTER EXTENSION pg_pinecone UPDATE;` in each database that uses it. Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: a real Pinecone API key (the remote engine, embeddings and keyword search), an upgrade, and a connection from another app. The tunnel uses the same `<app>.internal` address.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the changelog first, and keep the same Postgres version at the end of the tag. Last, run `ALTER EXTENSION pg_pinecone UPDATE;` in each database that uses it.
- **Back up:** run `fly ssh console -C "pg_dump -U postgres -Fc -f /tmp/backup.dump postgres"`, then `fly ssh sftp get /tmp/backup.dump`. It leaves out your other databases and the Pinecone key. With the key, a restored copy can overwrite the same Pinecone index. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Index your own table:** `SELECT pinecone.create_index('docs', 'embedding');`, where `docs` is your table and `embedding` its vector column. To filter by a column, add `, filter_column => 'tenant_id'` after `'embedding'`.
- **What goes to Pinecone after you add a key:** the `remote` engine copies a table's vectors, and its filter column if you set one. Keyword and semantic search copy the text columns you choose, and `embed()` and `rerank()` send the text you give them.
- **Memory for large indexes:** building a `native` index normally holds every vector in memory, about 3.1 GB for a million vectors of 768 dimensions. When that is over half the Machine's memory, the build works from a sample and takes longer. Raise `memory` under `[[vm]]` in `fly.toml`, and `size` if the deploy refuses it.

## Troubleshooting

- **`function pinecone.create_index does not exist`.** The extensions aren't in this database. Run `CREATE EXTENSION vector;` and `CREATE EXTENSION pg_pinecone;`. In the `postgres` database, it means the first boot failed: Postgres runs the setup only while the volume is empty, so the logs of the first deploy show why.
- **`psql` says "server closed the connection unexpectedly".** Stop `fly proxy` and start it again. It happened once in the test, after a deploy.
- **`pinecone.doctor()` shows `reachability` as `fail` with HTTP 401.** Pinecone refused the stored key. Run `pinecone.set_api_key` again with the right one.
- **The Machine logs an illegal instruction and stops.** pg_pinecone's x86 build needs a CPU with x86-64-v3. Deploy in another region.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 31 s |

The search above returned the nearest row, and the table survived a restart and a redeploy. A wrong password was refused, and the app had no public IP address.

Based on Pinecone's guide for Fly.io in [superfly/docs#2660](https://github.com/superfly/docs/pull/2660).

The logo is the mark from [`docs/_static/pinecone-logo.svg`](https://github.com/pinecone-io/pinecone-python-client/blob/93ff32211b2720011531d4dcd2e7d35a0c1f4b0f/docs/_static/pinecone-logo.svg) in Pinecone's Python client repo, without the word "Pinecone".
