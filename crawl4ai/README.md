# Crawl4AI

[Crawl4AI](https://docs.crawl4ai.com) is a web crawler with an HTTP API. You send it a URL, it opens the page in Chromium, and it answers with clean Markdown, a screenshot, a PDF or structured data. This template runs the official image, version 0.9.7.

## What it creates

- **One Machine:** `shared-cpu-2x` with 4 GB, always on, with **no public address**. Your other apps call it on the private network, and you reach it through `fly proxy`.
- **One secret,** `CRAWL4AI_API_TOKEN`, generated at launch. Every crawl request needs it.
- **No volume.** Crawl4AI keeps job results, screenshots and PDFs for an hour, and a restart clears them.

## Monthly cost

About $25.39 in Ashburn (`iad`): $13.39 for the Machine with 2 GB and $12 for 2 GB more. A model provider bills you separately, if you add a key.

## First sign-in

Crawl4AI has no accounts. The token is the sign-in.

1. Save the token when the launch shows it. To read it later, run `fly ssh console -a <app> -C "printenv CRAWL4AI_API_TOKEN"`.
2. Run `fly proxy 11235 -a <app>` and leave it running.
3. In a second terminal, turn a page into Markdown:

   ```
   curl http://localhost:11235/md -H 'Authorization: Bearer <token>' -H 'Content-Type: application/json' -d '{"url": "https://example.com"}'
   ```

4. Or open `http://localhost:11235/playground`, enter the token and build a request there.

**From another app** in the same Fly.io organization, call `http://<app>.internal:11235` with the same `Authorization` header. Keep the token in that app as a secret.

**From an AI assistant,** use the MCP server at `http://localhost:11235/mcp/sse` while `fly proxy` runs. It asks for the same header.

## Known limits

- **No public address, on purpose.** Anyone with the token can make this Machine open any public web page. `/health`, the playground and the dashboard page load without a token, but only inside your organization.
- **Private addresses are refused.** Crawl4AI answers "URL blocked" for `.internal` names and other private addresses. The test tried two.
- **Some features start off.** Deep crawling, running your own JavaScript and hooks are off by default. `CRAWL4AI_ALLOW_DEEP_CRAWL`, `CRAWL4AI_EXECUTE_JS_ENABLED` and `CRAWL4AI_HOOKS_ENABLED` turn them on. Read [the security notes](https://docs.crawl4ai.com/core/self-hosting/) first.
- **Model features need your key.** For OpenAI, run `fly secrets set OPENAI_API_KEY=<key> -a <app>`. For Anthropic, run `fly secrets set ANTHROPIC_API_KEY=<key> LLM_PROVIDER=anthropic/claude-sonnet-5-6 -a <app>`: without `LLM_PROVIDER`, Crawl4AI asks OpenAI. Markdown, screenshots and PDFs need no key.
- **4 GB is the size.** Ten clients that asked for long Wikipedia pages at once had no errors and left 2.9 GB free. At 2 GB, two of 37 requests timed out.
- **Some sites block cloud servers.** Crawl4AI crawls from the Machine's address. Follow each site's terms and `robots.txt`.
- **Credit Crawl4AI in what you publish.** Its [license](https://github.com/unclecode/crawl4ai/blob/v0.9.7/LICENSE) requires this sentence where people can find it, such as an "About" page or a README:

  ```text
  This product includes software developed by UncleCode (https://x.com/unclecode) as part of the Crawl4AI project (https://github.com/unclecode/crawl4ai).
  ```

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/unclecode/crawl4ai/releases) first: 0.9.0 changed several endpoints.
- **Back up:** there is no data to back up. Keep `fly.toml` and the token.
- **Change the token:** run `fly secrets set CRAWL4AI_API_TOKEN=<new token> -a <app>`, then change it in every app that calls Crawl4AI.

## Troubleshooting

- **401 on every request.** The header must be `Authorization: Bearer <token>`.
- **A model request gives an empty page or a 500 error.** Read the reason in `fly logs -a <app>`. A refused model key gives no other message.
- **Another app can't connect.** Use `http://`, port 11235 and the `.internal` name. Both apps must be in the same organization.
- **`fly proxy` says the port is in use.** Use `fly proxy 21235:11235 -a <app>` and port 21235.
- **Don't unset the token.** Without it, Crawl4AI listens only inside its own Machine and nothing else can reach it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 90 s |
| Dec 25, 2026 | v0.5.42 | `iad` | 100 s |

Requests with no token and with a wrong token got 401. With the token, pages came back as Markdown, a screenshot came back as a PNG, and a two-page crawl succeeded, through `fly proxy`. A second Machine reached it at its `.internal` address. Crawls worked again after a restart and after a redeploy. The app's `.fly.dev` name had no address. With the Anthropic command above and a made-up key, the model request reached Anthropic, which refused the key. A real model's answer was not tested.

The logo is the [icon from crawl4ai.com](https://crawl4ai.com/assets/logo.72d11d7b.svg), the project's own site.
