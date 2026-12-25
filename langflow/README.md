# Langflow

[Langflow](https://www.langflow.org) is a visual editor for AI agents and workflows. You connect models, prompts, tools and data sources on a canvas, test the flow in a chat, and call it from your own code through its API or as an MCP server. This template runs the official image, version 1.14.1.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts again on the next visit or API call.
- **One volume:** 1 GB at `/app/langflow`, for the SQLite database with your flows, users and saved API keys. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A generated secret:** `LANGFLOW_SECRET_KEY`, which encrypts the API keys you save in Langflow.

It asks for the admin username and password. Automatic sign-in is off, new accounts need the admin's approval, and the API accepts calls only from the app's own address in a browser (`LANGFLOW_CORS_ORIGINS`).

## Monthly cost

At most $13.54 in Ashburn (`iad`): $13.39 for the Machine if it never stops, and $0.15 for the volume. A Machine that is stopped costs nothing for its CPU and memory, so light use costs less. Your model provider bills its own usage.

## First sign-in

1. Open the app's URL. Langflow takes about a minute to start after a deploy or a stop.
2. Sign in with the admin username and password from the deploy.
3. Open **Settings** > **Global Variables** and add your model's API key.
4. Start a flow from a template, or from a blank canvas.

## Known limits

- **A stopped Machine takes about a minute to answer.** The first visit or API call after a stop waits while Langflow starts. For flows that other apps call often, set `min_machines_running = 1` and `auto_stop_machines = "off"` in `fly.toml`.
- **`shared-cpu-1x` is too slow.** With 2 GB it took more than 5 minutes to start, so the health check failed. At 2 GB Langflow uses about 1.5 GB when idle, so 1 GB is too small.
- **One Machine only.** The data is on one volume.
- Not tested: running a flow with a real model, the MCP server, other users, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Langflow takes about a minute to start again.
- **Back up:** copy `/app/langflow` off with `fly ssh sftp get -R /app/langflow` when nobody is using the app. It holds the database with your flows, users and saved keys. The Machine must be running, so open the app first. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Keep the secret key with the backup:** `fly ssh console -a <app> -C "printenv LANGFLOW_SECRET_KEY"`. Without it, a restored database can't read the API keys saved in Langflow.
- **Keep it always on:** set `min_machines_running = 1` and `auto_stop_machines = "off"` in `fly.toml` and run `fly deploy`. Do this when other apps call your flows often.
- **Reach other apps on your private network:** Langflow blocks private addresses at first. Add `LANGFLOW_SSRF_ALLOWED_HOSTS = "fdaa::/16"` under `[env]` in `fly.toml` and run `fly deploy`. Everyone who can edit a flow can then reach your organization's private apps, so name single hosts if you share Langflow.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then add the new address to `LANGFLOW_CORS_ORIGINS` and deploy.

## Troubleshooting

- **The health check fails after you change the size.** Langflow needs `shared-cpu-2x` and 2 GB. Check with `fly scale show -a <app>`.
- **A script on another site can't call the API from a browser.** Add that site's address to `LANGFLOW_CORS_ORIGINS` under `[env]` in `fly.toml`, separated by a comma, and run `fly deploy`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 2 min 7 s |

The admin from the launch signed in, a wrong password was refused, the API without a token answered 403, and automatic sign-in answered 403. A flow survived a restart and a redeploy. At 2 GB on `shared-cpu-2x`, 10 users at once listed flows for 60 s (1,441 requests) and 5 at once loaded the editor's component list 50 times, with no failures and about 470 MB free. `LANGFLOW_CORS_ORIGINS` was added in the redeploy: a browser preflight from the app's address was allowed, and one from another site got no CORS header.

The logo is [`docs/static/img/langflow-icon-black-transparent.svg`](https://github.com/langflow-ai/langflow/blob/0557add260c75c95c4b89b17ae367b56eb24bbf2/docs/static/img/langflow-icon-black-transparent.svg) from the Langflow repo.
