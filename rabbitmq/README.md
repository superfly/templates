# RabbitMQ

[RabbitMQ®](https://www.rabbitmq.com) is a message broker. One app puts a job or an event in a queue, and another takes it out when it's ready. This template runs the Docker official image, version 4.4.2, with a private address for your apps and a management page behind a password.

## What it creates

- **One Machine:** `shared-cpu-2x` with 512 MB, always on.
- **One volume:** 3 GB at `/var/lib/rabbitmq`, for the queues, the users and the settings. Fly.io takes a snapshot of it each day and keeps it for 5 days. Destroying the app deletes the volume and the messages.
- **A user** named `admin`, with every right. RabbitMQ's usual `guest` user doesn't exist.
- **One generated secret:** `RABBITMQ_DEFAULT_PASS`, the password of `admin`.
- **A private address for your apps,** on port 5672 (AMQP). It has no public address.
- **A management page** at `https://<app>.fly.dev`. Without the password, it shows only the sign-in form, the RabbitMQ version and three health checks.
- **`rabbitmq.conf`,** copied into the Machine at each deploy, with two lines:
  - `deprecated_features.permit.transient_nonexcl_queues = true` lets Celery versions before 5.7 work. RabbitMQ 4.4 refuses their queues without it.
  - `raft.wal_max_size_bytes = 32000000` keeps the log of quorum queues small. At RabbitMQ's default of 512 MB, a full log needs more memory at a start than this Machine has.

RabbitMQ's ports for clusters, 4369 and 25672, listen on `127.0.0.1` only.

## Monthly cost

About $4.84 in Ashburn (`iad`): $4.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First connection

**See the management page:** open `https://<app>.fly.dev` and sign in as `admin`. To read the password again: `fly ssh console -a <app> -C "printenv RABBITMQ_DEFAULT_PASS"`.

**From another app in the same Fly.io organization,** set the connection URL as a secret on that app:

```sh
fly secrets set AMQP_URL="amqp://admin:<password>@<app>.internal:5672" -a <your other app>
```

For Celery, the same URL is the `broker_url`.

**From your computer,** you need [flyctl](https://docs.fly.io/flyctl/install).

1. Open the tunnel, and leave it running: `fly proxy 5672 -a <app>`. If port 5672 is in use on your computer, run `fly proxy 15673:5672 -a <app>` and use port 15673 below.
2. Connect your program to `amqp://admin:<password>@127.0.0.1:5672`.

**Give each app its own user,** so that one app can't read another's queues:

```sh
fly ssh console -a <app> -C "rabbitmqctl add_vhost shop"
fly ssh console -a <app> -C "rabbitmqctl add_user shop <new password>"
fly ssh console -a <app> -C "rabbitmqctl set_permissions -p shop shop .* .* .*"
```

Its URL is `amqp://shop:<new password>@<app>.internal:5672/shop`.

## Keep messages through a restart

Declare the queue as durable, send messages as persistent, and turn on publisher confirms. RabbitMQ drops a message that isn't persistent when it stops. Celery makes durable queues and persistent messages by default.

## Known limits

- **One Machine only.** There is no replica and no failover. A deploy or a restart stops the broker for 10 to 30 seconds, and your apps must connect again. Most client libraries do it by themselves.
- **Long, heavy load is slower.** The CPUs are shared, so a burst is quick and a steady load gets less. With small persistent messages, a test had 16,000 a second for half a minute, then 4,000.
- **When memory or disk runs low, publishers wait.** RabbitMQ stops taking messages at 60% of the memory or with 50 MB of disk left, and goes on when consumers empty the queues. To your app, a publish seems to hang.
- **Wrong passwords don't lock the page.** Keep the long generated one, and give your apps their own users.
- **Everyone in your Fly.io organization can reach ports 5672, 15672 and 15692.** The first two need the password. Port 15692 shows totals for monitoring, with no password.
- Not tested: MQTT, STOMP, the stream protocol, a cluster, a custom domain, and restoring a snapshot.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. RabbitMQ doesn't support going back to an older version.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the release notes before a new minor version, such as 4.5.
- **After each update,** run `fly ssh console -a <app> -C "rabbitmqctl enable_feature_flag all"`. A later version can refuse to start without it. RabbitMQ has no setting that does this. By itself, it turns new features on only on its first start.
- **Back up users, queues and rights:** `fly ssh console -a <app> -C "rabbitmqctl export_definitions /tmp/definitions.json"`, then `fly ssh sftp get /tmp/definitions.json -a <app>`. The file has password hashes, so keep it private. It doesn't hold messages. Fly.io's daily snapshots do.
- **Restart:** `fly machine restart <machine id>`. RabbitMQ stops cleanly first, so no saved message is lost.
- **Change the password:** `fly ssh console -a <app> -C "rabbitmqctl change_password admin <new password>"`. RabbitMQ reads the secret only on its first start, so set `RABBITMQ_DEFAULT_PASS` to the same value to keep them equal.
- **Grow the volume:** `fly volumes extend <volume id> -s <GB>`.

## Troubleshooting

- **An app hangs when it publishes.** `fly ssh console -a <app> -C "rabbitmq-diagnostics alarms"` shows if memory or disk is low. Start consumers, delete old queues on the management page, or grow the volume or the memory.
- **`ACCESS_REFUSED`.** The user or the password is wrong, or the user has no rights on that virtual host.
- **An app can't find `<app>.internal`.** It runs outside your Fly.io organization. The address works only inside it.
- **Messages are gone after a restart.** The queue wasn't durable, or the messages weren't persistent.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 21 s |

The admin signed in on the page and through the tunnel. A wrong password and the user `guest` were refused. Every path in RabbitMQ's API list was called with no password, and none gave data except the version and three health checks. From another app in the organization, port 5672 answered, and 4369 and 25672 were closed. The user `shop` couldn't open another app's virtual host. Celery 5.4, 5.5, 5.6 and 5.7 ran tasks.

With the disk full, publishers waited, and went on when a consumer emptied the queue: all 12,732 confirmed messages arrived once. The same held for low memory, with 10,367. A quorum queue with 175,803 messages came back after a redeploy and after a hard stop. A normal `fly machine restart` stopped RabbitMQ cleanly and kept 13,022 messages. An update from 4.3.9 to 4.4.2 kept 6,000 messages in a classic queue, a quorum queue and a stream. With 500 connections open, 170 MB of memory was free.

The logo is [`rabbitmq-logo.svg`](https://github.com/rabbitmq/rabbitmq-website/blob/a426647fcea21f1aabe16e6cff6b608989036750/static/img/rabbitmq-logo.svg) from RabbitMQ's website repository. RabbitMQ is a trademark of Broadcom, Inc. in the U.S. and other countries.
