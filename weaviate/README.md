# Weaviate

[Weaviate](https://weaviate.io) is a vector database. It stores your data with its embeddings, can ask a model provider such as OpenAI to make them, and finds matches by meaning, by keyword or both. This template runs the official image, version 1.41.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 3 GB at `/var/lib/weaviate`, for collections and backups. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **Three generated secrets:** `AUTHENTICATION_APIKEY_ALLOWED_KEYS`, the API key of the user `admin`. Requests without a key are refused. `CLUSTER_BASIC_AUTH_USERNAME` and `CLUSTER_BASIC_AUTH_PASSWORD` are the login for port 7947, and you never need to type them.
- **An address with two ports:** HTTPS on 443 for REST and GraphQL, and gRPC with TLS on 50051. Weaviate's clients need both. Weaviate has no web page of its own.
- **Three ports on your organization's private network:** 8080 for REST, 50051 for gRPC, and 7947, which Weaviate's nodes use to talk to each other. Your apps don't need 7947, and it refuses data requests without its login. Weaviate's other internal ports (7946, 8300 and 8301) are open only inside the Machine, and its profiler is off.

Weaviate's usage reports to its makers are off (`DISABLE_TELEMETRY`).

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra, and so is a model provider.

## First search

1. Copy the API key from the deploy's first step. To read it again: `fly ssh console -a <app> -C "printenv AUTHENTICATION_APIKEY_ALLOWED_KEYS"`.
2. Install the Python client: `pip install -U weaviate-client`
3. Connect, make a collection and search it. This example sends its own vectors, so it needs no model provider:

```python
import weaviate
from weaviate.classes.config import Configure
from weaviate.classes.init import Auth

client = weaviate.connect_to_custom(
    http_host="<app>.fly.dev", http_port=443, http_secure=True,
    grpc_host="<app>.fly.dev", grpc_port=50051, grpc_secure=True,
    auth_credentials=Auth.api_key("<key>"),
)
articles = client.collections.create("Article", vector_config=Configure.Vectors.self_provided())
articles.data.insert({"title": "Reset your password"}, vector=[0.1, 0.9])
articles.data.insert({"title": "Change your plan"}, vector=[0.9, 0.1])
print(articles.query.near_vector(near_vector=[0.2, 0.8], limit=1).objects[0].properties)
client.close()
```

**To let Weaviate make the embeddings,** choose a [model provider](https://docs.weaviate.io/weaviate/model-providers) for the collection, such as `Configure.Vectors.text2vec_openai()`, and send that provider's key when you connect: `headers={"X-OpenAI-Api-Key": "<key>"}`.

**From another app in the same Fly.io organization,** use the host `<app>.internal`, HTTP port `8080` and gRPC port `50051`, with `http_secure=False`, `grpc_secure=False` and the same key.

## Known limits

- **One Machine only.** The data is on one volume, with no replica. A deploy or a restart stops searches for a few seconds.
- **Memory grows with your vectors.** With 20,000 vectors of 384 dimensions, the import had no errors, and ten clients that searched with a filter for 30 seconds got none and left about 220 MB free. For more, raise `memory` under `[[vm]]` in `fly.toml`, and set `GOMEMLIMIT` to about 80% of it. Weaviate can't read a Machine's memory size, so it uses that number to slow down before memory runs out.
- **The key can do everything.** Never put it in a web page.
- **Models that run inside Weaviate's own containers** (the `transformers` and `model2vec` modules) need a second server, and this template doesn't have one. Use a provider with an API, or send your own vectors.
- **This is the free Community Edition.** The [Enterprise Edition](https://docs.weaviate.io/deploy/enterprise) uses the same image with a paid license key.
- Not tested: embeddings from a model provider, an upgrade, and a cluster.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** read the [release notes](https://github.com/weaviate/weaviate/releases), change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The image is on Docker Hub as `semitechnologies/weaviate`.
- **Back up:** ask Weaviate for a backup, wait until its status is `SUCCESS`, then download it:

```sh
export WV=https://<app>.fly.dev KEY=<key>
curl "$WV/v1/backups/filesystem" -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" -d '{"id": "first"}'
curl "$WV/v1/backups/filesystem/first" -H "Authorization: Bearer $KEY"
fly ssh sftp get -R /var/lib/weaviate/backups/first
```

  A backup stays on the volume until you delete it. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Restore a backup** that is on the volume, for a collection that no longer exists: send `{"include": ["Article"]}` to `/v1/backups/filesystem/first/restore`.
- **Change the key:** `fly secrets set AUTHENTICATION_APIKEY_ALLOWED_KEYS=<new key>`. The app restarts, and the old key stops working.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`the gRPC health check against Weaviate could not be completed`.** The client can't reach port 50051. Check `grpc_port=50051` and `grpc_secure=True`, and that your network allows the port.
- **`401` or `anonymous access not enabled`.** Send the key as `Authorization: Bearer <key>`, or as `Auth.api_key("<key>")` in the client.
- **Weaviate restarts during a large import.** It is out of memory. Raise `memory` and `GOMEMLIMIT`, or import in smaller batches.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 22 s |

A request with no key and one with a wrong key got 401. The Python client connected on both ports from the public internet. A collection survived a restart and a redeploy, and vector, filtered and keyword searches returned the right objects. A backup finished, and a deleted collection came back from it. Another app reached ports 8080 and 50051 on the private network. On Dec 25, a new launch refused every data request on port 7947 that had no login or a wrong one, and its collection survived a restart and a redeploy.

The logo is the [avatar](https://github.com/weaviate) of Weaviate's GitHub organization.
