Ask a normal database for "refund rules" and it looks for those two words. [Chroma](https://www.trychroma.com) finds the paragraph about getting your money back, even if it never says "refund". It is an open source vector database, the part of an AI app that remembers your documents and brings back the right ones. People pick it because a working search takes about ten lines of Python, and the same code runs in a notebook, on a laptop and against a server.

This template gives you that server on Fly.io, with its own disk and a private address. Your notebook's collections get a home that your whole app can use.

## What you can do with Chroma

- **Let a chatbot answer from your documents.** Store your help pages, contracts or notes, and hand the closest passages to the model with each question. This is retrieval-augmented generation, or RAG.
- **Give an agent a memory.** Save what it learned in one session, and look it up by meaning in the next.
- **Search by meaning.** Match "laptop won't turn on" with an article called "Power problems".
- **Recommend similar things.** Find products, tickets or songs that sit close to the one on the screen.
- **Mix meaning with exact rules.** Ask for the closest passages, but only from one customer, one language or one year, or only where the text contains a certain word.
- **Spot duplicates.** Catch the same question asked in different words before anyone answers it twice.

## Chroma compared with other tools

### Chroma vs pgvector

pgvector adds vector search to Postgres, so embeddings sit next to your users and orders, in the same queries and the same backups. Chroma is a separate server with less to design: no tables, no index settings, and it can make the embeddings for you in the client. Pick pgvector if your app already runs on Postgres and you want one database. Pick Chroma to get a search working today, or to keep AI data away from your main database.

### Chroma vs Qdrant

Qdrant is also an open source vector database, with API keys, ways to shrink vectors in memory, and clusters of several servers. Chroma has a smaller set of ideas to learn and a gentler start for Python and TypeScript. Pick Qdrant for a very large collection or a service that must be open to the internet. Pick Chroma for a prototype, an internal tool or a product whose search lives behind your own app.

### Chroma vs Pinecone

Pinecone is a hosted service: no server to look after, and a bill that follows how much you store and search. Chroma is open source, runs where you put it, and costs the same however many questions you ask. Pick Pinecone if you never want to think about a server. Pick Chroma to keep the data in your own account.

## Chroma Cloud or self-hosting

Chroma's company is joining Replit, and its hosted service, Chroma Cloud, is shutting down. The [published timeline](https://www.trychroma.com/cloud-wind-down) set December 22, 2026 as the last day to read data from it.

The open source database goes on under the Apache 2.0 license, and Chroma says that Replit will keep contributing to it. That makes a server of your own the way to run Chroma now. Code written for the open source client needs only a new address. A few features belonged to the hosted service, such as copying a collection in one step and the newer hybrid search call, and the server you run doesn't have them.

## Hosting Chroma on Fly.io

This template runs the official Chroma image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your documents and indexes.

Chroma has no login of its own any more. On a server with a public address, anyone who finds it can read and delete your data. So this template gives it no public address at all. Your apps on Fly.io connect over a private network that exists only inside your organization, and your computer connects through an encrypted tunnel that one command opens.

It also comes with enough memory to be useful. Chroma keeps its whole index in memory, which is what makes its answers fast, and its own guide advises against very small servers.

## Why run Chroma on Fly.io

- **Private without extra work.** No firewall rules, no proxy with a password in front, and no open port to forget about.
- **Next to your app.** Run your API or agent in the same organization and region, and each search has a short way to go.
- **Search as often as you like.** You pay for the server, its disk and the data it sends out, and not for each question or each stored vector.
- **Daily copies without a script.** Fly.io takes a snapshot of the Volume each day and keeps each one for 5 days, and the disk is encrypted at rest.
- **Grow when the collection grows.** Change the memory in one line of `fly.toml`. Rent a much faster Machine for a big import, then go back to the small one.
- **Good neighbors.** n8n, Open WebUI and AnythingLLM can all use a Chroma server, and each has a Fly.io template that you can deploy beside it.

## After you deploy

1. Open the tunnel with the command that the deploy shows you.
2. Install the Python client, and paste the ten lines from the deploy notes.
3. Ask a question in your own words, and see which notes come back.
4. Give your app on Fly.io the private address, and import your documents.

The deploy notes below have every command to copy, and cover TypeScript, LangChain, backups and updates.

## Questions

### Is Chroma free?

Yes. Chroma is open source under the Apache 2.0 license, for business use too, with no limit on collections or searches. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Chroma?

{cost} The database itself costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. If you use a paid service such as OpenAI to make embeddings, that is a separate bill.

### Do I need an OpenAI key?

No. The Python client can make embeddings with a small free model that runs on your own computer or inside your app. For better results in many languages, use a model from OpenAI, Cohere, Hugging Face or another service that Chroma supports.

### Is a self-hosted Chroma secure?

Treat it like a database without a password. Current versions have no login, so the network has to be the lock, and here that lock is on from the start. Let only apps that you trust connect to it, and put your own app, with its own login, between Chroma and your users.

### How much memory does Chroma need?

It depends on how many documents you store and how long each embedding is, because the index must fit in memory. This template has room for a large help center or document library. For more, raise the memory in one line.

### Does Chroma work with LangChain and LlamaIndex?

Yes. Both have a Chroma integration that takes a client, so you create the client with the server's address and pass it in. The rest of your chain stays the same.

### Can an AI assistant use my Chroma database?

Yes. Chroma publishes an MCP server that connects assistants such as Claude to a self-hosted Chroma. It can change and delete collections too, so give it a server whose data you have backed up.

### What are the alternatives to Chroma?

pgvector, for vectors inside Postgres. Qdrant, Weaviate and Milvus, for larger open source setups. Pinecone, for a hosted service. LanceDB, for a database that lives inside your app as files.

## Deploy Chroma on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts your vector database on its private network. Open the tunnel, add a few notes, and ask your first question.

## Links

- [Chroma website](https://www.trychroma.com)
- [Chroma source on GitHub](https://github.com/chroma-core/chroma)
- [Chroma docs](https://docs.trychroma.com)
- [Embedding models that Chroma supports](https://docs.trychroma.com/docs/embeddings/embedding-functions)
- [Chroma MCP server](https://github.com/chroma-core/chroma-mcp)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
