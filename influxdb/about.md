Anything that changes over time leaves a trail: the heat in a greenhouse, the load on a server, the price of a stock, the battery of a van. [InfluxDB®](https://www.influxdata.com) is an open source time-series database made to catch that trail as it arrives and answer questions about it in SQL. People pick it because it takes in readings from thousands of sources without a table design up front, throws old ones away on a schedule you set, and plugs straight into Telegraf™ and Grafana.

This template gives you InfluxDB 3 Core, the open source edition, on a server of your own on Fly.io. It starts on a private network with nothing open to the internet, and one command makes your admin token.

## What you can do with InfluxDB

- **Watch your servers.** Install Telegraf on each machine, and see processor, memory, disk and network use in one place.
- **Collect from sensors.** Send temperature, power, water or GPS readings over plain HTTP, from a Raspberry Pi, a factory line or a home full of gadgets.
- **Show what is happening now.** Feed live dashboards and status pages from a cache that keeps the latest value of each series ready.
- **Follow prices and trades.** Store every tick, and ask for averages by the minute or the hour.
- **Run Python inside the database.** Check readings as they arrive, send an alert, or reshape data on a timer, with no extra service to host.
- **Keep only what matters.** Give each database its own lifetime, and old readings leave by themselves.

## InfluxDB compared with other tools

### InfluxDB vs Prometheus

Prometheus goes out and collects numbers from your services on a timer, and it is the standard for Kubernetes and for alerting. InfluxDB waits for data to be sent to it, which suits devices behind a home router, scripts and events that happen at odd moments. It also stores text next to numbers, and you ask in SQL. Pick Prometheus to monitor a cluster of services. Pick InfluxDB for sensors, devices and anything that pushes its own readings.

### InfluxDB vs TimescaleDB

TimescaleDB is an extension for Postgres, so readings sit next to your customers and orders, with full joins and years of history. In return, you design tables and look after Postgres. InfluxDB creates a table the moment a new kind of reading arrives. Pick TimescaleDB if your app already lives in Postgres and needs long history. Pick InfluxDB when data comes from many devices and you care most about the last hours and days.

### InfluxDB vs ClickHouse

ClickHouse is an analytics database for very large reports over months or years of events. InfluxDB is easier to feed with small, constant writes, and has agents and client libraries made for metrics. Pick ClickHouse to analyze a long history. Pick InfluxDB to collect readings and watch them live.

## InfluxDB Cloud or self-hosting

InfluxData gives away InfluxDB 3 Core under the MIT and Apache 2.0 licenses, and sells hosted and Enterprise editions.

The hosted editions run the servers and updates for you, and the [pricing page](https://www.influxdata.com/influxdb-pricing/) explains what each one bills for. Enterprise adds fast queries over long history, copies on several servers, and tokens with limited rights. Core is one server, made for recent data, and InfluxData suggests it for edge, single-server and non-critical work. For a home, a workshop, a small fleet or a side project, that is often all you need, at one steady cost.

There is one trap in setting up Core by hand. Until the first admin token exists, whoever reaches the server first can claim it. This template keeps the server off the internet until you have that token.

## Hosting InfluxDB on Fly.io

This template runs the official InfluxDB image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the readings, the tokens and your Python plugins.

There are three ways in, and you choose which ones to use. Your apps on Fly.io use a private address that exists only inside your organization. Your computer uses an encrypted tunnel that one command opens. Devices out in the world use an HTTPS address, which you add when you are ready, with a certificate that Fly.io makes and renews.

InfluxDB keeps fresh readings in memory before it writes them to files, and on a small server that can starve your queries. Here it writes them out sooner, so a query that asks for too much gets an error and the readings keep coming in.

## Why run InfluxDB on Fly.io

- **Private from the first second.** Nothing on the internet can reach your database until you decide it should.
- **Close to your devices.** Choose a region near your sensors or your users, on any of several continents, and readings have a short way to travel.
- **One price for any number of readings.** You pay for the server, its disk and the data it sends out, and not for each write or each query.
- **Daily copies without a script.** Fly.io takes a snapshot of the Volume each day and keeps each one for 5 days, and the disk is encrypted at rest.
- **Your dashboards can live next door.** Deploy the Grafana template in the same organization, and it reads InfluxDB over the private network.
- **Room to grow.** Change the memory in one line of `fly.toml`, and make the Volume larger without moving anything.

## After you deploy

1. Run the command that the deploy shows you to create the admin token, and save the token. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Open the tunnel, and write your first reading with one `curl` command.
3. Point Telegraf, a script or an app at the database.
4. Connect Grafana, and build a chart.
5. If you have devices outside Fly.io, turn on HTTPS.

The deploy notes below have every command to copy, and cover HTTPS, tokens for each device, backups and updates.

## Questions

### Is InfluxDB free?

Yes. InfluxDB 3 Core is open source under the MIT and Apache 2.0 licenses, for business use too, with no limit on readings or databases. Enterprise and the hosted editions are paid. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host InfluxDB?

{cost} The database itself costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. A few sensors fit on a smaller Machine, and the deploy notes show the lines to change.

### How far back can InfluxDB 3 Core query?

Core keeps readings for as long as you like, but by default one query covers about three days. It is built for live dashboards and recent history. You can raise that limit in the settings, and longer queries then use more memory. If you often chart whole years, look at TimescaleDB, ClickHouse or InfluxDB Enterprise.

### Does InfluxDB work with Grafana?

Yes. Grafana has an InfluxDB data source built in. Give it the address, a database name and the token, choose SQL or InfluxQL, and start a chart.

### Can I use my InfluxDB 1 or 2 clients?

For writing, yes. InfluxDB 3 Core accepts the same line format on the same paths, so Telegraf and most client libraries need only a new address and token. Queries use SQL or InfluxQL. If your dashboards are written in Flux, stay on InfluxDB 2, which still supports it.

### Does InfluxDB have a web interface?

Core has no pages of its own. Most people use Grafana for charts and the `influxdb3` command for everything else. InfluxData also publishes InfluxDB 3 Explorer, a separate web app for queries and administration.

### Can an AI assistant query InfluxDB?

Yes. InfluxData publishes an MCP server that lets assistants such as Claude list your databases and write SQL for you. A Core token can change and delete data too, so give the assistant a token of its own that you can revoke.

### What are the alternatives to InfluxDB?

Prometheus or VictoriaMetrics, for monitoring services. TimescaleDB, for readings inside Postgres. ClickHouse, for analysis of a long history. QuestDB, for market data with SQL.

## Deploy InfluxDB on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts your database on its private network. Create the token, send the first reading, and watch the line start to move.

## Links

- [InfluxDB website](https://www.influxdata.com)
- [InfluxDB source on GitHub](https://github.com/influxdata/influxdb)
- [InfluxDB 3 Core docs](https://docs.influxdata.com/influxdb3/core/)
- [InfluxDB pricing](https://www.influxdata.com/influxdb-pricing/)
- [Telegraf docs](https://docs.influxdata.com/telegraf/v1/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)

InfluxDB® is a trademark registered by InfluxData, and Telegraf™ is a trademark owned by InfluxData, which is not affiliated with, and does not endorse, this template.
