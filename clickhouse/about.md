Ask a question of millions of rows and read the answer before you lose your train of thought. [ClickHouse®](https://clickhouse.com) is an open source analytics database that you query with SQL, made for the data that piles up fastest: page views, events, logs, metrics and sales. People pick it because a report that takes minutes in an app's main database can come back in a second here, and because it squeezes data into little disk space. Run your own, and nobody charges you for each query or each row.

This template gives you a ClickHouse server on Fly.io with a database, a user and a strong password already made, and a page in the browser where you can run your first query a few minutes after you choose Deploy.

## What you can do with ClickHouse

- **Put live numbers in your product.** Show customers their own usage, traffic or sales, counted from the raw events each time they open the page.
- **Build your own product analytics.** Store every click and sign-up, then ask for funnels, retention and top pages in plain SQL.
- **Keep logs you can search.** Send logs and traces to one table, find the errors of last Tuesday, and let old rows delete themselves after the number of days you choose.
- **Take the load off Postgres.** Copy the big tables over with one query, and run the heavy reports where they don't slow down your app.
- **Watch prices, sensors and servers.** Write a reading every second, and chart a year of them by the hour.
- **Open a pile of files.** Load CSV, JSON and Parquet files, or read them where they are, and join them with your tables.

## ClickHouse compared with other tools

### ClickHouse vs PostgreSQL

Postgres stores each row together, which is right for an app that reads and changes one order or one user at a time. ClickHouse stores each column together, so a sum over a hundred million rows reads only the columns it needs. The price is that ClickHouse has no full transactions and is slow at fetching or changing single rows all day. Pick Postgres for your app's own data. Pick ClickHouse for events and reports, and keep Postgres beside it, as many teams do.

### ClickHouse vs BigQuery

BigQuery is Google's hosted data warehouse. There is no server to run, it reaches enormous sizes, and by default it charges for the data that each query scans. That suits a few large reports a day. It suits a dashboard that refreshes all day much less. ClickHouse on your own server costs the same whether you run ten queries or ten thousand. Pick BigQuery if your data already lives in Google Cloud and queries are rare. Pick ClickHouse for dashboards and features that people use all day.

### ClickHouse vs DuckDB

DuckDB is also free, quick and good at analytics, and by default it runs inside your own program, like SQLite. It is a lovely tool for one person with a notebook and a folder of files. ClickHouse is a server, so many apps and people can write to it and query it together, with their own users and rights. Pick DuckDB for analysis on your laptop. Pick ClickHouse when the data keeps arriving and more than one program needs it.

### ClickHouse vs Elasticsearch

Elasticsearch began as a search engine and is still the stronger one for ranked full-text search. For logs, ClickHouse compresses the lines well, and you ask your questions in SQL. Pick Elasticsearch if people type words into a search box and expect the best match first. Pick ClickHouse if they filter, count and group.

## ClickHouse Cloud or self-hosting

The makers sell ClickHouse Cloud and give away the database under the Apache 2.0 license.

ClickHouse Cloud runs the servers, the backups and the updates for you, adds copies that keep working when a server fails, and pauses when idle. You pay for the compute and storage you use, as the [pricing page](https://clickhouse.com/pricing) explains. Self-hosting gives you the same SQL on a server with one steady cost, and the updates and backups are yours to do.

Setting up a server yourself normally means tuning ClickHouse down from the large machines it expects, closing its open ports and arranging HTTPS. This template does all three.

## Hosting ClickHouse on Fly.io

This template runs the official ClickHouse image, on a long-term support release, on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the tables. The launch makes a password for your user and keeps it as a Fly.io secret. ClickHouse refuses every query without it.

There are two ways in. Your browser and any tool that speaks HTTPS use the app's web address. Your apps on Fly.io, and the ClickHouse client on your computer through an encrypted tunnel, use the faster native port, which is not on the internet at all.

ClickHouse's defaults assume a big server. Here they are set for a small one, so a query that asks for too much memory gets an error and the database keeps running.

## Why run ClickHouse on Fly.io

- **Events stay off the internet.** Apps in one Fly.io organization share a private network, so your backend can write every event to ClickHouse without a public port.
- **No meter on your curiosity.** You pay for the server, its disk and the data it sends out. A bad query costs you a few seconds, not a surprise on the bill.
- **Your customers' activity is protected.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **It grows with one line.** When reports slow down, give the Machine more memory and processors in `fly.toml`, and make the Volume larger without moving the data.
- **Dashboards next door.** Fly.io has templates for Metabase and Grafana, so your charts can sit on the same private network as the data.

## After you deploy

1. Save the password that the deploy shows you.
2. Open the query page, enter the user `app` and the password, and run `SELECT 1`.
3. Create a table and load some data, from a file or from your app.
4. Give your app on Fly.io the private address, the database `app` and its password.

The deploy notes below have a first table to copy, and cover extra users, backups, updates and larger servers.

## Questions

### Is ClickHouse free?

Yes. ClickHouse is open source under the Apache 2.0 license, for commercial use too, with no limit on rows or queries. ClickHouse Cloud is the paid, hosted version. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host ClickHouse?

{cost} The database itself costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. ClickHouse compresses well, so the disk usually fills more slowly than you expect.

### How much memory does ClickHouse need?

It depends on your queries more than on the number of rows. The Machine in this template suits a side project, an internal dashboard or the first version of a product. ClickHouse's own guide recommends much more for a busy production server, so raise the memory when queries start to fail with a memory error.

### Can ClickHouse replace Postgres or MySQL?

Not as your app's main database. It has no full transactions, and it is built to add rows in batches and read many at once. Keep orders and users in Postgres or MySQL, and send events and history to ClickHouse.

### Does ClickHouse work with Grafana and Metabase?

Yes. Metabase includes a ClickHouse driver, and Grafana has an official ClickHouse plugin. Give either one the address, the user and the password. For a dashboard tool, make a second user who can only read.

### Can I update or delete rows?

Yes, in batches. You can delete one customer's rows to answer a privacy request, or have a table drop rows after a set number of days. If your app changes single rows many times a second, use Postgres for them.

### Can an AI assistant query ClickHouse?

Yes. ClickHouse publishes an open source MCP server that lets assistants such as Claude list your tables and run queries. Give it a user who can only read.

### What are the alternatives to ClickHouse?

DuckDB, for analysis on one computer. BigQuery or Snowflake, for a hosted warehouse with nothing to run. Elasticsearch, for full-text search. For logs, metrics and traces with a finished interface, look at OpenObserve, which also has a Fly.io template.

## Deploy ClickHouse on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. A few minutes later you open the query page, load your first million rows, and ask them something.

## Links

- [ClickHouse website](https://clickhouse.com)
- [ClickHouse source on GitHub](https://github.com/ClickHouse/ClickHouse)
- [ClickHouse docs](https://clickhouse.com/docs)
- [ClickHouse Cloud pricing](https://clickhouse.com/pricing)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)

ClickHouse is a registered trademark of ClickHouse, Inc. <https://clickhouse.com>
