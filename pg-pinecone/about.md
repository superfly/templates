pg_pinecone is an open source Postgres extension from Pinecone, the vector database company. It adds vector search to your own database with the same SQL as the pgvector extension, next to your rows. It suits an app on Postgres that needs search by meaning, recommendations or context for an AI assistant.

## What you can do with pg_pinecone

- Find the rows closest in meaning to a question, with an `ORDER BY` on a vector column.
- Filter by one column during the search, such as `WHERE tenant_id = 42`, and still get a full page of results.
- Let Anthropic's Claude Code or Cursor search your tables, read-only, through a Postgres MCP server.
- Move a table's search to Pinecone's cloud when it outgrows your server, with the same queries, and move it back later.

## Hosting pg_pinecone on Fly.io

pg_pinecone runs inside a Postgres server that you manage, because installing it needs superuser access. Its default engine, `native`, searches inside Postgres and never calls Pinecone. The `remote` engine, keyword search and semantic search use Pinecone's cloud, and need the extension loaded when Postgres starts.

This template runs Pinecone's own Postgres image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The first start creates the `vector` and `pg_pinecone` extensions in the `postgres` database. The launch generates the password. The app has no public address.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Run `fly proxy 5432` and leave it open. In a second terminal, run `psql postgres://postgres@localhost:5432/postgres` and paste the password. To read the password, run `fly ssh console -C "printenv POSTGRES_PASSWORD"`.
2. Load your data, then build the index with `SELECT pinecone.create_index('docs', 'embedding');`, where `docs` is your table and `embedding` its vector column.
3. Give other apps in your Fly.io organization this address as a secret: `postgres://postgres:<password>@<app>.internal:5432/postgres`.
4. Before an update, read the changelog, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, keep the same Postgres version at the end of the tag, and run `fly deploy`. Last, run `ALTER EXTENSION pg_pinecone UPDATE;` in each database that uses it.
5. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, run `fly ssh console -C "pg_dump -U postgres -Fc -f /tmp/backup.dump postgres"`, then `fly ssh sftp get /tmp/backup.dump`.

## Why run pg_pinecone on Fly.io

- **The database isn't on the internet.** Your apps reach it over your organization's private network, and you through `fly proxy`.
- **Embeddings stay on your own encrypted disk.** With the `native` engine, vectors and rows stay on a Volume encrypted at rest.
- **The copy in Pinecone stays current.** On the `remote` engine, a background worker in Postgres sends each change, and the Machine doesn't stop.

## Questions

### Does my data go to Pinecone?

Not until you add an API key with `pinecone.set_api_key()` and use a feature that needs it. The `remote` engine copies a table's vectors, and its filter column if you set one, to a Pinecone index. Keyword and semantic search copy the text columns you choose, and `embed()` and `rerank()` send the text you give them.

### Is pg_pinecone free?

Yes, under the Apache 2.0 license, and the `native` engine needs no Pinecone account. Pinecone bills its cloud features, and Fly.io bills the Machine and the Volume.

### Why not use Managed Postgres?

Fly.io's Managed Postgres supports pgvector but not pg_pinecone. If pgvector is enough for you, choose it: it has automatic failover, and this template's single Machine doesn't.

### How much memory does it need?

Building a `native` index normally holds every vector in memory, about 3.1 GB for a million vectors of 768 dimensions. When that is over half the Machine's memory, the build works from a sample and takes longer. To add memory, raise `memory` under `[[vm]]` in `fly.toml` and deploy.

## Links

- [pg_pinecone website](https://docs.pinecone.io/guides/pg-pinecone/overview)
- [pg_pinecone source on GitHub](https://github.com/pinecone-io/pg_pinecone)
- [Quickstart](https://docs.pinecone.io/guides/pg-pinecone/quickstart)
- [Storage engines](https://docs.pinecone.io/guides/pg-pinecone/storage-engines)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
