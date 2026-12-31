# Neo4j

[Neo4j®](https://neo4j.com) is a graph database: it stores things and the links between them, and you query both with Cypher®. This template runs the Docker official image of Neo4j Community Edition, version 2026.11.0, with the APOC Core library.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB and 512 MB of swap, always on.
- **One volume:** 10 GB at `/data`, for the graph, the users and the transaction logs. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **A database** named `neo4j`, and a user `neo4j` who can do everything.
- **One generated secret:** `NEO4J_AUTH`, in the form `neo4j/<password>`. Neo4j reads it on the first start only.
- **An HTTPS address** for Neo4j Browser and the HTTP API, and port 7687 with TLS for Bolt, the protocol that Neo4j Browser and the drivers use. Without TLS, Bolt works only on your organization's private network.
- **Memory settings** from Neo4j's own advice for 2 GB: 512 MB for the heap and 512 MB for the page cache.

## Monthly cost

About $14.89 in Ashburn (`iad`): $13.39 for the Machine and $1.50 for the volume.

## First sign-in

1. Open Neo4j Browser from the deploy's second step, or at `https://<app>.fly.dev/browser/?dbms=neo4j%2Bs://neo4j@<app>.fly.dev:7687`. This link fills in the address and the user.
2. Sign in with the user `neo4j` and the password, which is the part of `NEO4J_AUTH` after the slash.

This makes two people and a link, and draws them:

```cypher
CREATE p = (:Person {name: 'Ada'})-[:KNOWS]->(:Person {name: 'Grace'}) RETURN p
```

**Make a user for your app,** so that a flood of wrong passwords for `neo4j` can't lock your app out:

```cypher
CREATE USER app SET PASSWORD '<password>' CHANGE NOT REQUIRED
```

## Connect

| From | Address |
|---|---|
| Another app in the same Fly.io organization | `bolt://<app>.internal:7687` |
| Your computer, through a tunnel | `bolt://127.0.0.1:7687`, while `fly proxy 7687 -a <app>` runs |
| Anywhere else | `neo4j+s://<app>.fly.dev` |

With the Python driver:

```python
from neo4j import GraphDatabase
driver = GraphDatabase.driver("bolt://<app>.internal:7687", auth=("app", "<password>"))
```

## Known limits

- **One Machine only.** Community Edition has no cluster, no failover and one database for your data. A deploy or a restart stops it for 20 seconds, and for more than a minute when the Machine has used up its CPU burst.
- **Every user can do everything.** Roles and read-only users are in the paid Enterprise Edition.
- **2 GB is for small graphs.** With 200,000 nodes and 800,000 relationships, four large queries, eight readers and three writers ran at once for 35 seconds. Most of the large queries stopped with `MemoryPoolOutOfMemoryError`, some small ones got the same error, and the server stayed up with 750 MB free. Every write that Neo4j accepted was there afterwards.
- **Three wrong passwords lock that user for 5 seconds.** The sign-in is on the internet, so somebody can keep the user `neo4j` locked. Use another user name for your app, or take Neo4j off the internet, as below.
- **The secret sets the password once.** To change it, run `ALTER CURRENT USER SET PASSWORD FROM '<old>' TO '<new>'`. The secret then holds the old one, which no longer works.
- **Anyone can see the sign-in page and the version.** Every query needs a user and a password.
- **Neo4j sends anonymous usage data to its makers.** To stop that, add `NEO4J_dbms_usage__report_enabled = "false"` under `[env]`.
- Not tested: Neo4j Bloom, single sign-on, and an update from version 5.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up while it runs:** run this in Neo4j Browser. APOC writes the graph as Cypher statements.

```cypher
CALL apoc.export.cypher.all('graph.cypher', {format: 'cypher-shell'})
```

  Then download the file, before the next restart or deploy removes it:

```sh
fly ssh sftp get /var/lib/neo4j/import/graph.cypher
```

  It holds the nodes, the relationships, the constraints and the ordinary indexes. It leaves out users and vector indexes, so keep the statements that made those. Fly.io's daily snapshots, kept 5 days, hold everything.
- **Restore into an empty Neo4j:**

```sh
fly ssh sftp put graph.cypher /tmp/graph.cypher
fly ssh console -C "sh -c 'cypher-shell -u neo4j -p \${NEO4J_AUTH#neo4j/} -f /tmp/graph.cypher'"
```

- **Update:** make a snapshot with `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID). Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. A new tag with the old digest deploys the old version.
- **More memory:** change `memory` under `[[vm]]`, and raise the three `NEO4J_server_memory` values with it. This prints Neo4j's advice for 4 GB: `fly ssh console -C "neo4j-admin server memory-recommendation --memory=4g --docker"`.
- **Add Graph Data Science:** set `NEO4J_PLUGINS` to `'["apoc", "graph-data-science"]'` and run `fly deploy`. Both libraries are in the image.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.
- **Take it off the internet:** remove the `[http_service]` and `[[services]]` sections, run `fly deploy`, then `fly ips list` and `fly ips release <address>` for each address. For Neo4j Browser, run `fly proxy 7474 -a <app>` and `fly proxy 7687 -a <app>` in two terminals, and open `http://localhost:7474`.

## Troubleshooting

- **`Connection to instance failed` in Neo4j Browser.** The protocol is empty or wrong. Choose `neo4j+s://`, and keep `<app>.fly.dev:7687` as the address.
- **`AuthenticationRateLimit`.** Too many wrong passwords for this user. Wait 5 seconds, or sign in as another user.
- **`MemoryPoolOutOfMemoryError`.** The query needs more memory than one transaction can have. Add a `LIMIT`, write in batches with `CALL (row) { … } IN TRANSACTIONS OF 10000 ROWS`, or give the Machine more memory.
- **`ServiceUnavailable` from a driver.** Outside Fly.io, use `neo4j+s://`. Inside, use `bolt://<app>.internal:7687`, without `+s`.
- **`Connection refused` on 127.0.0.1.** The `fly proxy` command isn't running.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 53 s |

A sign-in without a password, with a wrong one, or as `neo4j`/`neo4j` was refused over HTTPS and over Bolt. Neo4j Browser over TLS, the Python driver through the tunnel and over TLS, and another app on the private network all worked. The graph, a vector index and a second user survived an update from 2026.10.2, Neo4j shut down cleanly on a restart, and a backup restored on a second server. The link above filled in the address and the user in a browser, and signed in with only the password.

The logo is [`neo4j-icon.svg`](https://github.com/neo4j/neo4j-browser/blob/f0a62183d3efcb98f9051fb4e1fbd07e5e21cf96/src/browser/components/icons/svgs/neo4j-icon.svg) from Neo4j Browser's repository. Neo4j is a trademark or registered trademark of Neo4j, Inc. or its subsidiaries in the United States and/or other countries.
