# n8n

[n8n](https://n8n.io) is a workflow automation tool: it connects your apps, and runs on schedules and webhooks. This template runs the official image, version 3.7.6.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It has no volume: files from workflows go to Postgres.
- **One Managed Postgres cluster** on the Developer plan.
- **One generated secret:** `N8N_ENCRYPTION_KEY`, which encrypts the credentials you save in n8n.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the owner account. Until you do, anyone who opens the URL can.
2. Save a copy of the encryption key: `fly ssh console -a <app> -C "printenv N8N_ENCRYPTION_KEY"`
3. Build a workflow. Its webhook URL already uses the app's address.

## Known limits

- **Never change `N8N_ENCRYPTION_KEY`.** n8n can't read its saved credentials without it.
- **One Machine only.** A second n8n needs an Enterprise license. Queue mode, with separate workers, isn't in this template.
- **1 GB is the smallest size.** With 512 MB, n8n runs out of memory and restarts in a loop.
- **Postgres can fill up.** The Developer plan holds up to 5 GB, and files from workflows count. A full disk takes the database down.
- **Code nodes run JavaScript only.** Python needs a separate runner.
- **An upgrade changes the database.** Back up first: `fly mpg backup create <cluster id>`.
- **No email.** n8n gives you invite links to send yourself, and nobody can reset a forgotten password until you add n8n's SMTP settings.
- **Some requests are limited per visitor address,** such as 20 password resets in 5 minutes. `N8N_PROXY_HOPS = "2"` in `fly.toml` makes n8n count each visitor's own address.
- Not tested: a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. n8n changes its database when the new version starts, and the old image doesn't undo that, so read the release notes first.
- **Keep the encryption key:** `fly ssh console -C "printenv N8N_ENCRYPTION_KEY"`. A restored database can't decrypt its credentials without it.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **`JavaScript heap out of memory` in the logs.** The Machine has less than 1 GB.
- **Webhook URLs show the wrong address.** `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` must hold the app's public URL. For a custom domain, run `fly certs add <domain>`, change both, and deploy.
- **Saved credentials don't decrypt.** `N8N_ENCRYPTION_KEY` changed or was never set.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 2 min 57 s |
| Dec 17, 2026 | v0.5.36 | `iad` | 2 min 44 s |
| Dec 15, 2026 | v0.5.34 | `sjc` | 3 min 14 s |

A webhook workflow with a Code node ran. The owner account, the workflow, its history and a saved credential survived a restart, a redeploy and an upgrade from 3.6.4. 10 callers at once on the webhook for a minute gave no errors, with about 270 MB free.

On Dec 24, one address asked for password resets until it was refused. Another address was still answered, and a faked address header didn't get around the limit.

The logo is [`favicon.svg`](https://github.com/n8n-io/n8n/blob/ce207cc39159a1cc78720759dd7f7f4807ba9a1c/packages/%40n8n/backend-docs-site/public/favicon.svg) from the n8n repo.
