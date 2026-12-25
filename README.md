# Fly.io app templates

Each folder here is a template: an open-source app, set up to run on Fly.io with its database, secrets and storage. A template is a folder. `fly-template.toml` and `README.md` are always in it, `about.md` is optional for now, and the other files come only with their target:

- `fly-template.toml`, what happens once, at the first launch: the services to create, the values to generate, what to ask the user, and what to tell the user at the end. [FORMAT.md](FORMAT.md) is its spec.
- `README.md`, with what the template creates, its cost, the first sign-in, its limits and its last test.
- `about.md`, if the template has one: the page's copy for someone deciding whether to run the app.
- `fly.toml`, with a Machine target: the app's ordinary configuration: image, size, ports, health check.
- `sprite/setup.sh`, with a Sprite target: the script that installs the app on a Sprite.

A Sprite-only template has no `fly.toml`.

## The templates

| Template | What it is | Target | Per month | Last tested |
|---|---|---|---|---|
| [Uptime Kuma](uptime-kuma) | Watches websites and services, and alerts when one goes down | Machine | $3.84 | Dec 17, 2026 |
| [Kener](kener) | A status page with its own uptime checks and incidents | Machine | $13.84 | Dec 24, 2026 |
| [Hermes Agent](hermes-agent) | An AI agent with memory that answers in chat apps, with a private dashboard | Machine | $13.54 | Dec 24, 2026 |
| [Open WebUI](open-webui) | A chat site for any AI model | Machine (recommended) or Sprite | $6.85 | Dec 24, 2026 |
| [n8n](n8n) | Workflow automation between apps, with a visual editor | Machine | $10.70 | Dec 17, 2026 |
| [Ghost](ghost) | Blogs and newsletters, with its own MySQL | Machine | $4.14 | Dec 17, 2026 |
| [Metabase](metabase) | Questions and dashboards on your own data | Machine | $17.39 | Dec 17, 2026 |
| [Umami](umami) | Web analytics without cookies | Machine | $7.69 | Dec 17, 2026 |
| [Outline](outline) | A team wiki with live editing | Machine | $17.69 | Dec 17, 2026 |
| [Chatwoot](chatwoot) | A support inbox with live chat, as a web and a worker Machine | Machine | $27.40 | Dec 24, 2026 |
| [Libredesk](libredesk) | A small help desk for email and live chat | Machine | $6.19 plus Redis use | Dec 17, 2026 |
| [pg_pinecone](pg-pinecone) | Postgres with Pinecone's vector search, reached through a tunnel | Machine | $4.14 | Dec 17, 2026 |
| [Browserless](browserless) | Headless Chrome behind an API, for screenshots, PDFs and Playwright | Machine | at most $25.39 | Dec 24, 2026 |
| [OpenClaw](openclaw) | A personal AI agent for your chat apps, with a private web page | Machine | $13.54 | Dec 24, 2026 |
| [Agent Zero](agent-zero) | An AI agent with a Linux desktop, a browser and a terminal of its own | Sprite | about 3 cents an hour awake | Dec 24, 2026 |

Prices are for Ashburn (`iad`), always on, without outbound data or the AI provider's own bill. "Last tested" is the last real deploy. A template that changed after it says so in its README.

## Deploy one today

Nothing reads `fly-template.toml` yet, so a template is deployed by hand: [CONTRIBUTING.md](CONTRIBUTING.md#test-it-by-hand) maps each field to the flyctl commands that do the same.

## Where this is going

- A deploy page on the Fly.io dashboard for each template, at `/templates/<name>`.
- CI that deploys every template on each change and on a schedule, and checks each `fly-template.toml` against this spec.

## Add a template

Read [CONTRIBUTING.md](CONTRIBUTING.md): how to choose an app, write its folder, test it (yourself or with a coding agent) and open the pull request.
