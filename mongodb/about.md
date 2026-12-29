Give your app a document database without renting a cluster or opening a port to the internet. [MongoDB](https://www.mongodb.com) stores data as JSON-style documents, so an order, its items and its shipping address live together in one record, and you can add a field without a migration. People pick it for Node.js and Python apps, for products whose data keeps changing shape, and because the software they want to run asks for it by name. Self-hosted MongoDB is an alternative to MongoDB Atlas when you want the whole server to yourself, with a root user and no charge per read or write.

This template runs MongoDB on Fly.io with a user and strong passwords already made, ready for your app to connect a few minutes after you choose Deploy.

## What you can do with MongoDB

- **Add a feature without a migration.** Put a gift note on new orders today. The old orders stay as they are, and your code reads both.
- **Use the language you already write.** MongoDB makes drivers for Node.js, Python, Go, Java, PHP, Ruby, Rust and C#, and Mongoose takes the same connection string.
- **Keep a record of what your agents do.** Save each run with its prompts, tool calls and results as one document, whatever shape they come in, then search for the runs that failed.
- **Take in data that never matches.** Webhooks, sensors and scraped pages rarely agree on their fields. Store each payload as it arrived, and build the report later with an aggregation query.
- **Follow the tutorial to the end.** MERN projects, NodeBB forums and many starter kits begin with a MongoDB connection string.
- **Host several small apps on one server.** Give each app its own database and its own user, and pay once.

## MongoDB compared with other tools

If you are starting fresh, look at these three as well.

### MongoDB vs PostgreSQL

Postgres keeps data in tables, with rules that stop a bad row from getting in. Its JSONB columns also store and index JSON, which is enough for many apps that need a few flexible fields. MongoDB makes the document the whole model, with nested lists, queries on any field inside them and pipelines that reshape the results. Fly.io runs Postgres for you as [Managed Postgres](https://docs.fly.io/postgres), with backups and automatic failover. Pick Postgres if your records refer to each other a lot, or to have the database looked after. Pick MongoDB if your app is written for it, or if your data really is a pile of documents.

### MongoDB vs DynamoDB

Amazon DynamoDB is a hosted key-value and document database on AWS, with no server to run and room for very heavy traffic. In return, you design its keys around the questions you plan to ask, and a new kind of question often needs a new index. MongoDB lets you query any field today and add the index when it gets slow. It also runs on your laptop or on any host. Pick DynamoDB if everything you have is on AWS and your traffic comes in huge waves. Pick MongoDB if you are still learning what to ask of your data.

### MongoDB vs FerretDB

[FerretDB](https://github.com/FerretDB/FerretDB) is an open source stand-in that accepts MongoDB's drivers and tools and keeps the data in PostgreSQL. It covers much of what MongoDB does but not everything, so test your app on it first. Pick FerretDB if your company only allows open source licenses. Pick MongoDB if you want the database your app was built and tested on.

## MongoDB Atlas or self-hosting

Atlas is MongoDB's own hosted service, and it has a free cluster to learn on. It keeps your data on three servers, so another one takes over when one fails, and its paid clusters can handle backups and scaling for you. Pick Atlas if an hour offline would cost you customers, if your app needs transactions across documents, or if nobody on the team wants to look after a database. MongoDB's [pricing page](https://www.mongodb.com/pricing) has the plans.

Self-hosting gives you the root user, a private network next to your apps and a cost that follows the size of the server. It suits side projects, internal tools, staging copies and new products. Usually it also means installing MongoDB, turning on passwords and closing its port to the world. This template does that work for you.

## Hosting MongoDB on Fly.io

This template runs the Docker official MongoDB image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the databases. The launch makes two strong passwords, one for your app and one for root, and keeps them as Fly.io secrets. On its first start, MongoDB makes a user for your app that can read and write one database and nothing else.

There is no public address. Your apps on Fly.io use a private one, and you open an encrypted tunnel from your own computer when you want to look inside.

## Why run MongoDB on Fly.io

- **Bots can't find it.** Attackers have wiped thousands of MongoDB servers that were left open to the internet. This one has no public address, and it asks for a password even on your private network.
- **Apps and agents reach it by name.** Everything in your Fly.io organization connects to one private address, from the same region or from another one.
- **Queries stay close.** Put the app and the database in the same region, and a page that runs twenty queries doesn't cross the internet twenty times.
- **Your documents are encrypted on disk.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days. The passwords stay encrypted in a vault.

## After you deploy

1. Save the two passwords that the deploy shows you.
2. Copy the connection string, put in the app's password, and set it as a secret on your app.
3. Open the tunnel from your computer and look around with `mongosh` or MongoDB Compass.
4. Copy your old database in if you are moving from another host.

The deploy notes below cover each command, extra databases, backups and updates.

## Questions

### Is MongoDB free?

Yes. MongoDB Community Server costs nothing to run, for commercial apps too, and this template runs that edition. Its license, the SSPL, allows running it for your own apps, and it adds conditions for anyone who offers MongoDB itself to others as a service. Fly.io bills you for the server.

### How much does it cost to self-host MongoDB?

{cost} The software costs nothing, so the cost is one Machine and a Volume. There is no charge per read, per write or per database.

### What are the alternatives to MongoDB Atlas?

Self-hosted MongoDB, like this template, is the closest, because your code and drivers stay the same. FerretDB and Amazon DocumentDB accept MongoDB drivers too, with some features missing. If you can change your code, Postgres with JSONB columns does much of the same work, and Fly.io can manage that one for you.

### Does self-hosted MongoDB support transactions?

A change to one document always happens in full or not at all, however much is nested inside it. Transactions across several documents, and change streams, need a group of servers called a replica set, and this template runs one server. If your app needs them, as apps built with Prisma do, Atlas is the better pick.

### How do I connect to MongoDB from my laptop?

Install flyctl, Fly.io's command line tool, then run one `fly proxy` command and leave it open. It makes an encrypted tunnel, so `mongosh` or MongoDB Compass connects to `127.0.0.1` as if MongoDB ran on your computer.

### Can I use this MongoDB with Mongoose and Node.js?

Yes, when the app runs in the same Fly.io organization. Both the Node.js driver and Mongoose take the connection string that the deploy shows you. Keep it in a secret on your app, not in your code.

### Is my data safe in this MongoDB?

It is private, protected by a password and encrypted on disk, with a snapshot each day. It is still one server, with no standby to take over. For data you can't lose, take your own dumps on a schedule, or use a managed database.

### Can I move my database from MongoDB Atlas?

Yes. One command on the Machine copies a database from your old server straight into this one, with its indexes. Atlas answers only the addresses on its access list, so add the Machine's address there first.

## Deploy MongoDB on Fly.io

Choose Deploy, pick a name and the region your app runs in, and Fly.io creates the Machine, the Volume, the user and both passwords. A few minutes later, paste one connection string into your app and save your first document.

## Links

- [MongoDB website](https://www.mongodb.com)
- [MongoDB manual](https://www.mongodb.com/docs/manual/)
- [MongoDB source on GitHub](https://github.com/mongodb/mongo)
- [Docker official image](https://hub.docker.com/_/mongo)
- [MongoDB Atlas pricing](https://www.mongodb.com/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
