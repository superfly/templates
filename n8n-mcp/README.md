# n8n-MCP

[n8n-MCP](https://www.n8n-mcp.com) is an MCP server that gives AI assistants, such as Claude, Cursor and ChatGPT, the documentation for every n8n node and tools to check workflows. With your n8n's address and API key, the assistant can also create, change and run workflows in it. This template runs the official image, version 2.108.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next request.
- **No volume.** The node documentation is in the image.
- **One generated secret:** `AUTH_TOKEN`, which every AI assistant sends to use the server.

It asks for your n8n's address and API key. Both are optional.

## Monthly cost

At most $2.19 in Ashburn (`iad`), for the Machine if it never stops. A Machine that is stopped costs nothing for its CPU and memory, so light use costs less.

## First sign-in

1. Save the access token from the deploy.
2. Add the server to your AI assistant. The address is `https://<app>.fly.dev/mcp`, and the assistant sends the header `Authorization: Bearer <token>`. In Claude Code:

   ```
   claude mcp add --transport http n8n-mcp https://<app>.fly.dev/mcp --header "Authorization: Bearer <token>"
   ```

3. Ask the assistant something like "Which n8n node posts to Slack?" With an n8n API key, ask it to build a workflow.

## Known limits

- **Without an n8n API key, it only documents and checks.** The 7 tools search nodes, show their settings, and validate workflows and templates. With a key, it adds the tools that change your n8n.
- **The API key can change everything in your n8n.** Anyone with the access token can use it. Keep the token as safe as the key.
- **Workflow backups don't last.** Before each change, n8n-MCP keeps a copy of the workflow on the Machine's own disk, which a restart or a deploy empties. n8n keeps its own history of each workflow.
- **Failed requests lock out an address.** After 20 failed requests from one address in 15 minutes, n8n-MCP refuses that address until the 15 minutes end.
- **Usage data is off.** By default, n8n-MCP sends its author usage data, with the workflows it builds or checks, after it removes keys and addresses ([what it collects](https://github.com/czlonkowski/n8n-mcp/blob/main/PRIVACY.md)). This template sets `N8N_MCP_TELEMETRY_DISABLED = "true"`, which stops that.
- **256 MB is the size.** One session with 10 tool calls at once for a minute (1,905 calls) had no errors, with 80 MB free. It is the smallest size.
- **The first request after a stop takes a few seconds,** while the Machine starts. An assistant that keeps a session open reconnects.
- Not tested: a real n8n API key, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. A new version also brings the documentation for newer n8n nodes.
- **Nothing to back up.** The server keeps no data. Your workflows are in n8n.
- **Add or change the n8n key:** `fly secrets set N8N_API_URL=https://<your n8n> N8N_API_KEY=<key> -a <app>`, then reconnect your assistant.
- **Replace the access token:** `fly secrets set AUTH_TOKEN=$(openssl rand -hex 32) -a <app>`, then update each assistant.
- **Read-only setup:** set `DISABLED_TOOLS` under `[env]` in `fly.toml` to the list in [n8n-MCP's README](https://github.com/czlonkowski/n8n-mcp#read-only-deployment), then run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `BASE_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **Every request gets "Too many authentication attempts".** More than 20 requests from one address failed in 15 minutes. Wait, then check the token. If every user gets it at once, `TRUST_PROXY` isn't `"2"`.
- **The assistant gets a 401.** The header is missing or the token is wrong. Read the token with `fly ssh console -a <app> -C "printenv AUTH_TOKEN"`.
- **The n8n tools fail.** `N8N_API_URL` must be n8n's base address, without `/api/v1`. Change it with `fly secrets set N8N_API_URL=… -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 29 s |
| Dec 24, 2026 | v0.5.38 | `iad` | 31 s |

An MCP client with the token from the launch listed the tools and searched the nodes, and a missing or wrong token got 401. The same worked after a restart and a redeploy. `TRUST_PROXY` was `"1"` at the launch and `"2"` from the redeploy on. On Dec 24, n8n-MCP reported its telemetry as off.

The logo is [`logo_mcp.png`](https://www.n8n-mcp.com/logo_mcp.png) from the n8n-MCP website, made smaller. The repo has no logo.
