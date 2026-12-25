# Meilisearch

[Meilisearch](https://www.meilisearch.com) is a search engine for your site or app: send it your products, articles or users, and it answers as people type, typos included. This template runs the official Community Edition image, version 1.60.2.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/meili_data`, for the indexes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One secret,** `MEILI_MASTER_KEY`, generated at launch. Every request needs it, or a key that Meilisearch made from it.
- **Two settings:** `MEILI_NO_ANALYTICS` turns off usage reports to Meilisearch, and `MEILI_HTTP_ADDR` lets apps on your private network connect.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

Meilisearch has no accounts and, in production mode, no web page. You use it through its API.

1. Save the master key from the launch, and ask for the other keys:

   ```
   curl https://<app>.fly.dev/keys -H 'Authorization: Bearer <master key>'
   ```

   Use **Default Search API Key** in web pages: it can only search. Use **Default Admin API Key** on your server, to add documents and change settings.
2. Add a few documents:

   ```
   curl -X POST 'https://<app>.fly.dev/indexes/books/documents?primaryKey=id' -H 'Authorization: Bearer <admin key>' -H 'Content-Type: application/json' -d '[{"id":1,"title":"Dune"},{"id":2,"title":"Emma"}]'
   ```
3. Search, with a typo:

   ```
   curl 'https://<app>.fly.dev/indexes/books/search?q=dunne' -H 'Authorization: Bearer <search key>'
   ```

## Why the Machine stays on

Visitors search at any hour, and the first search after a stop would wait for a start. Meilisearch also works in the background after it accepts documents, and a stop in the middle of a large import would delay it. If only a test site uses it, set `auto_stop_machines = "stop"` and `min_machines_running = 0` in `fly.toml` and deploy.

## Known limits

- **512 MB is the size.** It indexed 31,944 movies (a 16 MB file) in 25 seconds, which took 181 MB of the volume. Ten clients searching at once for 30 seconds got 817 answers with no errors, half of them in 0.38 seconds or less, network included, and 221 MB stayed free.
- **Indexing needs more than searching.** For hundreds of thousands of documents, raise `memory` in `fly.toml` first, and send the documents in batches.
- **The index takes many times the size of your data,** about 11 times in the test. Check `fly ssh console -a <app> -C "df -h /meili_data"`, and make the volume larger with `fly volumes extend <volume id> -s <GB>`.
- **One Machine only.** The index is on one volume, so a second Machine would be a separate, empty Meilisearch. Sharding belongs to the paid Enterprise Edition.
- **A deploy stops searches for a few seconds.**
- Not tested: AI-powered search with an embedder, and a volume that is full.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. An update changes the database, and an older version can't read it after.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, add `MEILI_UPGRADE_DB = "true"` under `[env]`, then run `fly deploy`. A new tag with the old digest deploys the old version. When the search works again, take the `MEILI_UPGRADE_DB` line out.
- **Back up:** ask for a dump, a file that any later version can import: `curl -X POST https://<app>.fly.dev/dumps -H 'Authorization: Bearer <master key>'`. `curl 'https://<app>.fly.dev/tasks?types=dumpCreation' -H 'Authorization: Bearer <master key>'` shows its `dumpUid` when it is done. Copy it to your computer with `fly ssh sftp get /meili_data/dumps/<dumpUid>.dump -a <app>`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Replace the master key:** `fly secrets set MEILI_MASTER_KEY=<new> -a <app>`. All the other keys change with it, so ask for them again and update your apps.
- **Apps in the same organization** can call `http://<app>.internal:7700` over the private network.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app.

## Troubleshooting

- **The Machine stops right after an update, and the logs say "Your database version … is incompatible".** `MEILI_UPGRADE_DB = "true"` is missing from `[env]` in `fly.toml`. Add it and deploy. The data is still there.
- **A request answers 401 or 403.** The key is missing, wrong or not allowed to do that. To read the master key: `fly ssh console -a <app> -C "printenv MEILI_MASTER_KEY"`.
- **New documents don't show up.** Meilisearch adds them in the background. `/tasks` shows if the work is waiting, done or failed, and why.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 21 s |

A search for "batmn" found Batman among the 31,944 movies. The index was still there after a restart and a redeploy. The search key could search and nothing else, and a request with no key got 401. A dump downloaded. An app on 1.59.0 upgraded to 1.60.2 with its data. A second app with the final settings was healthy in 21 seconds, and answered at its `.internal` address.

The logo is [`assets/logo.svg`](https://github.com/meilisearch/meilisearch/blob/0c7f8f472f1ab978256a83c4825899bd53cba075/assets/logo.svg) from the Meilisearch repo.
