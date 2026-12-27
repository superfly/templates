# Qdrant

[Qdrant](https://qdrant.tech) is a vector database. It stores the embeddings that AI models make from text, images or other data, and finds the closest matches, with filters on your own fields. This template runs the official image, version 1.21.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 3 GB at `/qdrant/storage`, for collections and snapshots. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **One generated secret:** `QDRANT__SERVICE__API_KEY`, with full access to every collection.
- **An HTTPS address** for the REST API and the dashboard. gRPC, on port 6334, is on the private network only.

Qdrant's usage reports to its makers are off (`QDRANT__TELEMETRY_DISABLED`).

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Copy the API key from the deploy's first step. To read it again: `fly ssh console -a <app> -C "printenv QDRANT__SERVICE__API_KEY"`.
2. Open `https://<app>.fly.dev/dashboard` and paste the key.
3. Open **Tutorial** to make a first collection, or connect your app:

```python
from qdrant_client import QdrantClient

client = QdrantClient(url="https://<app>.fly.dev", port=443, api_key="<key>")
```

`port=443` matters: the Python client uses port 6333 when you leave it out, and that port isn't public.

**From another app in the same Fly.io organization,** use the private address, with the same key: `http://<app>.internal:6333` for REST and `<app>.internal:6334` for gRPC. Start the REST address with `http://`: the private network needs no TLS.

## Known limits

- **One Machine only.** The data is on one volume, with no replica. A deploy or a restart stops searches for a few seconds.
- **Memory grows with your vectors.** With 20,000 vectors of 384 dimensions, ten clients that searched with a filter for 40 seconds got no errors, and about 380 MB stayed free. At 256 MB the same load passed with 142 MB free. For more vectors, raise `memory` under `[[vm]]` in `fly.toml`, or use Qdrant's quantization and on-disk vectors.
- **The key can do everything.** Never put it in a web page. For an app that only searches, add a read-only key (below).
- **The dashboard's page itself loads without the key.** It shows no data until you enter one.
- **Anyone can read the version** at the app's root address. Qdrant leaves that page and its health checks open.
- Not tested: an upgrade, restoring a snapshot, and moving data from another vector database.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Don't skip a minor version: Qdrant's [upgrade guide](https://qdrant.tech/documentation/upgrades/) says to go to the latest patch of each one in turn.
- **Back up a collection:** make a snapshot on the collection's page in the dashboard and download it, or call `POST /collections/<name>/snapshots`. Keep the file somewhere else. Snapshots stay on the volume until you delete them, so delete the old ones. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Add a read-only key:** `fly secrets set QDRANT__SERVICE__READ_ONLY_API_KEY=<key>`. It can search every collection and change nothing.
- **Change the main key:** `fly secrets set QDRANT__SERVICE__API_KEY=<new key>`. The app restarts, and the old key stops working.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **The client times out.** It is using port 6333 on the public address. Set the port to 443.
- **`401` or `Must provide an API key`.** Send the key in the `api-key` header, or as `Authorization: Bearer <key>`.
- **`connection refused` on `<app>.internal`.** `QDRANT__SERVICE__HOST = "::"` is missing from `[env]` in `fly.toml`. Without it, Qdrant listens on IPv4 only.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

A request with no key and one with a wrong key got 401. A collection, its points and a snapshot survived a restart and a redeploy, and a search with a filter returned the right point. Another app reached ports 6333 and 6334 on the private network. With the read-only key, searches worked, and every attempt to add, delete or create something got 403.

The logo is [`logomark.svg`](https://github.com/qdrant/landing_page/blob/cd3242392c6fb8ed73100a8de5a47a4eb56c7345/qdrant-landing/themes/qdrant-2024/static/img/brand-resources-logos/logomark.svg) from Qdrant's website repo.
