Search your own text, images and products by what they mean, and let the database do the work of understanding them. [Weaviate](https://weaviate.io) is an open source vector database, and an alternative to Pinecone that you can host yourself. It stores your data and its embeddings side by side. Send it plain text and it can call a model from OpenAI, Cohere or Google to turn that text into embeddings, for new records and for each search. That leaves less code for you to write than with most vector databases, and when you host it yourself, the bill is one small server.

This template runs Weaviate on Fly.io with a disk for your data, an HTTPS address, the fast gRPC port open and an API key made for you, so you can connect a few minutes after you choose Deploy.

## What you can do with Weaviate

- **Build a chatbot that knows your docs.** Load your help pages, find the passages that fit a question, and let a model write the answer in the same request.
- **Search text without making embeddings yourself.** Name a model provider when you create a collection, and Weaviate asks it for the embeddings.
- **Combine meaning with exact words.** Hybrid search blends both, so "quiet laptop" and an exact model number work in one search box.
- **Find things that look alike.** Store image embeddings and show the ten chairs closest to the one in a photo.
- **Keep each customer's data apart.** Multi-tenancy gives every customer their own part of a collection, for an app with many accounts.
- **Give an AI agent something to look things up in.** The agent searches past tickets or notes, with filters for date, author or team.

## Weaviate compared with other tools

The first question is who makes the embeddings, your code or the database. The second is who runs the server.

### Weaviate vs Pinecone

Pinecone is a hosted service with nothing to install, and it can make embeddings too. Its paid plans follow what you store, write and read. Weaviate is open source, so you can run it on your own server, read the code and keep the data in a place you choose. Pick Pinecone if you never want to run a server. Pick Weaviate if you want a fixed cost, or you must keep the data yourself.

### Weaviate vs Qdrant

Qdrant is open source and small, and it comes with a web dashboard. When you host it yourself, your code makes the embeddings. Weaviate can call the model provider for you, and it can pass the results to a model that writes an answer. Pick Qdrant if your app already makes its own embeddings. Pick Weaviate if you want to send text and get results. Fly.io has a template for each.

### Weaviate vs pgvector

pgvector adds vector search to Postgres, which is a good place to start when your data already lives there. Weaviate is a database built for search, with keyword search, hybrid search and model providers included. Pick pgvector for a simple search beside your existing tables. Pick Weaviate when search is the product, or when you would write the hybrid and embedding parts by hand.

### Weaviate vs Milvus

Milvus is made for very large collections, and its full version runs as several services with storage and a message queue beside them. Weaviate runs as one program with one disk. Pick Milvus if you have billions of vectors and a team to run it. Pick Weaviate if you want one server that you can understand.

## Weaviate Cloud or self-hosting

Weaviate, the company, sells Weaviate Cloud. It has a free plan with limits and paid plans that add backups, replication, an uptime guarantee and support. It also has services that you don't get on your own server: embedding models that Weaviate hosts, and the Query Agent, which turns a question into database queries. See the [pricing page](https://weaviate.io/pricing).

Self-hosting gives you the open source database with the same client libraries, and no limit on collections or objects. A paid Enterprise Edition adds features for larger setups, such as shards that repair themselves and API keys that expire. Search, filters, hybrid search, multi-tenancy and the model providers are in the free edition.

## Hosting Weaviate on Fly.io

This template runs Weaviate's official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your collections. Weaviate starts open to everyone by default, so the launch makes a strong API key, keeps it as a Fly.io secret and turns anonymous access off before the first start.

Weaviate's clients talk to two ports, one for REST and one for gRPC. The template opens both with TLS, and you don't have to set up a second address. Weaviate's usage reports to its makers are off.

## Why run Weaviate on Fly.io

- **Both ports work from the start.** Many hosts give an app one web port, and Weaviate's clients need gRPC too. Here a client connects from anywhere with the address and the key.
- **A short trip from your app.** Apps in the same Fly.io organization reach Weaviate over a private network, away from the public internet.
- **Your customers' words stay on your disk.** Records and embeddings sit on a Volume that is encrypted at rest, in the region you choose, and the API key is encrypted in a vault.
- **A cost you can predict.** You pay for a server and a disk, not for each query or each stored vector.
- **Room to grow.** Give the Machine more memory and the Volume more space when your collections need it.

## After you deploy

1. Save the API key that the deploy shows you.
2. Install a Weaviate client for Python, TypeScript, Go, Java or C#.
3. Connect with the app's address, port 443 for HTTP and port 50051 for gRPC.
4. Create a collection and add your first objects. To let Weaviate make the embeddings, send your model provider's key with the connection.

The deploy notes below have the connection code to copy, backups and updates.

## Questions

### Is Weaviate free?

Yes. The database is open source under the BSD 3-Clause license, and you can use it in a commercial product. A paid Enterprise Edition adds features for larger setups. You also pay for the server, and your model provider bills you for embeddings if you use one.

### How much does it cost to self-host Weaviate?

{cost} The software costs nothing, so the cost is one small Machine and a Volume, however many searches you run. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Weaviate?

Pinecone, for a hosted service. Qdrant, for a smaller open source server with a dashboard. pgvector, if you already run Postgres. Milvus, for very large collections, and Chroma, for prototypes.

### Does Weaviate create embeddings?

Yes, through a model provider. You choose one for each collection, such as OpenAI, Cohere or Google, and send that provider's key when you connect. You can also make the embeddings yourself and send them with your data.

### Does Weaviate have a web interface?

The server has an API and no web page. Weaviate Cloud's console has tools to browse and query data. With your own server, you work through a client library or `curl`.

### How much memory does Weaviate need?

It depends on how many vectors you store and how long they are, because Weaviate keeps its search index in memory. The server in this template suits a first project. For more, raise the Machine's memory or turn on compression for the collection.

### Does Weaviate work with LangChain and LlamaIndex?

Yes. Both have a Weaviate integration, and so do Haystack and n8n. Each needs the address, the two ports and the API key.

### Is my data safe in Weaviate?

Every request for data needs the API key, and all traffic uses TLS. The Volume is encrypted at rest, and Fly.io takes a snapshot of it each day. Weaviate can also make a backup of its own, for you to download and keep somewhere else.

## Deploy Weaviate on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the API key and the address with both ports. A few minutes later you connect from your own code and search your data by meaning.

## Links

- [Weaviate website](https://weaviate.io)
- [Weaviate docs](https://docs.weaviate.io/weaviate)
- [Weaviate source on GitHub](https://github.com/weaviate/weaviate)
- [Model providers](https://docs.weaviate.io/weaviate/model-providers)
- [Weaviate Cloud pricing](https://weaviate.io/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
