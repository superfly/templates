# Chroma

[Chroma](https://www.trychroma.com) is a vector database: it stores texts with their embeddings and finds the ones closest in meaning, for AI search, chatbots and agents. This template runs the official image of the open source server, version 1.5.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on.
- **One volume:** 10 GB at `/data`, for the documents, metadata and indexes. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **No public address, and no password.** Chroma removed its built-in login in version 1.0, so the private network is the only lock. Your other apps reach Chroma over your Fly.io organization's private network, and you reach it through a tunnel.

## Monthly cost

About $14.89 in Ashburn (`iad`): $13.39 for the Machine and $1.50 for the volume.

## First connection

1. **Open a tunnel** from your computer, and leave it running: `fly proxy 8000 -a <app>`. You need [flyctl](https://docs.fly.io/flyctl/install).
2. **Install the Python client,** in a second terminal: `pip install chromadb "tokenizers<1"`. Without the second part, Chroma 1.5.9 stops with an error the first time it makes an embedding.
3. **Store three notes and ask a question:**

```python
import chromadb

client = chromadb.HttpClient(host="localhost", port=8000)
notes = client.get_or_create_collection("notes")
notes.add(
    ids=["1", "2", "3"],
    documents=["The invoice is due on Friday", "The cat sleeps on the sofa", "Payment terms are 30 days"],
)
print(notes.query(query_texts=["when do I have to pay?"], n_results=2)["documents"])
```

It prints the two notes about payment. The client makes the embeddings on your computer with a small free model, which it downloads once. The server only stores and searches them.

**From another app in the same Fly.io organization,** use the host `<app>.internal` and port 8000, without TLS:

```python
client = chromadb.HttpClient(host="<app>.internal", port=8000)
```

```typescript
import { ChromaClient } from "chromadb";

const client = new ChromaClient({ host: "<app>.internal", port: 8000 });
```

**When your app makes its own embeddings,** for example with OpenAI, install the smaller `chromadb-client` package, and pass `embedding_function=None` and your vectors.

**LangChain:** pass the client to `langchain_chroma.Chroma(client=client, ...)`.

## Known limits

- **Everyone who can reach the server can read, change and delete everything.** That is every app and every member of your Fly.io organization. Don't give the app a public address. For people outside, put an app of your own with a login in front of it.
- **Let only trusted apps write to it.** A collection can store the name of an embedding model, and the Python client loads that model when it opens the collection to add or search texts. Someone who can write to the server could name a model that runs their code in your app. Passing your own vectors avoids this.
- **Open security notices name Chroma up to 1.5.9,** the newest release. The most serious one, CVE-2026-45829, is in the older Python server. This image has only the Rust server and no Python, and [the people who found the fault](https://www.hiddenlayer.com/research/chromatoast-served-pre-auth) say that the Rust server isn't affected. Scanners still report it for the Python package in your app.
- **The index must fit in memory.** 162,500 documents of 150 words, with 1,536 numbers for each embedding, left about 600 MB free on this 2 GB server. Smaller embeddings leave room for more documents.
- **The first search after a restart is slow for a large collection,** because Chroma loads its whole index then. With those 162,500 documents it took about a minute, and later searches took about 11 ms.
- **A big import is slow on shared CPUs.** About 31,000 of those documents took nearly 5 minutes here. See [Update and back up](#update-and-back-up) for a faster way.
- **One Machine only.** The data is on one volume, with no replica and no failover. A deploy or a restart stops the database for a few seconds.
- **Chroma is joining Replit.** Its hosted service, Chroma Cloud, is closing, and the open source database continues under the Apache 2.0 license, as [Chroma's post of October 23, 2026](https://www.trychroma.com/blog/chroma-joins-replit) says.
- **Some features don't run on a self-hosted server,** such as collection forking and the `search()` call for hybrid search. `query()` and `get()` with metadata filters, `$contains` and `$regex` work.
- Not tested: data from Chroma 0.x, and OpenTelemetry traces.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up** while nothing writes, then download the file:

```sh
fly ssh console -C "tar -czf /tmp/chroma.tgz -C /data ."
fly ssh sftp get /tmp/chroma.tgz chroma.tgz
```

  Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Restore on a new server.** This replaces everything on it:

```sh
fly ssh sftp put chroma.tgz /tmp/chroma.tgz
fly ssh console -C "sh -c 'rm -rf /data/* && tar -xzf /tmp/chroma.tgz -C /data'"
fly apps restart <app>
```

- **Update:** make a backup, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [migration notes](https://docs.trychroma.com/docs/overview/migration) first.
- **A larger Machine:** change `size` and `memory` under `[[vm]]`, and run `fly deploy`.
- **For a big import,** set `size = "performance-8x"` and `memory = "16gb"`, run `fly deploy`, import from an app on Fly.io, then set the old values back and deploy again. You pay the higher price only for that time.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`Tokenizer object has no attribute 'enable_truncation'`.** The newest `tokenizers` package doesn't work with Chroma 1.5.9. Run `pip install "tokenizers<1"`.
- **`Error loading hnsw index`.** The Machine has too little memory for the collection. Raise `memory` under `[[vm]]`, and run `fly deploy`. The data is still there.
- **`Could not connect to a Chroma server`.** On your computer, the `fly proxy` command isn't running. In an app, check that it is in the same Fly.io organization.
- **`Expected a name containing 3-512 characters`.** The collection name is too short.
- **`The v1 API is deprecated`.** The client is older than version 1.0. Update it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 15 s |

The Python and TypeScript clients and LangChain worked through the tunnel, and the Python client from another app on the private network. After a kill in the middle of writes, all 6,230 confirmed documents were there. The data also survived a redeploy and an update from 1.5.8 to 1.5.9, and a backup and a volume snapshot each restored on another server.

The logo is [`favicon.svg`](https://github.com/chroma-core/chroma/blob/5d40e7f9ed8bacd54c087e56b6eb3c6e38e300b8/docs/mintlify/images/favicon.svg) from the Chroma repository.
