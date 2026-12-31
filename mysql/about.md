Get a [MySQL](https://www.mysql.com) database for your app without putting it on the internet. MySQL is the open source SQL database behind WordPress, Laravel and a large part of the web, and almost every language, framework and hosting guide knows how to talk to it. Run your own and you get the whole server: as many databases as you like, a root user, and no charge per row or per query. It is a small, private alternative to Amazon RDS for a side project, a client site or a new product.

This template gives you a private MySQL server on Fly.io with a database, a user and strong passwords already made, ready for your app to connect a few minutes after you choose Deploy.

## What you can do with MySQL

- **Run the app you already have.** Laravel, Rails, Django and most PHP software connect with one URL or four settings.
- **Host WordPress and shops.** WordPress, WooCommerce, Drupal and Magento all keep their pages, orders and users in MySQL.
- **Bring an old project along.** Load a dump from your last host, change the connection settings, and the app carries on.
- **Keep several small apps in one place.** Give each app its own database and its own user on the same server, and pay for one.
- **Test against the real thing.** Copy production's structure into a second server, try the scary migration there, and delete it afterwards.
- **Answer questions with SQL.** Open it from your laptop with DBeaver, TablePlus or the `mysql` command, or connect a dashboard tool such as Metabase.

## MySQL compared with other tools

If your app already needs MySQL, the choice is where to run it. If you are starting fresh, it is also worth a look at Postgres.

### MySQL vs PostgreSQL

Both are free, mature and quick enough for almost any app. Postgres has more data types and extensions, such as pgvector for AI search and PostGIS for maps. MySQL is what WordPress and much PHP software expect, and many teams know it best. Fly.io runs Postgres for you as Managed Postgres, with backups and automatic failover. Pick Postgres if your app supports both, or if you want the database looked after. Pick MySQL if your app or your team is built on it.

### MySQL vs MariaDB

MariaDB began as a copy of MySQL, made by MySQL's first developers, and the two have grown apart since. Most apps run on either. Each now has features the other lacks, and a dump from a recent version of one may need edits before the other accepts it. Pick MariaDB if your current host or Linux server runs it. Pick MySQL to match Amazon RDS, Google Cloud SQL or a tool that names MySQL in its requirements.

### MySQL vs Amazon RDS

RDS runs MySQL for you, with patches, backups you can rewind to the minute, and a standby server if you pay for one. It also comes with the rest of AWS: networks, security groups and a bill with many lines. This template is one server with one predictable cost, next to your Fly.io apps. Pick RDS if an hour of lost orders would hurt your business. Pick your own MySQL for sites, internal tools and products that are still finding their feet.

### MySQL vs PlanetScale

PlanetScale hosts databases, and its MySQL-compatible one is built on Vitess, with branches for schema changes and room for very large tables. It suits a product with heavy traffic and a team that changes its schema every week. Pick PlanetScale when one server is no longer enough. Pick this template when one server is plenty.

## Hosting MySQL on Fly.io

This template runs the Docker official MySQL image, on a long-term support release, on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the databases. The launch makes two strong passwords, one for your app and one for root, and keeps them as Fly.io secrets. MySQL creates the first database and its user on the first start.

There is no public address. Your apps on Fly.io use a private one, and you open an encrypted tunnel from your own computer when you want to look inside.

## Why run MySQL on Fly.io

- **Nobody outside can knock.** A MySQL server on a public address gets password guesses all day. This one answers only on your organization's private network.
- **Next door to your app.** Put both in the same region, and a page that runs thirty queries doesn't pay for thirty trips across the internet.
- **Your customers' data is encrypted on disk.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.
- **Full control.** You have the root user, so you can add databases and users and change settings, which some hosted plans don't allow.
- **A clean stop, every time.** The template gives MySQL time to finish writing before the Machine stops, so a deploy doesn't cut it off.

## After you deploy

1. Save the two passwords that the deploy shows you.
2. Give your app the private address, the user `app`, the database `app` and its password.
3. Open the tunnel from your computer and connect with your favorite MySQL client.
4. Import a dump if you are moving from another host.

The deploy notes below cover each command, extra databases, backups and updates.

## Questions

### Is MySQL free?

Yes. MySQL Community Server is open source under the GPL, and this template runs that edition. Oracle also sells an Enterprise edition with extra backup, audit and security tools, and most apps never need it. Fly.io bills you for the server. Oracle and MySQL are registered trademarks of Oracle and/or its affiliates. Other names may be trademarks of their respective owners.

### How much does it cost to host a MySQL database?

{cost} The software costs nothing, so the cost is one Machine and a Volume. There is no charge per database, per query or per connection.

### Where can I host a MySQL database for a small app?

Next to the app that uses it. On Fly.io, the database and the app share a private network, so queries stay close, there is no firewall to set up, and nothing is open to the public.

### What are the alternatives to MySQL?

PostgreSQL, if your app supports it, and Fly.io can manage that one for you. MariaDB, for a close relative. SQLite, for a small app on one server. Amazon RDS or PlanetScale, for hosted MySQL.

### How do I connect to MySQL from my laptop?

Install flyctl, Fly.io's command line tool, then run one `fly proxy` command and leave it open. The command makes an encrypted tunnel, so your client connects to `127.0.0.1` as if MySQL ran on your computer. DBeaver, TablePlus, MySQL Workbench and the `mysql` command all work this way.

### Can I use this MySQL for WordPress or Laravel?

Yes, when the app runs in the same Fly.io organization. WordPress needs the host, database, user and password, and Laravel takes the same four in its settings. The deploy shows you the host and the password.

### Is my data safe in this MySQL?

It is private, protected by a password and encrypted on disk, with a snapshot each day. It is still one server, with no standby to take over. For data you can't lose, take your own dumps on a schedule, or use a managed database.

### Can I move my MySQL database from another host?

Yes. Export it with `mysqldump` or your host's export button, open the tunnel, and import the file with one command. Dumps from MySQL 8 usually load as they are. From an older server, read MySQL's upgrade notes first.

## Deploy MySQL on Fly.io

Choose Deploy, pick a name and the region your app runs in, and Fly.io creates the Machine, the Volume, the database and both passwords. A few minutes later you paste the private address into your app, and it has a database that isn't on the public internet.

## Links

- [MySQL website](https://www.mysql.com)
- [MySQL reference manual](https://dev.mysql.com/doc/)
- [MySQL source on GitHub](https://github.com/mysql/mysql-server)
- [Docker official image](https://hub.docker.com/_/mysql)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
