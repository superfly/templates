Type two words, make a typo in one of them, and still get the right result first. [OpenSearch®](https://opensearch.org) is the open source engine behind that kind of search box, and behind a lot of log screens too. It takes in documents, products or log lines, and answers questions about millions of them while you wait. It began as a fork of Elasticsearch, is free under the Apache 2.0 license, and belongs to a foundation instead of one company.

This template gives you an OpenSearch server and OpenSearch Dashboards, its web interface, on Fly.io. Dashboards gets a web address with HTTPS and a sign-in. The search API stays on your private network, where your apps can reach it and strangers can't.

## What you can do with OpenSearch

- **Add search to your product.** Rank results by relevance, forgive spelling mistakes, highlight the matching words and filter by price, brand or date.
- **Put all your logs in one place.** Send them from Fluent Bit, Vector or Logstash, then find the one request that failed at 3 a.m.
- **Search by meaning.** Store vectors from an AI model next to the text, and find the right help article even when it shares no word with the question.
- **Feed a chatbot with your own documents.** Use it as the search step of a RAG app, with keywords and vectors in one query.
- **Build live dashboards.** Draw charts, maps and tables from your data in the browser, and share them with your team.
- **Get told when something is wrong.** Set an alert on a query, such as too many errors in five minutes, and send it to Slack or email.

## OpenSearch compared with other tools

### OpenSearch vs Elasticsearch

They share their first ten years. OpenSearch started from Elasticsearch 7.10, and the basic requests still look the same. Since then each has gone its own way, so a client library for a new Elasticsearch version may refuse to talk to OpenSearch. OpenSearch is Apache 2.0 throughout, and user roles, alerts and single sign-on come free with it. Elasticsearch has a choice of licenses and keeps some features for paying customers, with a polished set of products around it. Pick Elasticsearch if a tool that you use asks for a new version of it, or if you want Elastic's support and products around it. Pick OpenSearch if you want every feature without a subscription.

### OpenSearch vs Algolia

Algolia is a hosted search service that is very quick to add to a website, and it charges by the number of searches and records. OpenSearch takes more work to tune, and then costs the same on a busy day as on a quiet one. Pick Algolia for a small catalog and no server. Pick OpenSearch when your search volume grows, or when you also want logs and dashboards.

### OpenSearch vs Meilisearch and Typesense

Both are small, fast engines made for the search box, and both are easier to learn. OpenSearch does more. It has a rich query language, charts, alerts, roles for each user and years of log tools that already speak to it. If you need only a search box, look at the small ones first.

### OpenSearch vs Postgres full-text search

Postgres can search text, and for a few thousand rows that is plenty. OpenSearch earns its place when you want good ranking, typo tolerance, facets and speed over millions of documents. Keep Postgres as the place where your data lives, and copy to OpenSearch what people search.

## Amazon OpenSearch Service or self-hosting

[Amazon OpenSearch Service](https://aws.amazon.com/opensearch-service/pricing/) runs OpenSearch for you. It can keep copies in several data centers, and AWS gives support. You pay for each server hour, the storage and, in the serverless version, the units of work. It fits large systems that already live in AWS.

Self-hosting gives you the same engine and the same Dashboards on a server with one steady price. You choose the version, and you do the updates. This template runs one server, which is a good fit for a product's search, a team's logs or a first project. For search that must go on when a server fails, a hosted cluster is the better choice.

## Hosting OpenSearch on Fly.io

The usual way to try OpenSearch comes with sample certificates and a list of ready-made users whose passwords are public. That is fine on a laptop and a bad idea on the internet. In this template there are only two accounts, one for you and one for Dashboards, and Fly.io makes a new password for each when you deploy.

OpenSearch and Dashboards run side by side on one VM, which Fly.io calls a Machine, from the official images. Your indexes are on a Volume, a disk of their own that grows as it fills. Memory limits are set so that a query that asks for too much gets an error, and the server carries on.

## Why run OpenSearch on Fly.io

- **The search API isn't on the internet.** Your apps in the same Fly.io organization reach it over an encrypted private network.
- **Dashboards from anywhere.** Your team signs in over HTTPS, with no VPN.
- **Close to your app.** Pick the same region as your backend, and the search request has a short way to go.
- **Your data is yours.** The Volume is encrypted, and Fly.io takes a snapshot of it every day.
- **Grow when you need to.** Give the Machine more memory or processors with one line in `fly.toml`.

## After you deploy

1. Save the password, and sign in to Dashboards as `admin`.
2. Choose Add sample data. In a minute you have web logs, flights or shop orders to search, with finished dashboards.
3. Open Dev Tools, and write your first search.
4. Connect your app with the private address.

The deploy notes below have examples for indexing, users for your apps, updates and backups.

## Questions

### Is OpenSearch free?

Yes. OpenSearch and Dashboards are open source under the Apache 2.0 license, also for commercial products. There is no paid edition with more features. OpenSearch is a registered trademark of LF Projects, LLC.

### How much does it cost to self-host OpenSearch?

{cost} The price covers the Machine and the Volume, and there is no charge for each search, document or user.

### Can I use OpenSearch in place of Elasticsearch?

Often. Apps made for Elasticsearch 7.10 or older usually work with small changes. For newer ones, use an OpenSearch client. There is one for Python, JavaScript, Java, Go, Ruby, PHP, .NET and Rust.

### Is OpenSearch a vector database?

It can be one. It stores vectors, finds the nearest ones, and can mix that with normal text search in one query. That is useful for RAG and for product recommendations.

### How much memory does OpenSearch need?

It likes memory. This template is a good size for a few million documents or a small team's logs. Add memory when searches get slow or start to fail.

### What are the alternatives to OpenSearch?

Elasticsearch, for Elastic's own products and support. Meilisearch or Typesense, for a search box and nothing else. Algolia, for hosted search with no server. For logs, Grafana Loki or OpenObserve. Fly.io has a template for OpenObserve too.

## Deploy OpenSearch on Fly.io

Choose Deploy, pick a region and a name, and wait a few minutes. Then save the password, add the sample data, and search for something.

## Links

- [OpenSearch website](https://opensearch.org)
- [OpenSearch source code](https://github.com/opensearch-project/OpenSearch)
- [Getting started](https://docs.opensearch.org/latest/getting-started/)
- [Client libraries](https://docs.opensearch.org/latest/clients/)
- [OpenSearch Dashboards guide](https://docs.opensearch.org/latest/dashboards/)
- [Vector search guide](https://docs.opensearch.org/latest/vector-search/)
