# NATS

[NATS™](https://nats.io) is a messaging server. One app publishes a message on a subject, such as `orders.new`, and every app that listens to that subject gets it. Its storage part, JetStream, also keeps messages on disk until your apps have read them. This template runs the Docker official image, version 2.15.4, with a private address for your apps.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on, and 512 MB of swap. NATS holds up to 64 MB for each reader that falls behind, and the swap covers a short pile-up.
- **One volume:** 3 GB at `/data`, for streams, key-value buckets and files. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the messages.
- **A user** named `app`, with every right.
- **One generated secret:** `NATS_PASSWORD`, the password of `app`.
- **A private address for your apps,** on port 4222. It has no public address and no web page.
- **`nats-server.conf`,** copied into the Machine at each deploy:
  - JetStream is on, with its store on the volume. It takes at most 75% of the free disk, about 2 GB here, and streams in memory at most 64 MB.
  - `sync_interval: "1s"` saves stored messages to disk each second. NATS's default is 2 minutes.
  - NATS's monitoring page has no password, so it listens on `127.0.0.1` only.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First connection

**From another app in the same Fly.io organization,** set the URL as a secret on that app:

```sh
fly secrets set NATS_URL="nats://app:<password>@<app>.internal:4222" -a <your other app>
```

To read the password again: `fly ssh console -a <app> -C "printenv NATS_PASSWORD"`.

**From your computer,** you need [flyctl](https://docs.fly.io/flyctl/install) and the [`nats` command](https://github.com/nats-io/natscli#installation).

1. Open the tunnel, and leave it running: `fly proxy 4222 -a <app>`. If port 4222 is in use on your computer, run `fly proxy 14222:4222 -a <app>` and use port 14222 below.
2. In a second terminal, save the connection: `nats context add fly --server nats://127.0.0.1:4222 --user app --password <password> --select`
3. Listen with `nats sub hello`, and send with `nats pub hello world` in a third terminal.

## Keep messages

A plain message goes only to the apps that listen at that moment. To keep messages, make a stream for their subjects:

```sh
nats stream add ORDERS --subjects "orders.*" --storage file --max-age 7d --max-bytes 500MB --defaults
```

Your app publishes with its library's JetStream call, which waits for the confirmation. Set an age or a size on each stream, so that old messages make room for new ones.

## Known limits

- **One Machine only.** There is no replica and no failover. A deploy or a restart stops NATS for 5 to 20 seconds. Most client libraries connect again by themselves, and plain messages sent in that time are lost.
- **A reader that can't keep up is cut off,** at 64 MB behind or after 10 seconds without reading. In a test with 10 readers that stopped at once, nobody got an answer for about 10 seconds, and then NATS went on.
- **A full store refuses new messages** with `insufficient resources`. Plain messages still go through.
- **A crash of the whole Machine can lose the last second** of stored messages.
- **Long, heavy load is slower.** The CPU is shared, so a burst is quick and a steady load gets less. With stored messages of 1 KB, a test had 17,000 a second for 20 seconds, then 8,000.
- **Everyone in your Fly.io organization can reach port 4222.** It needs the password.
- Not tested: MQTT, WebSocket, leaf nodes, a cluster, and restoring a snapshot.

## Give each app its own user

In `nats-server.conf`, replace the `authorization` block:

```
authorization {
  users = [
    { user: "app", password: $NATS_PASSWORD }
    { user: "shop", password: $SHOP_PASSWORD, permissions: { publish: "shop.>", subscribe: ["shop.>", "_INBOX.>"] } }
  ]
}
```

Then run `fly secrets set --stage SHOP_PASSWORD=<new password> -a <app>` and `fly deploy`. The user `shop` can send and read only on subjects that start with `shop.`, and can't manage streams. [NATS's docs](https://docs.nats.io/reference/config/authorization/users) list the other rights.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it. The text of `nats-server.conf` is the `raw_value` under `[[files]]`. Edit it there, or move it into `nats-server.conf` and replace `raw_value` with `local_path = 'nats-server.conf'`.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Stay on the newest release line.** From January 15, 2027, public fixes go only to it, with 30 days for the change after each new line ([NATS's note](https://nats.io/blog/nats-server-release-process-changes)).
- **Back up streams, buckets and files:** with the tunnel open and the connection saved, `nats backup account ./nats-backup`. To put them back on a server that doesn't have them, `nats backup restore account ./nats-backup`. The restore stops at the first stream that already exists.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID).
- **Restart:** `fly machine restart <machine id>`.
- **Change the password:** `fly secrets set NATS_PASSWORD=<new password> -a <app>`. NATS restarts with it. Use letters and digits, and start with a letter: NATS reads a value such as `12345678` or `5k` as a number, and doesn't start.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`, then restart the Machine. NATS works out its limit at the start.

## Troubleshooting

- **`Authorization Violation`.** The user or the password is wrong. The user is `app`.
- **An app can't reach `<app>.internal`.** In the first seconds after a launch, the address may not answer yet: try again. If it goes on, the app runs outside your Fly.io organization. The address works only inside it.
- **`insufficient resources`.** The store is full. `nats stream ls` shows the sizes. Empty one with `nats stream purge <name>`, or grow the volume.
- **Messages are missing.** No stream has their subject, so only the apps that listened at that moment got them.
- **`Slow Consumer Detected` in `fly logs`.** An app reads slower than others send. Start more copies of it in a [queue group](https://docs.nats.io/concepts/queue-groups), or let it read from a stream.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 15 s |

From another app in the organization, port 4222 answered and 8222 and 6222 were closed. A missing and a wrong password were refused. A Python app sent plain messages, worked through 200 stored ones and used a key-value bucket. The `nats` command worked through the tunnel.

An update from 2.14.11 to 2.15.4 kept 5,000 stored messages, the place of their reader, a key-value entry and a 3 MB file. After a hard stop, all 275 confirmed messages were there. With the store full, new messages were refused, and accepted again after a purge. The backup brought back a stream, a bucket and a file. The user `shop` was refused outside its subjects.

The logo is [`nats-icon-color.svg`](https://github.com/cncf/artwork/blob/d8ed92555f9aae960ebd04788b788b8e8d65b9f6/projects/nats/icon/color/nats-icon-color.svg) from the CNCF artwork repository. NATS is a trademark of The Linux Foundation.
