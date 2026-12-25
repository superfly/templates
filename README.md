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
| [n8n](n8n) | Workflow automation between apps, with a visual editor | Machine | $10.70 | Dec 24, 2026 |
| [Ghost](ghost) | Blogs and newsletters, with its own MySQL | Machine | $4.14 | Dec 17, 2026 |
| [Metabase](metabase) | Questions and dashboards on your own data | Machine | $17.39 | Dec 17, 2026 |
| [Umami](umami) | Web analytics without cookies | Machine | $7.69 | Dec 17, 2026 |
| [Outline](outline) | A team wiki with live editing | Machine | $17.69 | Dec 24, 2026 |
| [Chatwoot](chatwoot) | A support inbox with live chat, as a web and a worker Machine | Machine | $27.40 | Dec 24, 2026 |
| [Libredesk](libredesk) | A small help desk for email and live chat | Machine | $6.19 plus Redis use | Dec 17, 2026 |
| [pg_pinecone](pg-pinecone) | Postgres with Pinecone's vector search, reached through a tunnel | Machine | $4.14 | Dec 17, 2026 |
| [Browserless](browserless) | Headless Chrome behind an API, for screenshots, PDFs and Playwright | Machine | at most $25.39 | Dec 24, 2026 |
| [OpenClaw](openclaw) | A personal AI agent for your chat apps, with a private web page | Machine | $13.54 | Dec 24, 2026 |
| [Beszel](beszel) | Watches the CPU, memory, disk and containers of your servers | Machine | $2.34 | Dec 17, 2026 |
| [CTFd](ctfd) | A capture the flag contest with challenges and a live scoreboard | Machine | $3.84 | Dec 17, 2026 |
| [Memos](memos) | Quick notes and a journal on a timeline you own | Machine (recommended) or Sprite | $2.34 | Dec 17, 2026 |
| [CyberChef](cyberchef) | Encodes, decodes, encrypts and analyzes data in your browser | Machine | $2.19 | Dec 17, 2026 |
| [Cloudreve](cloudreve) | A cloud drive to upload, preview and share files | Machine | $4.44 | Dec 17, 2026 |
| [Semaphore UI](semaphore) | Runs Ansible, Terraform and OpenTofu jobs from a web page, on a schedule | Machine | $3.84 | Dec 17, 2026 |
| [Grafana](grafana) | Dashboards and alerts for metrics, logs and databases | Machine | $3.84 | Dec 24, 2026 |
| [Mailpit](mailpit) | Catches the email your apps send while you test them | Machine | $2.34 | Dec 24, 2026 |
| [DokuWiki](dokuwiki) | A simple wiki that keeps its pages in plain files | Machine | $2.34 | Dec 17, 2026 |
| [DocuSeal](docuseal) | Send documents for signature and fill PDF forms online | Machine | $3.84 | Dec 17, 2026 |
| [Wakapi](wakapi) | Tracks your coding time from WakaTime's editor plugins | Machine | $3.84 | Dec 17, 2026 |
| [Gatus](gatus) | A status page that checks your sites on a schedule and alerts when one fails | Machine | $2.34 | Dec 17, 2026 |
| [linkding](linkding) | Bookmarks with tags, notes and search | Machine | $3.84 | Dec 17, 2026 |
| [PsiTransfer](psitransfer) | Sends big files by link, with uploads behind a password | Machine | $2.64 | Dec 24, 2026 |
| [2FAuth](2fauth) | Two-factor codes for all your accounts, in a site of your own | Machine | $2.34 | Dec 24, 2026 |
| [Kutt](kutt) | Short links on your own address, with a count of visits | Machine | $3.84 | Dec 24, 2026 |
| [Mealie](mealie) | Recipes, meal plans and shopping lists for a household | Machine | $3.84 | Dec 17, 2026 |
| [Trilium Notes](trilium) | A personal knowledge base of linked notes in a tree | Machine (recommended) or Sprite | $3.84 | Dec 17, 2026 |
| [Pocket ID](pocket-id) | Passkey sign-in for your self-hosted apps, through OpenID Connect | Machine | $2.34 | Dec 24, 2026 |
| [Bugsink](bugsink) | Error tracking for apps that use a Sentry SDK | Machine | $3.84 | Dec 17, 2026 |
| [draw.io](drawio) | Draws flowcharts, network diagrams and wireframes in your browser | Machine | $2.19 | Dec 24, 2026 |
| [Audiobookshelf](audiobookshelf) | Streams your audiobooks and podcasts to a browser or its phone apps | Machine | $5.19 | Dec 17, 2026 |
| [NextChat](nextchat) | A light chat site for OpenAI models, behind an access code | Machine | $2.19 | Dec 17, 2026 |
| [Glance](glance) | A start page with your feeds, videos, weather and releases | Machine | $2.19 | Dec 17, 2026 |
| [RSSHub](rsshub) | RSS feeds for sites and accounts that have none | Machine | $3.69 | Dec 24, 2026 |
| [Minecraft server](minecraft) | A Minecraft Java world for you and the friends you add | Machine | $15.54 | Dec 24, 2026 |
| [Actual Budget](actual) | Envelope budgeting that syncs across your devices | Machine (recommended) or Sprite | $2.34 | Dec 17, 2026 |
| [Etherpad](etherpad) | Documents that several people write at once | Machine | $3.84 | Dec 24, 2026 |
| [SiYuan](siyuan) | Notes built from blocks that you can link, embed and query | Machine | $3.84 | Dec 24, 2026 |
| [LibreSpeed](librespeed) | Tests the speed between your browser and your own server | Machine | $2.19 | Dec 17, 2026 |
| [Syncthing](syncthing) | An always-on peer that keeps your devices' folders in sync | Machine | $4.94 | Dec 17, 2026 |
| [PrivateBin](privatebin) | Shares text and code that the server can't read, with an expiry | Machine | $2.34 | Dec 17, 2026 |
| [HedgeDoc](hedgedoc) | Markdown notes that several people write at once | Machine | $3.84 | Dec 17, 2026 |
| [Vikunja](vikunja) | Tasks and projects in lists, boards, tables and a Gantt chart | Machine | $2.34 | Dec 24, 2026 |
| [n8n-MCP](n8n-mcp) | An MCP server that lets AI assistants build and fix n8n workflows | Machine | $2.19 | Dec 24, 2026 |
| [PairDrop](pairdrop) | Sends files between your devices from the browser, like AirDrop | Machine | $2.19 | Dec 17, 2026 |
| [DbGate](dbgate) | A database client in the browser for Postgres, MySQL, SQLite and more | Machine | $3.84 | Dec 17, 2026 |
| [NocoDB](nocodb) | Spreadsheet-style tables, forms and views with an API | Machine | $6.85 | Dec 24, 2026 |
| [Verdaccio](verdaccio) | A private npm registry that caches packages from npmjs.com | Machine | $4.14 | Dec 17, 2026 |
| [JupyterLab](jupyterlab) | Python notebooks in the browser, with pandas and Matplotlib | Sprite (recommended) or Machine | about 3 cents an hour awake | Dec 17, 2026 |
| [FreshRSS](freshrss) | A feed reader for websites, blogs and podcasts | Machine | $2.34 | Dec 24, 2026 |
| [Tuwunel](tuwunel) | A Matrix chat server for Element and other Matrix apps | Machine | $4.44 | Dec 24, 2026 |
| [Big-AGI](big-agi) | Chats with many AI models side by side, with your own API keys | Machine | $3.69 | Dec 17, 2026 |
| [Stirling PDF](stirling-pdf) | A private PDF toolbox: merge, split, compress, sign and convert | Machine | $6.70 | Dec 17, 2026 |
| [Label Studio](label-studio) | Labels text, images, audio and video for AI training and tests | Machine | $3.84 | Dec 17, 2026 |
| [ConvertX](convertx) | Converts files between more than 1,000 formats in the browser | Machine | $4.14 | Dec 17, 2026 |
| [Healthchecks](healthchecks) | Alerts when cron jobs and scheduled tasks stop running | Machine | $3.84 | Dec 24, 2026 |
| [Vaultwarden](vaultwarden) | A password manager server for the Bitwarden apps | Machine | $2.34 | Dec 24, 2026 |
| [Navidrome](navidrome) | Streams your own music to a browser or any Subsonic app | Machine | $3.69 | Dec 24, 2026 |
| [OpenObserve](openobserve) | Logs, metrics and traces with SQL search and dashboards | Machine | $7.15 | Dec 24, 2026 |
| [PhotoPrism](photoprism) | A photo library with AI that tags faces, places and things | Machine | $14.20 | Dec 24, 2026 |
| [Arize Phoenix](arize-phoenix) | Traces, evaluates and debugs your LLM apps and agents | Machine | $6.85 | Dec 24, 2026 |
| [LibreTranslate](libretranslate) | Your own translation API and web page, with no outside service | Machine | $13.84 | Dec 17, 2026 |
| [AnythingLLM](anythingllm) | Chat with your documents using any AI model | Sprite | a few cents an hour awake | Dec 18, 2026 |
| [Docling Serve](docling-serve) | An API that turns PDFs and Office files into Markdown and JSON for AI apps | Machine | $26.79 | Dec 17, 2026 |
| [Langflow](langflow) | Build AI agents and workflows with a visual editor | Machine | $13.54 | Dec 17, 2026 |
| [llama.cpp](llama-cpp) | Run an open model on CPU, with a chat page and an OpenAI-style API | Machine (recommended) or Sprite | $28.29 | Dec 17, 2026 |
| [MLflow](mlflow) | Experiment tracking and a model registry, with sign-in | Machine | $6.85 | Dec 18, 2026 |
| [code-server](code-server) | VS Code in your browser | Sprite (recommended) or Machine | about 3 cents an hour awake | Dec 18, 2026 |
| [LiteLLM](litellm) | One OpenAI-style API in front of your model providers | Machine | $12.70 | Dec 18, 2026 |
| [GoatCounter](goatcounter) | Web analytics without cookies or tracking | Machine | $2.34 | Dec 18, 2026 |
| [Docker Registry](registry) | A private registry for your container images | Machine | $2.94 | Dec 24, 2026 |
| [Ollama](ollama) | Open AI models on a private API | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [Directus](directus) | A headless CMS with an admin app and an API, on SQLite | Machine | $3.84 | Dec 24, 2026 |
| [changedetection.io](changedetection) | Watches web pages and tells you when they change | Machine | $3.84 | Dec 18, 2026 |
| [OpenCode](opencode) | An AI coding agent in your browser | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [Open Notebook](open-notebook) | Research notebooks with AI chat, search and podcasts from your sources | Sprite (recommended) or Machine | a few cents an hour awake | Dec 24, 2026 |
| [SFTPGo](sftpgo) | A file server for SFTP and the browser, with users you manage on a web page | Machine | $4.34 | Dec 24, 2026 |
| [Node-RED](node-red) | Wire together devices, APIs and online services in a visual flow editor | Machine | $3.84 | Dec 18, 2026 |
| [ntfy](ntfy) | Push notifications to your phone or browser from any script | Machine | $2.34 | Dec 24, 2026 |
| [SearXNG](searxng) | A private search engine that gathers results from many search engines, with no public address | Machine | $3.69 | Dec 24, 2026 |
| [Headscale](headscale) | Your own control server for Tailscale clients | Machine | $2.34 | Dec 24, 2026 |
| [Vane](vane) | AI answers from a web search, with sources | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [AstrBot](astrbot) | An AI chat bot for Telegram, Discord, Slack and more, run from a web dashboard | Machine | $3.84 | Dec 18, 2026 |
| [Campfire](campfire) | Group chat for a team, with rooms, direct messages and file sharing | Machine | $3.84 | Dec 17, 2026 |
| [bolt.diy](bolt-diy) | Build web apps by chatting with an AI model | Sprite | about 3 cents an hour awake | Dec 24, 2026 |
| [Apache Answer](answer) | A Q&A site for your community or team, like a small Stack Overflow | Machine | $3.84 | Dec 18, 2026 |
| [Homebox](homebox) | A home inventory of what you own, where it is and what it cost | Machine | $3.84 | Dec 18, 2026 |
| [Karakeep](karakeep) | Save links, notes and images, with full-page archives | Machine | $7.84 | Dec 18, 2026 |
| [Gitea](gitea) | Git hosting for you or your team, with issues, pull requests and CI | Machine | $3.84 | Dec 18, 2026 |
| [marimo](marimo) | Reactive Python notebooks saved as plain .py files | Sprite | a few cents an hour awake | Dec 18, 2026 |
| [Homarr](homarr) | A start page of links and widgets for the apps and services you use | Machine | $3.84 | Dec 18, 2026 |
| [Bifrost](bifrost) | One OpenAI-compatible gateway for many AI providers, with keys and budgets | Machine | $6.85 | Dec 18, 2026 |
| [Kanboard](kanboard) | A simple kanban board for projects and tasks | Machine | $2.34 | Dec 24, 2026 |
| [InvoiceShelf](invoiceshelf) | Invoices, estimates, payments and expenses for a small business | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [Gotify](gotify) | Send push notifications to your phone and browser with a simple REST call | Machine | $2.34 | Dec 18, 2026 |
| [Gotenberg](gotenberg) | An API that turns web pages, HTML and Office files into PDFs | Machine | $6.70 | Dec 18, 2026 |
| [New API](new-api) | One OpenAI-style API for many AI model providers, with keys, quotas and logs | Machine | $3.84 | Dec 18, 2026 |
| [LocalAI](localai) | Run open AI models on CPU behind an OpenAI-compatible API | Machine | $14.89 | Dec 24, 2026 |
| [Local Deep Research](local-deep-research) | An AI research assistant that searches the web and writes cited reports | Machine | $6.85 | Dec 24, 2026 |
| [OneDev](onedev) | Git server with issues, pull requests, CI/CD and packages in one app | Machine | $13.54 | Dec 18, 2026 |
| [Owncast](owncast) | Your own live video stream and chat, streamed from OBS | Machine | $6.44 | Dec 18, 2026 |
| [Factorio server](factorio) | A dedicated Factorio server for you and your friends | Machine | $15.69 | Dec 24, 2026 |
| [Presenton](presenton) | Makes slide decks from a prompt or a document with the AI model you choose | Machine | $13.54 | Dec 24, 2026 |
| [LangBot](langbot) | AI chat bots for Telegram, Discord, Slack and more, from one dashboard | Machine | $6.85 | Dec 18, 2026 |
| [Kokoro-FastAPI](kokoro-fastapi) | Turn text into natural speech with an OpenAI-style API and a web player | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [Scriberr](scriberr) | Transcribe audio and video on your own server, with speakers and summaries | Sprite | about 3 cents an hour awake | Dec 24, 2026 |
| [PDFMathTranslate](pdf2zh) | Translate PDF papers with an AI model, keeping formulas, charts and layout | Sprite | about 3 cents an hour awake | Dec 18, 2026 |
| [SillyTavern](sillytavern) | A chat app for AI characters and role-play, with the model provider you choose | Machine | $6.85 | Dec 24, 2026 |
| [Shlink](shlink) | Short links on your own domain, with visit stats and a REST API | Machine | $2.34 | Dec 18, 2026 |
| [Firefly III](firefly-iii) | Track your money: accounts, budgets, bills and reports | Machine | $3.84 | Dec 24, 2026 |
| [Devin Outposts](devin-outposts) | Runs each session of a shared Devin outpost in its own persistent Sprite | Machine | $2.19 plus Sprites and Devin use | Not deployed yet |
| [Amp Orbs on Sprites](amp-orbs-on-sprites) | Gives each Amp Orb its own persistent Linux workspace on a Sprite | Machine | $6.85 plus Sprites and Amp use | Not deployed yet |
| [T3 Code](t3code) | Claude Code, Codex and other coding agents in your browser | Sprite | about 3 cents an hour awake | Dec 24, 2026 |
| [Orca](orca) | An IDE for running coding agents side by side, in your browser | Sprite | about 3 cents an hour awake | Dec 24, 2026 |

Prices are for Ashburn (`iad`), always on, without outbound data or the AI provider's own bill. "Last tested" is the last real deploy. A template that changed after it says so in its README.

## Deploy one today

Nothing reads `fly-template.toml` yet, so a template is deployed by hand: [CONTRIBUTING.md](CONTRIBUTING.md#test-it-by-hand) maps each field to the flyctl commands that do the same.

## Where this is going

- A deploy page on the Fly.io dashboard for each template, at `/templates/<name>`.
- CI that deploys every template on each change and on a schedule, and checks each `fly-template.toml` against this spec.

## Add a template

Read [CONTRIBUTING.md](CONTRIBUTING.md): how to choose an app, write its folder, test it (yourself or with a coding agent) and open the pull request.
