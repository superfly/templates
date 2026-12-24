DbGate is a database client that runs in the browser, an alternative to DBeaver and phpMyAdmin. Developers use it to look through tables, fix rows and run SQL on Postgres, MySQL, MariaDB, SQL Server, Oracle, SQLite, MongoDB, Redis, ClickHouse and others, without a desktop app on each computer. The Community edition, which this template runs, is free under the GPL-3.0 license.

## What you can do with DbGate

- Edit rows in a grid and read the SQL script of your changes before you save them.
- Change tables, indexes and foreign keys, and draw a diagram of how tables relate.
- Write SQL with code completion and keep the queries as files.
- Import and export CSV, Excel, JSON and XML.
- Back up and restore Postgres, MySQL, SQL Server and SQLite databases from the menu.

## Hosting DbGate on Fly.io

DbGate is one web process with a data folder for connections, queries and settings. Whoever signs in can use every saved connection, so the login matters.

This template runs DbGate on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. It has one login, `admin`, with the password from the launch.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin`, select **New connection** and enter your database's address.
2. Decide how each password is kept. By default, DbGate encrypts it with a key that sits in the same data folder, so anyone with a copy of the folder can read it. For a production database, choose **Don't save, ask for password**.
3. Tick **Is read only** on connections you only look at.
4. To change the admin password, run `fly secrets set PASSWORD=<new password>`.
5. For your own backup, open DbGate so the Machine runs, then run `fly ssh sftp get -R /root/.dbgate`. The copy holds the key too, so store it like a password.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run DbGate on Fly.io

- **It reaches databases that aren't on the internet.** DbGate is on your organization's private network, so your Fly.io databases need no public port for it.
- **An unused DbGate costs only storage.** Close its tab and the Machine stops, with no bill for CPU or memory. Opening DbGate starts it again.
- **Saved connections are on a Volume encrypted at rest.** The admin password is in Fly.io's secrets vault.

## Questions

### How do I connect to a Fly.io Postgres database?

DbGate and the database must be in the same Fly.io organization. For Managed Postgres, copy the host, user and password from the cluster's **Connect** tab and turn on SSL in DbGate. For a database you run as an app, use `<app>.internal`, which only finds Machines that are running.

### Can I open a SQLite file?

Yes, if the file is on DbGate's own Volume. With DbGate open, run `fly ssh sftp put <file> /root/.dbgate/<file>`, then add a SQLite connection with that path.

### Why do I have to sign in again so often?

A sign-in lasts one day, which `TOKEN_LIFETIME = "30d"` under `[env]` changes. DbGate also makes a new session key each time it starts, so an idle stop, a restart or a deploy signs you out. To prevent idle stops, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy. The Machine is then billed all the time.

### Can my team use one DbGate?

Yes, but everyone shares the same saved connections. You can add a login with a secret named `LOGIN_PASSWORD_<name>`. Users and roles managed in the app are in the paid Team Premium edition.

### What does the paid Premium edition add?

Charts, a visual query designer, database compare and AI chat, plus engines such as Amazon Redshift and DynamoDB.

## Links

- [DbGate website](https://www.dbgate.io/)
- [DbGate source on GitHub](https://github.com/dbgate/dbgate)
- [DbGate docs and editions](https://docs.dbgate.io/dbgate/index.html)
- [DbGate environment variables](https://docs.dbgate.io/dbgate/customization/env-variables/index.html)
- [Connect to Managed Postgres](https://docs.fly.io/postgres/client-configuration)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
