Open your database from any browser, even when it isn't on the internet. DbGate is a free, open source database manager for Postgres, MySQL, MariaDB, SQL Server, MongoDB, Redis, SQLite and more, and a web-based alternative to TablePlus, DBeaver and phpMyAdmin. Look through tables like a spreadsheet, fix a row, write a query or export a report, all in one tab. There is no app to install on each computer, and no license for each device.

This template runs DbGate on Fly.io behind a password, inside your private network, so it can reach the databases that your apps use.

## What you can do with DbGate

- **Fix one wrong value.** Edit rows in a grid, read the SQL that DbGate is about to run, then save.
- **Answer a question in a minute.** Filter, sort and follow foreign keys from an order to its customer without writing a join.
- **Write SQL with help.** Code completion knows your tables, and you can keep the queries you use often as files.
- **Move data in and out.** Import and export CSV, Excel, JSON and XML.
- **Understand an old database.** Draw a diagram of the tables and how they connect.
- **Use one tool for all of them.** Look at Postgres, then MongoDB, then Redis, in the same window.

## DbGate compared with other tools

### DbGate vs TablePlus

TablePlus is a quick, well-made app for Mac, Windows and Linux, sold with a license for each device. It runs on your computer, so it needs a way in to each private database. DbGate runs in the browser and is free, on a server small enough to fit in Fly.io's Free plan. Pick TablePlus if you spend all day in a database on one computer. Pick DbGate if you want the same view from any computer, next to the database.

### DbGate vs DBeaver

DBeaver's free Community edition knows more kinds of databases than nearly any other tool, in a large desktop app. Its web version is CloudBeaver. DbGate is lighter and easier to learn, and the desktop and web versions look the same. Pick DBeaver for unusual databases and deep features. Pick DbGate for daily work.

### DbGate vs phpMyAdmin and Adminer

phpMyAdmin is only for MySQL and MariaDB. Adminer is one small PHP file that opens several databases. Both do the job on a web host. DbGate is more comfortable for longer work, with tabs, saved queries, diagrams and support for MongoDB and Redis.

### DbGate vs pgAdmin

pgAdmin is the full administration tool for Postgres, with screens for roles, backups and server settings. Pick it if you run Postgres servers for a living. Pick DbGate if you mostly look at data, and not only in Postgres.

## Hosting DbGate on Fly.io

A web database tool is only useful if it can reach your databases, and only safe if strangers can't reach the tool. This template runs DbGate from its official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for your connections, queries and settings. The Machine stops when nobody uses it and starts again on the next visit. The launch sets the password for the one login, `admin`, keeps it as a Fly.io secret, and gives DbGate an HTTPS address.

## Why run DbGate on Fly.io

- **Reach private databases without a tunnel.** DbGate is on your organization's private network, so it opens Fly.io's Managed Postgres and database apps that have no public address.
- **Work from any computer.** A borrowed laptop or a tablet needs a browser and your password, nothing else.
- **Costs little when the tab is closed.** The Machine stops, and only the small disk is billed until you come back.
- **Your connections are kept safe.** They are on a Volume that is encrypted at rest, with a snapshot every day.

## After you deploy

1. Save the password from the deploy and sign in as `admin`.
2. Select New connection and enter your database's address. For one on Fly.io, use its private address.
3. Open a table and look around.
4. For a production database, turn on the read-only option.

The deploy notes below cover saved passwords, updates, backups and longer sign-ins.

## Questions

### Is DbGate free?

Yes. The Community edition, which this template runs, is free and open source under the GPL-3.0 license, for work too. A paid Premium edition adds charts, a visual query designer, database compare and an AI chat. Fly.io bills for the server.

### How much does it cost to host DbGate?

The software costs nothing, so the cost is one small Machine, which stops when idle, and a Volume. This page shows the most it costs in a month before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to DbGate?

TablePlus or DBeaver, for a desktop app. pgAdmin, for running Postgres servers. phpMyAdmin or Adminer, for a small web tool. NocoDB, if people who don't know SQL will edit the data.

### Which databases does DbGate support?

Postgres, MySQL, MariaDB, SQL Server, Oracle, SQLite, MongoDB, Redis, ClickHouse, CockroachDB and others. A few cloud databases, such as Amazon Redshift, need the Premium edition.

### Can I connect it to Postgres on Fly.io?

Yes, if both are in the same Fly.io organization. For Managed Postgres, copy the host, user and password from the cluster's Connect tab and turn on SSL. For a Postgres app of your own, use its `.internal` address.

### Is it safe to use with a production database?

Give DbGate a database user with only the rights it needs, and mark the connection as read-only when you only look. You can also have DbGate ask for the database password each time instead of saving it.

### Can my team share one DbGate?

You can add more logins, but everyone sees the same saved connections. Separate users with their own roles are part of the paid Team Premium edition.

## Deploy DbGate on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the password and the HTTPS address. A few minutes later you sign in, add a connection and see your tables.

## Links

- [DbGate website](https://www.dbgate.io/)
- [DbGate source on GitHub](https://github.com/dbgate/dbgate)
- [DbGate docs and editions](https://docs.dbgate.io/dbgate/index.html)
- [Connect to Managed Postgres](https://docs.fly.io/postgres/client-configuration)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
