# Atomic

[Atomic](https://atomicapp.ai) is a personal knowledge base. You write notes in Markdown, which Atomic calls atoms, and it embeds, tags and links them by meaning. It can write wiki articles with citations from your notes, answer questions about them in a chat, lay them out on a canvas, and give Claude and other AI tools access through its MCP server. This template runs Atomic's all-in-one image, version 1.46.0: the server, the web app and nginx in one container.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It suspends when nobody uses it and wakes on the next request.
- **One 1 GB volume** at `/data`. It holds Atomic's SQLite databases: your notes, your settings, your API tokens and the AI provider key that you add.
- **One secret,** `ATOMIC_SETUP_TOKEN`, generated at launch. Atomic asks for it once, to make you the owner.

Destroying the app deletes the volume with it.

## Monthly cost

At most $3.84 in Ashburn (`iad`), if the Machine never suspends: $3.69 for the Machine and $0.15 for the volume. While it is suspended, you pay only for the volume and for the Machine's own disk, less than $0.20 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Your AI provider bills you for the models you use. Outbound data is extra.

## First sign-in

1. Copy the setup token from the launch page.
2. Open the app, paste the token into **Setup Token**, and choose **Get Started**.
3. Save the API token that Atomic shows. It signs you in on other browsers and devices. It also connects the browser extension and MCP clients. Atomic shows it only once.
4. Connect an AI provider. **Sign in with OpenRouter** is quickest. You can also paste a key from [openrouter.ai/keys](https://openrouter.ai/keys), or choose **Ollama** or **OpenAI Compatible** and give your own server's address. The setup doesn't go on until a provider works.
5. The other steps, tag categories, integrations and a tutorial, are optional.

## AI providers

Atomic uses the provider for embeddings, search by meaning, tags, wiki articles, chat and reports. It keeps the provider's key in its own database on the volume, not in a Fly.io secret. Change the provider and its models in **Settings**.

- **OpenRouter:** one key for every model. The setup preselects `openai/text-embedding-3-small` for embeddings, `openai/gpt-4o-mini` for tags, and `anthropic/claude-sonnet-5` for wiki articles, chat and reports. Claude Sonnet costs the most of the three. You can change each one. OpenRouter bills by use.
- **OpenAI Compatible:** OpenAI itself, or any service with the same API, such as Together or Groq. Give the base URL, the key, a model for embeddings and that model's dimension, and a model for text.
- **Ollama:** your own Ollama server. The Machine must be able to reach it, such as another Fly.io app in your organization.

## Known limits

- **The web app needs an AI provider.** The deploy and the claim work without one. The setup then stops at the provider step. The API still works with your API token. It keeps notes, and the search box finds them by their words. Search by meaning, tags, wiki articles and chat need a provider.
- **An open Atomic tab keeps the Machine awake.** The web app holds a connection open. The Machine suspends about a minute after the last tab closes.
- **A suspended Machine runs no schedules.** Scheduled reports, such as Atomic's default Daily Briefing, and RSS feed syncs run only while the Machine is awake. To run them on time, keep it on (see below).
- **512 MB leaves room to grow.** In the test, 256 MB also held 10 searches at a time over 200 notes with 112 MB free. That test had no AI provider. Atomic's SQLite caches grow with the knowledge base. The provider's work runs in the same process.
- **One Machine.** The databases are SQLite files on one volume. A second Machine would start with its own empty copy.
- Not tested: a real AI provider, Sign in with OpenRouter, the browser extension, the iOS app, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot the volume before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Your notes and tokens stay.
- **Back up:** the volume has daily snapshots, kept 5 days. **Settings** can also export a knowledge base as Markdown files.
- **A lost API token:** open the app first to wake the Machine. Then make a new token on it with `fly ssh console -a <app> -C "atomic-server --data-dir /data token create --name recovery"`. Sign in with the new token and revoke the lost one in **Settings**.
- **The upload limit:** the template adds `/etc/nginx/conf.d/body-size.conf`. It raises nginx's request limit from 1 MB to 2 MB. The server's own limit is also 2 MB. The Obsidian plugin sends new notes in batches of up to 1.5 MB. Upstream may set the limit itself in a later version. After a version bump, check that the app still starts with this file.
- **Your own domain:** add it with `fly certs add <domain> -a <app>`, then set `PUBLIC_URL = "https://<domain>"` under `[env]` in `fly.toml` and run `fly deploy`. Atomic uses that address for MCP sign-in. Without it, Atomic uses `https://<app>.fly.dev`.
- **Keep it on:** set `auto_stop_machines = "off"` and `min_machines_running = 1` in `fly.toml` and deploy. Scheduled reports and feeds then run on time, and the Machine is billed all month.

## Troubleshooting

- **The setup page says "Invalid setup token".** Open the app first to wake the Machine. Then copy the token again with `fly ssh console -a <app> -C "printenv ATOMIC_SETUP_TOKEN"`.
- **The setup page says "This server needs ATOMIC_SETUP_TOKEN before it can be claimed".** The secret is missing. Set one with `fly secrets set ATOMIC_SETUP_TOKEN=$(openssl rand -hex 32) -a <app>`. Then copy it with the command above.
- **A new browser shows "Connect to Atomic Server".** The instance is already claimed. Paste the API token that you saved at the first sign-in, or make a new one as shown above.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 31, 2026 | v0.5.44 | `iad` | 32 s, 5 s of it to create |

The setup token claimed the instance in the web app. A second claim was refused. With no AI provider, a note made through the API was found by the search box after a restart (healthy in 11 s), a redeploy (23 s), and a suspend and wake (the first request took 0.8 s). The Machine suspended by itself about a minute after the last browser tab closed. The next request woke it in 1 s. A token made with the recovery command signed in, and the app kept writing after it. Under 10 searches at a time for a minute, no request failed and every check passed.

A second run on the same day tested the upload limit on a claimed instance. Without `body-size.conf`, nginx refused a 1.4 MB batch to `/api/atoms/bulk` with 413. With the file, a 0.9 MB and a 1.4 MB batch were both saved. `nginx -T` on the Machine listed the file. The notes stayed through two redeploys (22 s each), a restart (healthy in 9 s), and a suspend and wake (0.8 s). That run was also healthy 32 s after the first command.

The logo is [`crates/atomic-cloud/frontend/public/logo-mark.svg`](https://github.com/kenforthewin/atomic/blob/c39c73504fff47ffe46bea680668b183e4c428f8/crates/atomic-cloud/frontend/public/logo-mark.svg) from the Atomic repo.
