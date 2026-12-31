# n8n with workers

[n8n](https://n8n.io) is a workflow automation tool: it connects your apps, and runs on schedules and webhooks. This template runs the official image, version 3.7.6, in queue mode: one process has the editor and the webhooks, and a separate worker runs the workflows. For the simpler setup, with one process, use [n8n](https://fly.io/templates/n8n).

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with three containers. `n8n` has the editor, webhooks and schedules. `worker` runs the workflows, up to 10 at a time. `valkey`, a free Redis-compatible store, holds the queue.
- **One 1 GB volume** for Valkey. It writes each job there within a second, so waiting jobs are kept through a restart or a crash.
- **One Managed Postgres cluster** on the Developer plan. Workflows, credentials, run history and files from workflows go there.
- **One generated secret:** `N8N_ENCRYPTION_KEY`, which encrypts the credentials you save in n8n. Both n8n containers use it. Six more secrets, `N8N_SMTP_*`, wait for your mail server.

Valkey listens on `127.0.0.1` only, so nothing outside the Machine can reach it.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $17.54 in Ashburn (`iad`): $13.39 for the Machine, $4 for Postgres and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the owner account. Until you do, anyone who opens the URL can.
2. Save a copy of the encryption key: `fly ssh console -a <app> -C "printenv N8N_ENCRYPTION_KEY"`
3. Build a workflow and publish it. Its webhook URL already uses the app's address, and the worker runs it.

## Email

Invites and password resets need a mail server. This command connects yours and restarts the app:

```sh
fly secrets set -a <app> N8N_SMTP_HOST=smtp.example.com N8N_SMTP_USER=<user name> N8N_SMTP_PASS=<password> N8N_SMTP_SENDER=n8n@example.com
```

It uses port 465. For port 587, add `N8N_SMTP_PORT=587 N8N_SMTP_SSL=false`.

## Known limits

- **Never change `N8N_ENCRYPTION_KEY`.** n8n can't read its saved credentials without it.
- **One Machine only.** The queue is on its volume. A second main n8n also needs an Enterprise license. See [Run more at once](#run-more-at-once).
- **The worker page in Settings needs an Enterprise license.** `fly logs -a <app>` shows what the worker does.
- **Upstash Redis delays jobs.** A worker keeps several blocking reads open on one connection, and Upstash can hold the answer until the others time out. Webhooks then took up to 40 seconds in a test. Keep Valkey, or use a Redis server of your own.
- **Postgres can fill up.** The Developer plan holds up to 5 GB, and files from workflows count. A full disk takes the database down.
- **Community nodes are installed again after each deploy,** because a deploy resets the Machine's own disk. n8n does it by itself.
- **Code nodes run JavaScript only.** Python needs a separate runner.
- **No email until you connect a mail server.** n8n gives you invite links to send yourself, and nobody can reset a forgotten password. See [Email](#email).
- Not tested: workers on other Machines and a custom domain.

## Run more at once

The containers are in `containers.json` here. After a launch, they are in the `machine_config` line of the app's `fly.toml`.

- **More jobs for the worker:** change `"cmd": ["worker"]` to `["worker", "--concurrency=20"]`, then run `fly deploy`. n8n advises 5 or more.
- **A larger Machine:** change `size` and `memory` under `[[vm]]` in `fly.toml`, then run `fly deploy`. All containers share it.
- **A second worker:** copy the `worker` container under a new name, and give the copy its own `QUEUE_HEALTH_CHECK_PORT` and `N8N_RUNNERS_BROKER_PORT`, such as 5698 and 5699.
- **More than one Machine:** run Valkey or Redis as an app of its own, with a password. Then workers on other Machines can reach it, with the same encryption key and Postgres database. Use a larger Postgres plan too, because each worker opens its own connections.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. It updates both n8n containers. A new tag with the old digest deploys the old version. n8n changes its database when the new version starts, and the old image doesn't undo that, so read the release notes first.
- **Keep the encryption key:** `fly ssh console -a <app> -C "printenv N8N_ENCRYPTION_KEY"`. A restored database can't decrypt its credentials without it.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **Workflows stay queued.** The worker isn't running. `fly checks list -a <app>` shows the `worker` check, and `fly logs -a <app>` shows why.
- **Webhook URLs show the wrong address.** `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` must hold the app's public URL.
- **Saved credentials don't decrypt.** `N8N_ENCRYPTION_KEY` changed or was never set.
- **The Machine runs out of memory.** Run `fly scale memory 4096 -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 39 s |

The first visitor made the owner account, and a second owner sign-up was refused. A webhook workflow with a Code node ran on the worker and saved a file. 10 callers sent 200 webhooks with no errors, and most got their answer within half a second. With 300 slow jobs sent, Valkey was stopped hard and the Machine was restarted, and no job was lost. With a second worker container and `--concurrency=20`, all 25 ran at the same time. With the command under Email, a password reset and an invite reached a test mail server on port 465.

The logo is [`favicon.svg`](https://github.com/n8n-io/n8n/blob/ce207cc39159a1cc78720759dd7f7f4807ba9a1c/packages/%40n8n/backend-docs-site/public/favicon.svg) from the n8n repo.
