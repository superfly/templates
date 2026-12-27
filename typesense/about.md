Give your site instant search without paying for every keystroke. [Typesense](https://typesense.org) is an open source search engine that you host yourself, and a popular alternative to Algolia. You send it your products, articles or docs as JSON, and it returns the best matches in milliseconds, with filters, sorting and typo correction already on. Teams pick it because the cost stays the same however much people search, and because a good first version takes an afternoon.

This template runs Typesense on Fly.io with a disk for your data, an HTTPS address and an admin key made for you, ready for your first records a few minutes after you choose Deploy.

## What you can do with Typesense

- **Turn a misspelled search into a sale.** "addidas sneekers" still brings up the right shoes, with filters for size, brand and price beside them.
- **Make your docs searchable.** Point Typesense's version of the DocSearch scraper at a documentation site and add the search box to every page.
- **Show results as people type.** Each keystroke gets an answer, so a visitor often sees the right article after a few letters.
- **Search by meaning too.** Typesense can turn your text into embeddings with a built-in model or one from OpenAI, so "warm jacket" finds a parka.
- **Put the right result first.** Pin a product for a campaign, add synonyms such as "sofa" and "couch", and rank by sales or by date.
- **Keep each customer's data apart.** A scoped key lets one customer search only their own records, from one shared collection.

## Typesense compared with other tools

The usual choice is between a hosted service, a big search platform, and another small open source engine.

### Typesense vs Algolia

Algolia is a hosted service with a polished dashboard, analytics, A/B tests and merchandising tools for people who don't write code. Its plans count search requests and records, so the bill grows with your traffic and your catalog. Typesense gives you the same kind of instant, typo-tolerant search on a server you pay for by size, and it can sort one collection in many ways without keeping a copy for each. Pick Algolia if a marketing team will run search from a dashboard. Pick Typesense if developers run it and you want a bill that stays flat when traffic jumps.

### Typesense vs Elasticsearch

Elasticsearch does far more: logs, analytics, security data and search over billions of documents. It also asks for more memory, more settings and someone who knows it well. Typesense does one job, search inside a site or an app, with good results before you tune anything. Pick Elasticsearch for logs or very large data. Pick Typesense when you need a search box and not a platform.

### Typesense vs Meilisearch

These two are the closest match: both are open source, quick to set up and forgiving of typos. Meilisearch reads its index from disk, so it can hold more data than fits in memory, and it comes with a small web page to try searches. Typesense keeps the whole index in memory for steady speed, joins collections, and includes clustering in the free version. Pick Meilisearch for a large index on a small server. Pick Typesense for steady speed, or if you may want several servers later. Fly.io has a template for each.

## Typesense Cloud or self-hosting

The makers of Typesense sell Typesense Cloud: a cluster of your own that they run, with backups and upgrades from a dashboard, billed by the hour for its size and not by the search. See the [Typesense Cloud pricing page](https://cloud.typesense.org/pricing).

Self-hosting runs the same open source server with the same API, so moving between the two later means copying your data and changing an address. You choose the server and keep the records on your own disk. What you take on is a server, HTTPS, a strong admin key and a disk that survives restarts. This template sets up all four.

## Hosting Typesense on Fly.io

This template runs Typesense's official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your collections. The launch makes the admin key and keeps it as a Fly.io secret. The API gets an HTTPS address, and it accepts searches straight from a visitor's browser, so a web page needs no server code in between. You choose a name and a region, and there is nothing else to fill in.

## Why run Typesense on Fly.io

- **Close to the people who search.** Instant search sends a request for every letter. Run it in the region nearest your visitors, and each answer has a short way to travel.
- **Always awake.** Typesense keeps its index in memory. The Machine stays on, so the first search of the morning is as quick as the rest.
- **Private for your backend.** Your other Fly.io apps can send new records over the organization's private network, away from the public internet.
- **Your catalog and customer records stay with you.** They sit on a Volume that is encrypted at rest, and the admin key is encrypted in a vault.
- **A busy sale day costs the same as a quiet one.** The price follows the size of the Machine, however many people search.

## After you deploy

1. Save the admin key that the deploy shows you.
2. Create a collection and send your first records with one of the official clients, or with `curl`.
3. Make a search-only key, which is safe to use in a web page.
4. Add a search box. Typesense works with InstantSearch, the open source interface library that Algolia made, through an adapter.

The deploy notes below have a first search to copy and paste, the search-only key, updates and backups.

## Questions

### Is Typesense free?

Yes. The server is open source under the GPL-3.0 license, with every feature included and no limit on records or searches. The client libraries you add to your own code use the Apache 2.0 license. Fly.io bills you for the server.

### How much does it cost to self-host Typesense?

{cost} The software costs nothing, so the cost is one small Machine and a Volume, however many searches your visitors run. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Typesense?

Algolia, if you want a hosted service with tools for marketers. Meilisearch, for a similar open source engine that reads its index from disk. Elasticsearch or OpenSearch, for logs and very large data.

### Can I move from Algolia to Typesense?

Yes. Export your records as JSON, create a collection and import them. If your site uses InstantSearch, you can keep most of that interface and switch the engine behind it with Typesense's adapter.

### How much memory does Typesense need?

Plan for two to three times the size of the text you search on, says Typesense's guide. Fields you only show, such as image links, stay on disk. A catalog of tens of thousands of products fits on a small server.

### Does Typesense have a dashboard?

The server has an API and no web page of its own. Typesense Cloud has a dashboard, and the community makes free ones that connect to any server with your address and key.

### Is it safe to call Typesense from a web page?

Yes, with a search-only key. It can search the collections you name and change nothing. Keep the admin key on your server, because it can delete everything.

### Does Typesense support semantic and vector search?

Yes. It stores embeddings you make yourself, or makes them for you from your text, and it can mix meaning with exact words in one search. Built-in embedding models need more memory than plain search, so give the Machine more before you turn one on.

## Deploy Typesense on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the admin key and the HTTPS address. A few minutes later you send your first records and watch a misspelled search find the right one.

## Links

- [Typesense website](https://typesense.org)
- [Typesense docs](https://typesense.org/docs/)
- [Typesense source on GitHub](https://github.com/typesense/typesense)
- [Typesense Cloud pricing](https://cloud.typesense.org/pricing)
- [InstantSearch adapter](https://github.com/typesense/typesense-instantsearch-adapter)
- [Fly.io regions](https://docs.fly.io/reference/regions)
