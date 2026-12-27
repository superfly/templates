Some questions are about the links, not the rows: who knows whom, which part breaks which product, how this account reaches that one in four hops. [Neo4j®](https://neo4j.com) is a graph database that stores those links as data, so you can follow them in one short query. It is also a popular memory for AI, because a graph of facts gives a language model something to look up and cite. People pick it because Cypher®, its query language, looks like a drawing of the question, and because it has drivers, courses and answers for almost any stack.

This template gives you a private Neo4j server on Fly.io with a strong password, the APOC library and Neo4j Browser already in place, ready for your first nodes a few minutes after you choose Deploy.

## What you can do with Neo4j

- **Ground an AI assistant in facts.** Build a knowledge graph from your documents, search it by meaning and by link, and let the model answer from what it finds. This is GraphRAG, and Neo4j publishes a Python library for it.
- **Recommend the next thing.** Find what people with the same taste bought, watched or read, and explain why you suggest it.
- **Catch fraud rings.** Ten accounts that share two phones and one address look normal one at a time. In a graph they are a cluster.
- **Trace what depends on what.** Map services, servers, suppliers or parts, then ask what stops working when one of them fails.
- **Untangle who can open what.** Follow people, groups and folders to every file that one account can reach.
- **Give an agent a memory.** Store the people, projects and decisions an agent meets, and how they connect, so it can pick up the thread next week.

## Neo4j compared with other tools

### Neo4j vs PostgreSQL

Postgres holds links too, in join tables, and two or three joins are no trouble. The query gets long, and often slow, when you don't know how many steps you need: friends of friends of friends, or any path from A to B. In Cypher that is one line. Pick Postgres for your app's orders, users and settings. Pick Neo4j when the connections are the question, and copy into it only the data that they need.

### Neo4j vs a vector database

A vector database finds passages that sound like the question. It can't tell you that the person in one passage runs the company in another. Neo4j has vector search as well, so one query can find the closest passages and then follow their links to people, dates and sources. Pick a plain vector database for simple search by meaning over a large pile of text. Pick Neo4j when answers must join facts from several documents.

### Neo4j vs Memgraph

Memgraph also speaks Cypher and talks to the same drivers. It keeps the graph in memory, which suits live streams of changes, and it needs enough memory for all of it. Neo4j keeps the graph on disk and the busy part in memory, and has more tutorials, tools and people who know it. Pick Memgraph for a graph that changes every second and must answer at once. Pick Neo4j for almost everything else, and above all if this is your first graph.

### Neo4j vs Amazon Neptune

Neptune is Amazon's managed graph service. It comes with replicas and backups, and with the rest of AWS: networks, roles and a bill with several lines. You also can't run it on your laptop. Neo4j runs the same way on your computer and on your server. Pick Neptune if your whole system lives in AWS. Pick Neo4j if you want one server that you can start, copy and understand in an afternoon.

## Neo4j AuraDB or self-hosting

Neo4j's makers sell AuraDB, a hosted version, and an Enterprise Edition, and give away the Community Edition that this template runs.

AuraDB takes care of updates and backups, and its larger plans keep running when a server fails. It has a free tier with a cap on nodes and relationships, and paid plans billed by memory and time, listed on the [pricing page](https://neo4j.com/pricing/). Self-hosted Community Edition has no cap on the size of the graph and one steady cost. It leaves out clusters, roles for users and backup tools for a running server, so you look after your own copies.

Self-hosting Neo4j is mostly fiddly at the door: the Browser needs a secure address and a second secure port before it signs in. This template sets up both.

## Hosting Neo4j on Fly.io

This template runs the official Neo4j image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the graph. The launch makes the password and keeps it as a Fly.io secret. Neo4j refuses every query without it.

Neo4j Browser opens on the app's HTTPS address, and Fly.io adds the encryption for both the page and the database connection. Your apps on Fly.io use a private address instead, and you can open an encrypted tunnel from your computer.

The memory settings follow Neo4j's own advice for a server of this size. A query that grows too large gets an error, and the database carries on.

## Why run Neo4j on Fly.io

- **Close to the app that asks.** A graph feature often runs several small queries for one page. Put Neo4j and your app in the same region, on the same private network, and each one has a short trip.
- **Your map of people stays yours.** A graph can show who knows whom and who can open what. The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **Off the internet when you want.** Remove two sections from `fly.toml`, and only your own apps and your own tunnel can reach the database.
- **Room for a bigger graph.** Give the Machine more memory and the Volume more space with a line each, and the data stays where it is.
- **Next to your AI tools.** Fly.io has templates for n8n, Open WebUI and Langflow, so an assistant and its knowledge graph can share one private network.

## After you deploy

1. Save the password that the deploy shows you.
2. Open Neo4j Browser from the second step and sign in as `neo4j`.
3. Create a few nodes and a link, and see them drawn.
4. Make a second user for your app, and give the app the private address.

The deploy notes below have the statements to copy, and cover drivers, backups, updates and Graph Data Science.

## Questions

### Is Neo4j free?

The Community Edition is free and open source under the GPL v3 license, and you can use it at work. The Enterprise Edition and most AuraDB plans are paid. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Neo4j?

{cost} The database costs nothing. Fly.io bills one Machine and a Volume. If you use Neo4j with a language model, the model's provider bills that part.

### Can I use Neo4j for GraphRAG?

Yes. Neo4j has vector and full-text indexes, and its GraphRAG library for Python can pull people, places and facts out of your documents and answer questions from them. LangChain and LlamaIndex can use Neo4j too.

### Does this template include APOC?

Yes, APOC Core. It adds hundreds of procedures for loading, changing and exporting data. Graph Data Science, with algorithms such as PageRank and community detection, is one setting away.

### How much memory does Neo4j need?

Neo4j is quickest when the busy part of the graph fits in memory. The Machine in this template suits learning, a prototype or a small product. For a graph with many millions of links, raise the memory and the settings that go with it.

### Which languages can connect to Neo4j?

Neo4j has official drivers for Python, JavaScript, Java, Go and .NET, and the community keeps ones for PHP, Ruby, Rust and more. There is also an HTTP API.

### Can Claude or another AI assistant query Neo4j?

Yes. Neo4j publishes an official MCP server that lets an assistant read the graph's structure and run Cypher. Turn on its read-only mode if the assistant should never change your data.

### What are the alternatives to Neo4j?

Memgraph, for a graph in memory with the same query language. Amazon Neptune, for a managed service in AWS. Postgres, if your questions need only a join or two. For search by meaning alone, a vector database is simpler.

## Deploy Neo4j on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and both secure ports. A few minutes later you connect your first two nodes in Neo4j Browser.

## Links

- [Neo4j website](https://neo4j.com)
- [Neo4j source on GitHub](https://github.com/neo4j/neo4j)
- [Neo4j docs](https://neo4j.com/docs/)
- [Neo4j AuraDB pricing](https://neo4j.com/pricing/)
- [Neo4j GraphRAG for Python](https://neo4j.com/docs/neo4j-graphrag-python/current/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)

Neo4j is a trademark or registered trademark of Neo4j, Inc. or its subsidiaries in the United States and/or other countries.
