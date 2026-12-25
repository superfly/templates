Let your app search by meaning, and stop paying for every query. [Qdrant](https://qdrant.tech) is an open source vector database that you host yourself, and a popular alternative to Pinecone. It stores the embeddings that AI models make from your text, images or products, and finds the closest matches with filters on your own fields. Developers pick it because it is free under the Apache 2.0 license, keeps company data on their own server, and has official clients for Python, TypeScript, Go, Rust, Java and .NET.

This template runs Qdrant on Fly.io with a disk for your vectors, an HTTPS address and an API key made for you, so your first search is a few minutes away.

## What you can do with Qdrant

- **Ground a chatbot in your own documents.** Store your help center as embeddings, fetch the closest passages for each question, and let the model answer from them (RAG).
- **Find what people mean.** A search for "can't log in" brings up the article called "Reset your password".
- **Search and filter in one request.** Ask for running shoes that look like this photo, in size 42, in stock and under a price limit.
- **Recommend the next thing.** Give Qdrant the songs a listener liked and the ones they skipped, and get back the ones that fit.
- **Mix meaning with exact words.** Hybrid search joins semantic matches with keyword matches, so a part number still finds the right part.
- **Give a coding agent a place for notes.** Qdrant's own MCP server lets assistants such as Anthropic's Claude save and look up what they learned.

## Qdrant compared with other tools

Most teams choose between a hosted service, an extension for the Postgres they already run, and another open source vector database.

### Qdrant vs Pinecone

Pinecone is a hosted service with nothing to run. It can make the embeddings for you, and its paid plans grow with what you store, write and read. You can't download it and run it on a small server of your own. Qdrant is open source, so a busy search page costs the same as a quiet one until you need a bigger server. Pick Pinecone if you never want to think about a server. Pick Qdrant if you want a bill that doesn't follow your traffic, and data that stays with you.

### Qdrant vs pgvector

pgvector adds vector search to Postgres, so your vectors sit beside your rows and one SQL query reaches both. Qdrant is a separate database built only for this job, with filters inside the search index, hybrid search, and compression that fits more vectors in less memory. Pick pgvector if you already run Postgres and your search is simple. Fly.io's pg_pinecone template gives you a Postgres that has it. Pick Qdrant when search is a main feature, or when filtered searches in Postgres get slow or come back short.

### Qdrant vs Weaviate

Weaviate is open source too, and it can call a model provider for you, so you send text and it stores the embeddings. Qdrant leaves that step to your code, so there is less to set up on the server. Pick Weaviate if you want the database to make the embeddings. Pick Qdrant if your app already makes them, or if you want a small server with a plain API. Fly.io has a template for each.

### Qdrant vs Chroma

Chroma is loved for prototypes, because it runs inside a Python script with one import. Qdrant is a server from the start, with API keys, snapshots and a dashboard, and its Python client also has a local mode for tests. Pick Chroma for a notebook. Pick Qdrant for the version your users will touch.

## Qdrant Cloud or self-hosting

Qdrant sells a hosted version, Qdrant Cloud, with a free cluster for prototypes and paid clusters that add backups, high availability and an uptime guarantee. It can also make embeddings for you with models that Qdrant hosts. See the [pricing page](https://qdrant.tech/pricing/).

Self-hosting gives you the same open source engine and the same API, with your data on your server and nobody counting your clusters. Doing it safely takes some care: Qdrant starts with no password at all, so a server set up in a hurry is open to anyone who finds it. This template turns the API key on before the first start, and adds the disk and HTTPS.

## Hosting Qdrant on Fly.io

This template runs Qdrant's official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your collections and snapshots. The launch makes a strong API key and keeps it as a Fly.io secret. The REST API and the web dashboard get an HTTPS address, and both ask for the key before they show any data. Qdrant's usage reports to its makers are turned off. There is nothing to fill in before you choose Deploy.

## Why run Qdrant on Fly.io

- **Next to the app that searches.** Apps in the same Fly.io organization reach Qdrant over a private network, on REST and on the faster gRPC port, so searches don't cross the public internet.
- **Locked from the first second.** The API key exists before Qdrant starts, so there is never an open database waiting for you to secure it.
- **A fast local disk.** Qdrant doesn't work on network file shares. A Volume is a slice of an NVMe drive in the same server as your Machine.
- **Your embeddings stay yours.** They are made from your customers' text, and here they sit on a Volume that is encrypted at rest, in the region you choose.
- **Start small, then grow.** Begin with a small Machine, and give it more memory and disk when your collections need it.

## After you deploy

1. Save the API key that the deploy shows you.
2. Open the dashboard, paste the key, and run the built-in tutorial to make a first collection.
3. Point your Qdrant client, or a tool such as LangChain, LlamaIndex or n8n, at the app's address with the key.
4. Load your own embeddings and search them.

The deploy notes below cover the client settings, the private address, read-only keys, updates and backups.

## Questions

### Is Qdrant free?

Yes. Qdrant is open source under the Apache 2.0 license, with no limit on collections, vectors or searches when you run it yourself. You pay for the server, and for the embedding model if you use a paid one.

### How much does it cost to self-host Qdrant?

{cost} The software costs nothing, so the cost is one small Machine and a Volume, and it stays the same however many searches you run. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Qdrant?

Pinecone, if you want a hosted service. pgvector, if your data already lives in Postgres. Weaviate, Milvus and Chroma, if you want another open source vector database.

### Can I move from Pinecone to Qdrant?

Yes. Qdrant has a free migration tool that copies vectors and their metadata from Pinecone, and from others such as Chroma, Weaviate and Milvus. Then you change the client in your code, because the two APIs are different.

### Does Qdrant create embeddings?

Not on your own server. Your app gets them from a model, such as one from OpenAI or Cohere, or a free one that runs in your code, and sends them to Qdrant. Qdrant's FastEmbed library makes them in Python with no account.

### Does Qdrant work with LangChain and n8n?

Yes. LangChain, LlamaIndex and Haystack have Qdrant integrations, and n8n has a Qdrant node for its AI workflows. Each one asks for a URL and an API key, and this template gives you both.

### How much memory does Qdrant need?

It depends on how many vectors you keep and how long they are. A small server holds tens of thousands of typical text embeddings. For millions, give the Machine more memory, or turn on compression (quantization) and keep the full vectors on disk.

### Is my data safe in Qdrant?

Every request for data needs the API key, and traffic uses HTTPS. Collections are on an encrypted Volume that Fly.io snapshots each day, and Qdrant can make a snapshot of a collection for you to download and keep elsewhere.

## Deploy Qdrant on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the API key and the HTTPS address. A few minutes later you open the dashboard, paste the key and run your first search by meaning, on a database that belongs to you.

## Links

- [Qdrant website](https://qdrant.tech)
- [Qdrant docs](https://qdrant.tech/documentation/)
- [Qdrant source on GitHub](https://github.com/qdrant/qdrant)
- [Qdrant Cloud pricing](https://qdrant.tech/pricing/)
- [Move your vectors to Qdrant](https://github.com/qdrant/migration)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
