# Teable

[Teable](https://teable.ai) is a no-code database: tables that look like a spreadsheet, on real Postgres. This template runs the official image, release `2026-12-23T13-42-39Z.4470`.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on.
- **One volume:** 1 GB at `/app/.assets`, for attachments.
- **One Managed Postgres cluster** on the Developer plan, for your tables and accounts.
- **One Upstash Redis database** on the Fixed 250MB plan, with eviction off. It carries the cache, the job queues and live updates.
- **Two generated secrets:** `SECRET_KEY` signs sessions and encrypts saved credentials. `SANDBOX_JWT_SECRET` signs the tokens for Teable's script sandbox. Without it, Teable uses a publicly known default.

Destroying the app leaves Postgres and Redis, which keep costing money until you destroy them too.

## Monthly cost

About $27.54 in Ashburn (`iad`): $13.39 for the Machine, $0.15 for the volume, $4 for Postgres and $10 for Redis. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/auth/signup` right after the deploy and create your account. The first account is the instance's admin.
2. Close sign-ups: open `https://<app>.fly.dev/admin/setting` and turn off "Allow creating new accounts". Until you do, anyone who opens the URL can make an account.

## What the free edition leaves out

The image holds the complete product and runs free without a license key, with no limit on rows, attachments or record history. These need a paid license: automations, the authority matrix (permissions for each table, field and record), user groups, row coloring, button fields, single sign-on, audit logs, and the Users and Spaces pages in System Admin. AI chat, AI fields and the App Builder also need Teable's larger deployment, which this template doesn't create. [Teable's pricing page](https://teable.ai/pricing) has the list.

## Known limits

- **2 GB is the size for a small team.** About 670 MB stays free. Teable's docs ask for 4 GB for a server that also runs Postgres and Redis, up to 50 users. For more people, raise `memory` in `fly.toml`.
- **A restart takes Teable offline for 1 to 3.5 minutes.** It is longest right after another restart, while the shared CPU has no burst left.
- **Ports 3002 and 7070 are for Teable itself:** the web pages and the script sandbox. They listen on IPv4 only, so neither the internet nor your private network reaches them.
- **Postgres holds up to 5 GB** and 20 connections on the Developer plan.
- **Never change `SECRET_KEY`.** Teable encrypts saved credentials with it.
- **No email** until the admin adds a mail server under System Admin > Instance settings > Email.
- **Teable sends usage reports to its makers.** Set `TELEMETRY_REPORT_DISABLED = "true"` in `[env]` to stop them.
- **One Machine only,** because attachments are on its volume.
- Not tested: email, imports, the phone apps, a license key, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update,** in two places. The tables: `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The attachments: `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the release and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Teable changes its database when the new version starts. Its releases are on [GitHub](https://github.com/teableio/teable/pkgs/container/teable).
- **Keep copies of your own:** the Developer plan keeps its daily backup for one day, and volume snapshots are kept for 5 days. Export a table as CSV from its menu.
- **Keep the secret:** `fly ssh console -C "printenv SECRET_KEY"`. A restored database can't decrypt its credentials without it.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `PUBLIC_ORIGIN` in `fly.toml` and deploy.

## Troubleshooting

- **`DATABASE_URL must provide a port` in the logs, and the Machine restarts in a loop.** `PRISMA_DATABASE_URL` has no `:5432` after the host. Teable needs the port in the URL.
- **`The current instance disallow sign up by the administrator`.** Sign-ups are closed. Turn them on while the person signs up, then off again.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 50 s |

A table with records and an attached image survived a restart and a redeploy. A second account could join before sign-ups were closed, and was refused after. 10 callers at once on a table's records for 40 seconds gave no errors.

The logo is [`favicon.svg`](https://github.com/teableio/teable/blob/5afe0a6727bab1ae35426a8bfa2ac90452e4cfb8/apps/nextjs-app/public/images/favicon/favicon.svg) from the Teable repo.
