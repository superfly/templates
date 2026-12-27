Add search by meaning to your app without adding a second database. [pg_pinecone](https://docs.pinecone.io/guides/pg-pinecone/overview) is an open source Postgres extension from Pinecone, the vector database company. It puts Pinecone's search engine inside Postgres, next to your rows, with the same SQL that pgvector users already write. Use it to give an AI assistant the right context, to recommend similar products, or to find the support article that answers a question. If you outgrow one server, the same queries can run on Pinecone's cloud.

This template runs a private Postgres with pg_pinecone and pgvector installed on Fly.io, reachable only from your own network.

## What you can do with pg_pinecone

- **Give your chatbot the right facts.** Store your documents as vectors beside the text, and fetch the closest ones for each question (RAG).
- **Search by meaning, not by spelling.** "Can't sign in" finds the article called "Reset your password".
- **Filter and search in one query.** Ask for the nearest rows of one customer, `WHERE tenant_id = 42`, and still get a full page of results.
- **Recommend what is similar.** Products, songs or articles that sit close together make good suggestions.
- **Join vectors with real data.** Prices, owners and dates are in the same database, so one SQL query has them all.
- **Let an AI agent look things up.** Anthropic's Claude Code or Cursor can search your tables through a Postgres MCP server with a read-only role.

## pg_pinecone compared with other tools

### pg_pinecone vs pgvector

pgvector is the standard vector extension for Postgres, and nearly every host supports it. pg_pinecone uses the same column type and the same operators, with another engine under them. It builds the filter column into the index, and it can hand a table over to Pinecone's cloud. Pick pgvector if it is quick enough today, or if you want a fully managed Postgres. Pick pg_pinecone if filtered searches come back short, or if you expect to grow past one server. This template has both, so you can compare them on your own data.

### pg_pinecone vs a separate vector database

Qdrant, Weaviate and Milvus are databases made for vectors, with many options for very large collections. You then keep two databases in step, because every change to a row has to reach the other one. With an extension there is one database, one backup and one query. Pick a separate database for hundreds of millions of vectors. Pick an extension when the vectors belong to rows you already keep in Postgres.

### pg_pinecone vs Elasticsearch

Elasticsearch is strong at keyword search with rankings, facets and languages, and it can do vectors too. It is also a cluster to look after. If you need a search page with many filters and typo handling, look there. If you need "find rows like this one" in an app on Postgres, an extension is much less work.

## Pinecone's cloud or self-hosting

Pinecone is best known as a hosted vector database. You send vectors to its API, and it scales with no server on your side, with a free starter plan and paid ones by usage. See the [Pinecone pricing page](https://www.pinecone.io/pricing/).

With pg_pinecone, the search runs in your own Postgres, and Pinecone gets nothing unless you add an API key. You can start here, on a server small enough to fit in Fly.io's Free plan, and move one large table to the cloud later, with the same SQL. The extension needs full rights on the server, so most managed Postgres services can't run it. This template gives you a server where it is already installed.

## Hosting pg_pinecone on Fly.io

The template runs Pinecone's own Postgres image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The extensions are ready in the first database at the first start. The launch generates the password and keeps it as a Fly.io secret. The database has no public address. Your apps on Fly.io reach it at a private one, and you connect from your computer through an encrypted tunnel.

## Why run pg_pinecone on Fly.io

- **Not on the internet at all.** Nobody can guess the password of a database they can't reach. Only your organization's private network gets to it.
- **Next to your app.** Put it in the same region as the app that searches, and the query doesn't cross the public internet.
- **Your embeddings stay yours.** With the built-in engine, the vectors and the text they come from stay on your own encrypted Volume.
- **Full rights to Postgres.** You are the superuser, so you can add other extensions and tune the settings.

## After you deploy

1. Open the tunnel with the command from the deploy, and connect with `psql`.
2. Paste the example from the deploy notes. It makes a table, an index and a search.
3. Load your own rows and their vectors, then create an index on them.
4. Give your app the private address as a secret.

The deploy notes below cover the exact commands, updates, backups and memory for large indexes.

## Questions

### Is pg_pinecone free?

Yes. The extension is open source under the Apache 2.0 license, and its built-in engine needs no Pinecone account. Pinecone bills only for the cloud features you turn on with an API key, and Fly.io bills for the server.

### How much does it cost to host pg_pinecone?

{cost} The software costs nothing, so the cost is one small Machine and a Volume. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to pg_pinecone?

pgvector, for vector search on almost any Postgres. Qdrant, Weaviate or Milvus, for a separate vector database. Pinecone's hosted service, for no server at all.

### Does my data go to Pinecone?

Not by default. The built-in engine searches inside your Postgres and never calls Pinecone. Data leaves only if you add an API key and use a feature that needs it, such as the remote engine or keyword search.

### Can I move from pgvector to pg_pinecone?

Yes. Your vector columns and your queries stay the same. You drop the old index and create a new one with pg_pinecone, and Pinecone's docs have a guide for it.

### Should I use Fly.io's Managed Postgres instead?

If pgvector is enough for you, yes. Managed Postgres has pgvector, backups and automatic failover, and this template is one Machine that you look after. Choose this template for Pinecone's engine.

### Where do the embeddings come from?

From an embedding model that you choose. Your app calls a provider such as OpenAI or a model of its own, and saves the result in a vector column. With a Pinecone API key, the extension can also make them for you in SQL.

## Deploy pg_pinecone on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the password. A few minutes later you open the tunnel, paste the example and run your first search by meaning.

## Links

- [pg_pinecone docs](https://docs.pinecone.io/guides/pg-pinecone/overview)
- [pg_pinecone source on GitHub](https://github.com/pinecone-io/pg_pinecone)
- [Storage engines](https://docs.pinecone.io/guides/pg-pinecone/storage-engines)
- [Pinecone pricing](https://www.pinecone.io/pricing/)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
