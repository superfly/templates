# MongoDB

[MongoDB](https://www.mongodb.com) is a document database: it stores data as JSON-style documents, not as rows in tables. This template runs the Docker official image of MongoDB Community Server, version 9.0.9, with no public address.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/data/db`, for the databases. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **A user** named `app`, who can read and write the database `app`. MongoDB creates the database when your app first writes to it.
- **Two generated secrets:** `MONGO_APP_PASSWORD` for the user `app`, and `MONGO_INITDB_ROOT_PASSWORD` for `root`. A third secret, `GLIBC_TUNABLES`, holds a plain memory setting of MongoDB's own image.
- **No public address.** Your other apps connect over your organization's private network, and you connect through a tunnel.

The container starts MongoDB with `--ipv6 --bind_ip_all`. Fly.io's private network uses IPv6, and MongoDB listens on IPv4 only without `--ipv6`, so keep both flags in `containers.json` when you update.

## Monthly cost

About $7.15 in Ashburn (`iad`): $6.70 for the Machine and $0.45 for the volume.

## First connection

**From another app in the same Fly.io organization,** set the connection string as a secret on that app, under the name it reads:

```sh
fly secrets set MONGODB_URI="mongodb://app:<password>@<app>.internal:27017/app?authSource=app" -a <your other app>
```

For an app that wants the parts: host `<app>.internal`, port `27017`, database `app`, user `app`, authentication database `app`.

**From your computer,** you need [flyctl](https://docs.fly.io/flyctl/install) and a MongoDB client, such as [`mongosh`](https://www.mongodb.com/try/download/shell) or [MongoDB Compass](https://www.mongodb.com/products/tools/compass).

1. Open the tunnel, and leave it running: `fly proxy 27017 -a <app>`. If port 27017 is in use on your computer, run `fly proxy 27018:27017 -a <app>` and use port 27018 below.
2. Read the password if you didn't save it: `fly ssh console -a <app> -C "printenv MONGO_APP_PASSWORD"`
3. Connect: `mongosh mongodb://app@127.0.0.1:27017/app`, and paste the password.

**To add a database and a user for another app,** connect as `root` with `mongosh mongodb://root@127.0.0.1:27017/admin`:

```js
db.getSiblingDB('shop').createUser({ user: 'shop', pwd: '<password>', roles: [{ role: 'readWrite', db: 'shop' }] })
```

That app's connection string is `mongodb://shop:<password>@<app>.internal:27017/shop`.

## Known limits

- **No transactions and no change streams.** MongoDB offers both only on a replica set, and this is one server. An app that needs a replica set, such as one that uses Prisma, doesn't work with it.
- **One Machine only.** The data is on one volume, with no replica and no failover. A deploy or a restart stops the database for about 15 seconds.
- **The passwords are set once.** MongoDB reads both secrets only on its first start. To change one, run `db.getSiblingDB('app').changeUserPassword('app', '<new>')` as `root`, then set the secret to the same value.
- **Everyone in your Fly.io organization can reach port 27017,** so the passwords matter. `root` can sign in over the network too.
- **The user `app` can't drop its database or change a collection's options.** To allow both, run `db.getSiblingDB('app').grantRolesToUser('app', ['dbAdmin'])` as `root`.
- **1 GB is the size.** Eighty clients, large sorts and a backup at the same time left more than 200 MB free, with no errors. At 512 MB MongoDB held a light load, but large sorts used all the memory and swap, and it stopped answering.
- Not tested: an upgrade to a new version, a copy from MongoDB Atlas, MongoDB Compass, and a real app on top.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Stay on 9.0 for fixes only, and read MongoDB's upgrade notes before a new major version.
- **Back up:** write a dump on the Machine, then download it:

```sh
fly ssh console -C "sh -c 'mongodump --uri=\"mongodb://app:\$MONGO_APP_PASSWORD@127.0.0.1/app\" --archive=/tmp/app.archive --gzip'"
fly ssh sftp get /tmp/app.archive
```

  Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Move a database in:** open a shell on the Machine with `fly ssh console`, then copy straight from the old server. Put its connection string and its database's name in place of `<old server>` and `<old db>`. MongoDB Atlas answers only the addresses on its IP access list, so add the Machine's outbound address there first.

```sh
mongodump --uri="<old server>/<old db>" --archive | mongorestore \
  --uri="mongodb://app:$MONGO_APP_PASSWORD@127.0.0.1/?authSource=app" \
  --archive --nsFrom="<old db>.*" --nsTo="app.*"
```

- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **`Authentication failed`** with the right password. The client looked for the user in another database. Add `?authSource=app` for the user `app`, or `?authSource=admin` for `root`.
- **`Command find requires authentication`.** The connection string has no user name and password.
- **`not authorized on …`** as `app`. That user can read and write only the database `app`. Check the name at the end of the connection string.
- **`does not support retryable writes`, or `only supported on replica sets`.** The app started a transaction or a change stream. See Known limits.
- **`ECONNREFUSED` on 127.0.0.1.** The `fly proxy` command isn't running.
- **An app can't find `<app>.internal`.** It runs outside your Fly.io organization. The address works only inside it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 28, 2026 | v0.5.41 | `iad` | 42 s |

A second app in the organization connected to `<app>.internal` over IPv6 as `app`, wrote a document and read it back. Without the two flags, the same image refused that connection. `app` and `root` signed in through the tunnel. Reading without a password, with a wrong one, or from another database as `app` was refused. The documents survived a redeploy and a restart, and the app had no public IP address. A dump restored a dropped collection, and the move-in command copied another database on the same server, with its index.

The logo is [`docs/leaf.svg`](https://github.com/mongodb/mongo/blob/75c66a58b0fcc92be8c80b4f5461c0c7ab25633f/docs/leaf.svg) from the MongoDB repo. MongoDB® and the leaf logo are registered trademarks of MongoDB, Inc. This template is not affiliated with or endorsed by MongoDB, Inc.
