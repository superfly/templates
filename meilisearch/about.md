Give your site a search box that finds the right thing while people are still typing, even when they can't spell it. [Meilisearch](https://www.meilisearch.com) is an open source search engine that you host yourself, and a popular self-hosted alternative to Algolia. Send it your products, articles or users as JSON, and it answers with ranked results, typo tolerance, filters and highlighting, with almost nothing to tune first. People pick it because the results are good on the first day, and because no bill counts their searches or records.

This template runs Meilisearch on Fly.io with a disk for its index, an HTTPS address and a generated master key, ready for your first documents a few minutes after you choose Deploy.

## What you can do with Meilisearch

- **Sell what people meant to type.** A shopper who enters "wirless hedphones" still gets headphones, then narrows them by brand, price and rating.
- **Make your docs answer questions.** Index your help pages and show the matching section as the reader types, in place of a list of ten links.
- **Search inside your app.** Let customers find an order, a contact or a message in one box, with tokens that limit each customer to their own records.
- **Find by meaning, not only by words.** Connect an embedding model from OpenAI, Hugging Face or another provider, and "something warm for hiking" finds the fleece jacket.
- **Show what is nearby.** Store a location with each shop or listing, then filter and sort by distance.
- **Ground an AI agent in your content.** Give it Meilisearch as a tool, and it looks up your current prices or policies before it answers.

## Meilisearch compared with other tools

### Meilisearch vs Algolia

Algolia is a hosted search service with a long record in online stores, and tools for merchandisers, A/B tests and personalization. It is closed source, runs only in Algolia's cloud, and charges by search requests and records. Meilisearch also answers on each keystroke and forgives typos, on a server of your own with no charge per search. It even works with Algolia's open source InstantSearch widgets through an adapter. Pick Algolia if a merchandising team needs its tools and you want nothing to run. Pick Meilisearch if you want fast search without a bill that follows your traffic.

### Meilisearch vs Elasticsearch

Elasticsearch searches almost anything at very large scale: logs, metrics, security events and documents, spread over many servers. That reach takes memory, configuration and someone who knows it. Meilisearch does one job, the search box that people use, and works well with its defaults. Pick Elasticsearch for log analysis or billions of records. Pick Meilisearch for the search in your site or app.

### Meilisearch vs Typesense

Typesense is the closest relative: open source, quick, typo-tolerant and simple to run. It keeps its index in memory, and its free version can run as a cluster that survives the loss of a server. Meilisearch keeps its index on disk and reads it through memory, so an index can be larger than the server's memory. Pick Typesense if you need a self-hosted cluster. Pick Meilisearch if one small server and a short setup suit you better. Fly.io has a template for each.

## Meilisearch Cloud or self-hosting

The makers sell Meilisearch Cloud and give away the engine.

Meilisearch Cloud runs the servers, the updates and the backups for you, and adds a dashboard with search analytics. Its plans have a fixed monthly price by size, listed on the [pricing page](https://www.meilisearch.com/pricing). Self-hosting gives you the Community Edition, free under the MIT license, with full-text search, filters, geosearch and AI-powered search included and no usage limits. What it leaves out is the Cloud's analytics and sharding, which spreads one index over several servers.

Running it yourself usually means a server, a disk, HTTPS and a key to protect. This template sets up all four.

## Hosting Meilisearch on Fly.io

This template runs Meilisearch from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the index. It starts in production mode, so every request needs a key, and the launch generates the master key and keeps it as a Fly.io secret. From that key Meilisearch makes a search key that is safe in a web page and an admin key for your server. The app gets an HTTPS address, so a browser can search it directly. There is nothing else to configure.

## Why run Meilisearch on Fly.io

- **Next to the app that uses it.** Apps in one Fly.io organization share a private network, so your backend can send documents and searches to Meilisearch without crossing the public internet.
- **Near the people who search.** Results have to arrive between two keystrokes. Run Meilisearch in the region closest to your visitors, and each answer has a shorter way to go.
- **Always ready.** The Machine stays on, so the first search in the morning is as quick as the hundredth.
- **Your index is protected.** The Volume is encrypted at rest, and Fly.io keeps the master key encrypted in a vault, apart from your code.
- **No bill for each search.** You pay for the server, its disk and the data it sends out, however many searches people run. When your catalog grows, give the Machine more memory with one line in `fly.toml`.

## After you deploy

1. Save the master key from the deploy's first step.
2. Use it once to get the search key and the admin key.
3. Send your documents from your server, with an official client for JavaScript, Python, PHP, Ruby, Go and other languages, or with plain HTTP.
4. Put the search key in your page and connect a search box.

The deploy notes below have commands to copy for each step, and cover updates, backups and larger indexes.

## Questions

### Is Meilisearch free?

Yes. The Community Edition is open source under the MIT license, for commercial use too, with no limit on searches or documents. Meilisearch Cloud and the Enterprise Edition are paid. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Meilisearch?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. If you turn on AI-powered search, the model provider bills its own usage. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Is Meilisearch a good alternative to Algolia?

For most sites and apps, yes. You get search as you type, typo tolerance, filters, synonyms and ranking rules, on your own server. Algolia is the better pick if you need its merchandising tools or a service with nothing to run.

### Can I move from Algolia to Meilisearch?

Yes. Export your records from Algolia as JSON, send them to Meilisearch, and set your searchable and filterable fields. If your site uses InstantSearch widgets, you can keep them and change the client behind them. Meilisearch's docs have a migration guide.

### How much memory does Meilisearch need?

Searching takes little, and adding documents takes the most. The Machine in this template suits a small or medium catalog. For hundreds of thousands of documents, raise the memory first and send them in batches.

### Does it work with Laravel, Rails or WordPress?

Laravel Scout supports Meilisearch directly, and there are official packages for Rails and Symfony. Any other framework can use one of the client libraries or call the HTTP API.

### Is it safe to use Meilisearch from the browser?

Yes, with the search key. That key can search and nothing else, so it can't change or delete a document. Keep the master key and the admin key on your server. To limit each customer to their own records, create tenant tokens.

### What are the alternatives to Meilisearch?

Algolia, if you want a hosted service. Typesense, for a self-hosted engine that keeps its index in memory and can run as a cluster. Elasticsearch or OpenSearch, for logs and very large data.

## Deploy Meilisearch on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the key and the HTTPS address. A few minutes later you save the key, send your first documents and search them, typos and all.

## Links

- [Meilisearch website](https://www.meilisearch.com)
- [Meilisearch source on GitHub](https://github.com/meilisearch/meilisearch)
- [Meilisearch docs](https://www.meilisearch.com/docs)
- [Meilisearch Cloud pricing](https://www.meilisearch.com/pricing)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
