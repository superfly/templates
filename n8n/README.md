# n8n

[n8n](https://n8n.io) is a workflow automation tool: it connects your apps, and runs on schedules and webhooks. This template runs the official images, version 3.7.6: n8n, and the task runner that runs Code nodes.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB and 512 MB of swap, always on. It has no volume: files from workflows go to Postgres. It runs two containers:
  - `n8n`: the editor, the schedules and the webhooks.
  - `runners`: n8n's task runner, where the code in Code nodes runs. It doesn't get the encryption key or the database password.
- **One Managed Postgres cluster** on the Developer plan.
- **Two generated secrets:** `N8N_ENCRYPTION_KEY`, which encrypts the credentials you save in n8n, and `N8N_RUNNERS_AUTH_TOKEN`, which the runner uses to connect to n8n.
- **One empty secret:** `N8N_SMTP_PASS`, for the password of your SMTP server.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create the owner account. Until you do, anyone who opens the URL can.
2. Save a copy of the encryption key: `fly ssh console -a <app> -C "printenv N8N_ENCRYPTION_KEY"`
3. Build a workflow. Its webhook URL already uses the app's address.

## Set up email

With an SMTP server, n8n sends password resets and invites.

1. Add your server's settings to `[env]` in `fly.toml`. If you launched from the dashboard, run `fly config save -a <app>` in an empty folder to get the file.

   ```toml
   N8N_SMTP_HOST = "smtp.example.com"
   N8N_SMTP_USER = "<user>"
   N8N_SMTP_SENDER = "n8n <n8n@example.com>"
   ```

   n8n uses port 465 with SSL. For port 587, also add `N8N_SMTP_PORT = "587"` and `N8N_SMTP_SSL = "false"`.
2. Set the password: `fly secrets set --stage N8N_SMTP_PASS=<password> -a <app>`
3. Run `fly deploy`.

**Any other secret needs one more edit.** A container gets only the secrets it lists, so also add the secret's name to the `secrets` of the `n8n` container, in `containers.json`, or on the `machine_config` line of `fly.toml` after a dashboard launch.

## Move an older install to the runner

An install whose `fly.toml` has no `machine_config` line runs Code nodes inside n8n. It keeps working. To move it over:

1. Back up the database: `fly mpg backup create <cluster id>`.
2. Get the app's `fly.toml`. If you launched from the dashboard, run `fly config save -a <app>` in an empty folder.
3. Copy this folder's [`containers.json`](containers.json) next to `fly.toml`. Run `fly secrets list -a <app>`, and add each secret you set yourself to the `n8n` container's `secrets`. n8n stops getting any secret you leave out.
4. In `fly.toml`, add these lines above the first `[section]`:

   ```toml
   container = "n8n"
   machine_config = "containers.json"
   swap_size_mb = 512
   ```

   Add these to `[env]`:

   ```toml
   N8N_RUNNERS_MODE = "external"
   N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT = "0"
   ```

   Then replace the `image` line with the one in this folder's [`fly.toml`](fly.toml).
5. Create the runner's token: `fly secrets set --stage N8N_RUNNERS_AUTH_TOKEN=$(openssl rand -hex 32) -a <app>`. If the app has no `N8N_SMTP_PASS`, create an empty one: `fly secrets set --stage N8N_SMTP_PASS= -a <app>`. Without both, the deploy fails and the old version keeps running.
6. Run `fly deploy`.

## Known limits

- **Never change `N8N_ENCRYPTION_KEY`.** n8n can't read its saved credentials without it.
- **One Machine only.** A second n8n needs an Enterprise license. Queue mode, with separate workers, isn't in this template.
- **1 GB is the smallest size.** With 512 MB, n8n runs out of memory and restarts in a loop.
- **Postgres can fill up.** The Developer plan holds up to 5 GB, and files from workflows count. A full disk takes the database down.
- **Running Code nodes share 256 MB of memory.** When they need more, they fail and n8n stays up. For more, raise `memory` in `fly.toml` and `--max-old-space-size` in `containers.json` together.
- **The first Code node after a start waits about 10 seconds** for the runner. Later ones don't.
- **Python Code nodes are slow on this size.** Each run takes about 10 times the CPU of a JavaScript one. For more than an occasional run, use a bigger CPU.
- **Python Code nodes can't import modules,** not even `json`. The runner's image allows none.
- **An upgrade changes the database.** Back up first: `fly mpg backup create <cluster id>`.
- **No email.** n8n gives you invite links to send yourself, and nobody can reset a forgotten password until you [set up email](#set-up-email).
- **Some requests are limited per visitor address,** such as 20 password resets in 5 minutes. `N8N_PROXY_HOPS = "2"` in `fly.toml` makes n8n count each visitor's own address.
- Not tested: a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** move both images to the same version, each with its own `@sha256` digest: n8n on the `image` line in `fly.toml`, and the runner in `containers.json`, or on the `machine_config` line after a dashboard launch. Then run `fly deploy`. A new tag with the old digest deploys the old version. n8n changes its database when the new version starts, and the old image doesn't undo that, so read the release notes first.
- **Keep the encryption key:** `fly ssh console -C "printenv N8N_ENCRYPTION_KEY"`. A restored database can't decrypt its credentials without it.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **`JavaScript heap out of memory` in the logs.** After `[runner:js]`, a Code node went over its limit. Otherwise, the Machine has less than 1 GB.
- **`fly deploy` ends with `machine remains on previous version`.** `containers.json` lists a secret that the app doesn't have, such as `N8N_RUNNERS_AUTH_TOKEN`. Set it with `fly secrets set --stage`, and deploy again.
- **Webhook URLs show the wrong address.** `N8N_EDITOR_BASE_URL` and `N8N_WEBHOOK_URL` in `fly.toml` must hold the app's public URL. For a custom domain, run `fly certs add <domain>`, change both, and deploy.
- **Saved credentials don't decrypt.** `N8N_ENCRYPTION_KEY` changed or was never set.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 41 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 2 min 57 s |
| Dec 17, 2026 | v0.5.36 | `iad` | 2 min 44 s |
| Dec 15, 2026 | v0.5.34 | `sjc` | 3 min 14 s |

JavaScript and Python Code nodes ran in the `runners` container. The owner account, the workflows and a saved credential survived a restart, a redeploy and the move from the older setup. 10 callers at once on a JavaScript webhook for 45 seconds gave no errors, with about 200 MB free.

On Dec 25, a new launch in `iad` was healthy in 2 min 23 s. A JavaScript Code node that kept the CPU busy for 6 seconds did its work in `runners`, not in `n8n`, and a Python one ran there too.

On Dec 24, one address asked for password resets until it was refused. Another address was still answered, and a faked address header didn't get around the limit.

On Dec 25, n8n signed in to a test mail server with the password from `fly secrets set`, and sent a password reset.

The logo is [`favicon.svg`](https://github.com/n8n-io/n8n/blob/ce207cc39159a1cc78720759dd7f7f4807ba9a1c/packages/%40n8n/backend-docs-site/public/favicon.svg) from the n8n repo.
