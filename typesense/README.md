# Typesense

[Typesense](https://typesense.org) is a search engine for websites and apps. It answers while people type, and still finds the right thing when they misspell it. This template runs the official image, version 30.2.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/data`, for your collections. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **One generated secret:** `TYPESENSE_API_KEY`, the admin key.
- **An HTTPS address** for the API. Typesense has no web page of its own.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First search

1. Copy the admin key from the deploy's first step. To read it again: `fly ssh console -a <app> -C "printenv TYPESENSE_API_KEY"`.
2. In a terminal, set the two values: `export TS=https://<app>.fly.dev KEY=<admin key>`
3. Make a collection, add two books and search with a typo:

```sh
curl "$TS/collections" -H "X-TYPESENSE-API-KEY: $KEY" \
  -d '{"name": "books", "fields": [{"name": "title", "type": "string"}]}'
curl "$TS/collections/books/documents" -H "X-TYPESENSE-API-KEY: $KEY" -d '{"title": "Harry Potter"}'
curl "$TS/collections/books/documents" -H "X-TYPESENSE-API-KEY: $KEY" -d '{"title": "The Hunger Games"}'
curl "$TS/collections/books/documents/search?q=hary+poter&query_by=title" -H "X-TYPESENSE-API-KEY: $KEY"
```

4. **Make a search-only key for your web page.** The admin key must stay on your server:

```sh
curl "$TS/keys" -H "X-TYPESENSE-API-KEY: $KEY" \
  -d '{"description": "Website search", "actions": ["documents:search"], "collections": ["books"]}'
```

In a Typesense client, the node is host `<app>.fly.dev`, port `443`, protocol `https`. **From another app in the same Fly.io organization,** use host `<app>.internal`, port `8108`, protocol `http`, with the same keys.

## Known limits

- **One Machine only.** Typesense can run as a cluster of three or more, and this template doesn't set that up. A deploy or a restart stops searches for a few seconds.
- **The index lives in memory.** Typesense's docs say to plan for two to three times the size of the fields you search on. 50,000 records of about 30 words each left 344 MB free at 512 MB while ten clients searched for 40 seconds, with no errors. At 256 MB the same load passed with 83 MB free. For more data, raise `memory` under `[[vm]]` in `fly.toml`.
- **A large collection takes time to load after a restart,** because Typesense builds the index in memory again. Until then `/health` says it isn't ready.
- Not tested: an upgrade, restoring a backup, and semantic search with an embedding model, which needs more memory.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** read the [release notes](https://github.com/typesense/typesense/releases), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** ask Typesense for a copy it has finished writing, then download it to your computer:

```sh
curl -X POST "$TS/operations/snapshot?snapshot_path=/tmp/backup" -H "X-TYPESENSE-API-KEY: $KEY"
fly ssh sftp get -R /tmp/backup typesense-$(date +%F)
```

  The copy in `/tmp` isn't on the volume, and the next restart clears it. Many teams also keep the records in their main database, so they can build the search again from there. Fly.io's daily snapshots, kept 5 days, are another copy.
- **Change the admin key:** `fly secrets set TYPESENSE_API_KEY=<new key>`. Keys you made through the API keep working.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`Forbidden - a valid x-typesense-api-key header must be sent`.** The key is missing, wrong, or not allowed to do this. A search-only key can only search the collections you named.
- **`Not Ready or Lagging`.** Typesense is still loading the index after a start. Wait, and check `https://<app>.fly.dev/health`.
- **`connection refused` on `<app>.internal`.** `TYPESENSE_API_ADDRESS = "::"` is missing from `[env]` in `fly.toml`. Without it, Typesense listens on IPv4 only.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 25 s |
| Dec 25, 2026 | v0.5.42 | `iad` | 23 s |

A search for "hary poter" found "Harry Potter", before and after a restart and a redeploy. A request with no key and one with a wrong key got 401, and a search-only key could search but not delete. Another app reached port 8108 on the private network. The backup commands above worked with 20,000 records, also when an older copy was still in `/tmp/backup`.

The logo is [`favicon.png`](https://typesense.org/favicon.png) from Typesense's website.
