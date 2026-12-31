# Windmill

[Windmill](https://www.windmill.dev) turns scripts into workflows, scheduled jobs, webhooks and internal apps. This template runs Windmill v1.920.0 with its own Postgres 18, as two containers in one Machine. In Windmill's standalone mode, one process is both the server and the worker that runs your scripts.

The image is Windmill's Community Edition. It is free to run as it is, for yourself or your company, within the limits built into it. It isn't all open source: Windmill Labs adds proprietary parts to the image, and you need a [commercial license](https://github.com/windmill-labs/windmill/blob/v1.920.0/LICENSE) to resell it, offer it as a managed service, modify it, or make it part of a product.

## What it creates

- **One Machine:** `shared-cpu-1x` with 2 GB and 1 GB of swap, always on.
- **One volume:** 5 GB at `/var/lib/postgresql`, for the Postgres database. It holds your scripts, flows, apps, secrets and run history. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `POSTGRES_PASSWORD`. Postgres asks for it on every connection, also from inside the Machine. Other apps in your Fly.io organization can reach the database over the private network, but only with this password, and the internet can't reach it at all. Scripts can't read the password.

Destroying the app also destroys the volume.

## Monthly cost

About $13.45 in Ashburn (`iad`): $12.70 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

Do this right after the deploy. Until you finish, anyone who opens the site can sign in with the default login, which the sign-in page shows.

1. Open the app in a private window and sign in as `admin@windmill.dev` with the password `changeme`. After the last page of the setup, Windmill puts your new password in the page's address, and a normal window keeps that in its history. If you used one, delete that entry.
2. Choose **Quick setup** and go through its pages. You can leave the first three as they are.
3. On the last page, **Root login & Resource Types**, enter your own email and password and choose **Set account & finish**. That deletes the default login. **Skip setup** leaves it active.
4. Sign in with your account and create a workspace.

Nobody can sign up. Add people under Instance settings > Users, then add them to a workspace.

## Known limits

- **One job at a time.** Other jobs wait in line. See Update and back up for a second worker.
- **Python, TypeScript, JavaScript, Go, Bash, PowerShell and SQL work.** PHP, Ruby, Java, C#, Rust, R and Ansible need Windmill's larger `windmill-full` image, and Deno needs an image of your own.
- **The Community Edition** stops at 50 users, 10 of them with SSO, 3 workspaces and 4 groups, and keeps job details for 30 days. Audit log details, SAML, autoscaling, and Kafka, NATS and SQS triggers need an Enterprise license. See Windmill's [pricing](https://www.windmill.dev/pricing).
- **People who can write scripts can run any code** in the Windmill container. Give that role only to people you trust.
- **No email.** Invites and alerts by email need an SMTP server, under Instance settings. Email triggers don't work, because the app has no public mail port.
- **Each deploy takes the site down for about 20 seconds,** and jobs that run at that moment can fail or start again.
- **One Machine only.** A second one would be a separate, empty Windmill.
- **Managed Postgres doesn't work.** Windmill needs a database role that only a Postgres superuser can create.
- Not tested: SSO, real mail, AI features, a custom domain, `windmill-full`, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Windmill changes its database when it starts.
- **Update Windmill:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Update Postgres:** stay on 18. A new major version can't read the old files: see Windmill's [guide](https://www.windmill.dev/docs/advanced/self_host#upgrade-postgresql-to-18).
- **Back up the database:** snapshots last 5 days, so keep a copy of your own.
  1. Run `fly ssh console --container postgres -C "pg_dumpall -U postgres -f /var/lib/postgresql/windmill.sql"`. Use `pg_dumpall`, not `pg_dump`, because Windmill also needs its database roles.
  2. Copy it off, and delete it from the volume after a good download: `fly ssh sftp get --container postgres /var/lib/postgresql/windmill.sql windmill-$(date +%F-%H%M).sql && fly ssh console --container postgres -C "rm /var/lib/postgresql/windmill.sql"`. The file holds your secrets and the key that opens them, so store it safely.
- **Run two jobs at once:** copy the whole `windmill` container in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Name the copy `worker`, add `"env": { "MODE": "worker" }` to it, and run `fly deploy`. Windmill advises one worker for each CPU, with 1 to 2 GB of memory each.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, and change Base url under Instance settings > Core.

## Troubleshooting

- **A job stays in the queue.** The worker takes one job at a time. The Runs page shows what is running, and you can cancel it there.
- **A job fails with `not installed on this worker`.** Its language isn't in this image: see Known limits.
- **You lost the superadmin password.** Another superadmin can set a new one under Instance settings > Users, so add a second superadmin early.
- **The first run in a language takes some seconds longer.** Windmill downloads what the script needs. It does so again after each restart or deploy.
- **`DATABASE_URL may be a potentially sensitive environment variable` at each deploy** is normal. The address in it has no password: that is in the `POSTGRES_PASSWORD` secret.
- **`relation "_sqlx_migrations" does not exist` in the first log** is normal: Windmill looks for its tables before it creates them.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 33 s |

After the setup, the default login was refused. Scripts in Python, TypeScript, Go, Bash and PowerShell, a Postgres query, a two-step flow, a schedule and a webhook all ran. A script that looked for the database password didn't find it. Without the password, Postgres refused connections from inside the Machine and from another app in the organization. The workspace, a secret and the schedule survived a restart, 60 webhook runs with 10 at once had no failures, and a dump was copied off the volume.

The logo is [`logo.svg`](https://github.com/windmill-labs/windmill/blob/ddbdc1e40b64b316e41446f53401c942374f8688/frontend/static/logo.svg) from the Windmill repo.
