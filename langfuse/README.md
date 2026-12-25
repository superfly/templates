# Langfuse

[Langfuse](https://langfuse.com) records what your AI app does: each prompt, answer, tool call, token count and cost, as one trace. It also keeps your prompts, runs evaluations and holds test datasets. This template runs the official images, version 4.105.0, with ClickHouse, Valkey, Managed Postgres and a Tigris bucket.

## What it creates

- **One Machine:** `shared-cpu-2x` with 4 GB, always on. It runs four containers: Langfuse's web and worker parts, ClickHouse for the traces, and Valkey for the queue.
- **One volume:** 10 GB at `/var/lib/clickhouse`, for the traces, the scores and the queue. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Managed Postgres cluster:** the Developer plan, for users, projects, prompts and settings.
- **One Tigris bucket:** for the raw events, media files and exports.
- **Generated secrets:** `ENCRYPTION_KEY`, `SALT`, `NEXTAUTH_SECRET` and `CLICKHOUSE_PASSWORD`.
- **Three settings, kept as secrets** so that one command changes them: `AUTH_DISABLE_SIGNUP`, `SMTP_CONNECTION_URL` and `EMAIL_FROM_ADDRESS`. The last two start empty.

It asks for your email, and for a password or it makes one. Langfuse creates your account, an organization and a project on the first start. Nobody else can sign up.

ClickHouse and Valkey listen on `127.0.0.1` only. Nothing outside the Machine can reach them.

## Monthly cost

About $30.89 in Ashburn (`iad`): $25.39 for the Machine, $1.50 for the volume and $4 for Managed Postgres. The bucket is $0.02 per GB after the first 5 GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` and sign in with the email and password from the launch.
2. Open **My project**, then **Settings**, then **API Keys**, and create a pair. Copy the secret key at once, because Langfuse shows it only then.
3. In your app, set `LANGFUSE_BASE_URL=https://<app>.fly.dev`, `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY`, and add [the Langfuse SDK or an integration](https://langfuse.com/docs/observability/get-started).
4. Run your app once. The trace shows in **Tracing** a few seconds later.

## Known limits

- **4 GB on two shared CPUs is the size.** 10 senders sent 20,260 observations in 40 seconds with no errors, and 1.9 GB of memory stayed free. Langfuse's docs ask for 16 GB for one server, so use more memory for large volumes: change `memory` in `fly.toml` and deploy.
- **A restart takes Langfuse offline for about 70 seconds.** Traces that Langfuse already accepted are safe: the queue is on the volume. Your app can lose the ones it sends while Langfuse is offline.
- **To add a teammate,** invite them from the organization's **Settings**, then open sign-up with `fly secrets set AUTH_DISABLE_SIGNUP=false -a <app>`. When they have signed up with the invited address, run it again with `true`. Each change restarts Langfuse. While sign-up is open, anyone can make an account, but a stranger can't see your organization.
- **No email until you add a mail server.** Run `fly secrets set "SMTP_CONNECTION_URL=smtp://<user>:<password>@<host>:587" EMAIL_FROM_ADDRESS=<address> -a <app>`. Password resets need it.
- **The email and password from the launch count on the first start only.**
- **Keep `ENCRYPTION_KEY` and `SALT`.** With new ones, saved provider keys can't be read and API keys stop working.
- **Some features need a paid Langfuse license:** project-level roles, data retention rules, audit logs and SCIM. The rest is under the MIT license.
- **Usage reports are off.** `TELEMETRY_ENABLED = "false"` stops the daily report to Langfuse.
- **One Machine only.** The traces are on one volume.
- Not tested: evaluations with a real model, a real mail provider, single sign-on and the AI gateway.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version changes both databases, and the old image doesn't change them back.
- **Update Langfuse:** change the version and its `@sha256` digest in two places, then run `fly deploy`: the `image` line in `fly.toml`, and the worker's `image` in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Both must be the same version.
- **Update ClickHouse:** stay on 25.12 or later. Read [Langfuse's supported versions](https://langfuse.com/self-hosting/deployment/infrastructure/clickhouse) first.
- **Back up the traces:** open a shell with `fly ssh console -a <app> --container web`, and paste this command. It writes a copy to your bucket while Langfuse runs, and prints `BACKUP_CREATED`:

  ```sh
  wget -qO- --post-data "BACKUP DATABASE default TO S3('$LANGFUSE_S3_EVENT_UPLOAD_ENDPOINT/$LANGFUSE_S3_EVENT_UPLOAD_BUCKET/backups/$(date +%F)', '$LANGFUSE_S3_EVENT_UPLOAD_ACCESS_KEY_ID', '$LANGFUSE_S3_EVENT_UPLOAD_SECRET_ACCESS_KEY')" "http://127.0.0.1:8123/?user=langfuse&password=$CLICKHOUSE_PASSWORD"
  ```

- **Back up users, projects and prompts:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID). The Developer plan also makes a backup each day and keeps it for one day.
- **The volume's daily snapshots,** kept 5 days, are a second copy of the traces.
- **Keep the secrets with the backup:** `fly ssh console -a <app> --container web -C "printenv ENCRYPTION_KEY SALT"`.
- **A full volume:** `fly volumes extend <volume id> --size <GB>`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `NEXTAUTH_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **No traces show up:** check that `LANGFUSE_BASE_URL` is your app's address. The SDKs send to Langfuse Cloud when it is missing. The Python SDK must be v3 or later and the JavaScript SDK v4 or later.
- **"Query hit a resource limit":** choose a shorter time range, or give the Machine more memory.
- **The app doesn't start after an update:** `fly logs -a <app>` shows which database change failed.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 52 s |

The owner signed in with the password from the launch, a wrong password got 401, and nobody else could sign up. Traces sent over OpenTelemetry were readable about 2 seconds later. An image went to the bucket and came back the same, and a CSV export held every row.

Traces, users and API keys survived a restart and a redeploy, and every trace that Langfuse accepted during a restart was there after it. A backup of ClickHouse restored with the same number of rows. An invited teammate joined after sign-up was opened, and a stranger who signed up at the same time saw no organization. One command opened sign-up and one closed it. With a mail server set in one command, a password reset sent its code to a test mailbox.

The logo is [`web/public/icon.svg`](https://github.com/langfuse/langfuse/blob/58e5d187de71b1c0507f7ec3b2cd24bc9e6d1425/web/public/icon.svg) from the Langfuse repo, at v4.105.0.
