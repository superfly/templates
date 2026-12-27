Give your AI apps the live web, in a form they can read. [Crawl4AI](https://docs.crawl4ai.com) is a free, open source web crawler that opens a page in a real browser and hands back clean Markdown, with scripts, menus and most of the clutter left out. It is a self-hosted alternative to Firecrawl for retrieval (RAG), research agents and data pipelines. People pick it because no one charges them for each page, and because the pages they collect stay on their own server.

This template runs Crawl4AI as a private API on Fly.io. Your other apps call it over the private network, and nobody else can.

## What you can do with Crawl4AI

- **Feed a RAG pipeline.** Send a list of URLs from your docs, help center or blog, and store the Markdown in your vector database.
- **Give an agent a web browser.** The built-in MCP server offers crawling, screenshots and PDFs as tools to assistants such as Anthropic's Claude.
- **Turn pages into records.** Describe the fields you want, such as a product name and its price, with CSS selectors or with an AI model, and get JSON back.
- **Watch pages for changes.** Crawl a competitor's pricing page every morning from your own scheduler and compare it with yesterday's text.
- **Capture what a page looked like.** One request returns a full screenshot or a PDF, for archives and reports.
- **Read pages built with JavaScript.** Crawl4AI runs Chromium, so it sees what a visitor sees and not an empty shell.

## Crawl4AI compared with other tools

### Crawl4AI vs Firecrawl

Firecrawl is the name most people know for turning websites into Markdown for AI. Its hosted service bills in credits, one for each basic page, and handles proxies and difficult sites for you. You can also run its open source version, which needs an API, workers, Postgres, Redis, RabbitMQ and a browser service, and leaves the hosted anti-bot engine out. Crawl4AI is one container with everything inside. Pick Firecrawl if you want a finished service that deals with hard-to-reach sites. Pick Crawl4AI if you want a crawler of your own with no charge for each page.

### Crawl4AI vs Jina Reader

Jina Reader is the quickest way to try the idea: put its address in front of a URL and you get Markdown. It bills by the tokens it returns. Crawl4AI takes a server to run, and gives you more to work with, including screenshots, PDFs, structured extraction and control of the browser. Pick Jina Reader for a few pages from a script. Pick Crawl4AI when crawling is part of your product.

### Crawl4AI vs Apify

Apify is a platform with a large store of ready-made scrapers for particular sites, billed by results or by compute. If a scraper for your target site exists there, it can save you days. Crawl4AI is a general crawler that you point at any page. Pick Apify for a ready scraper of one big site. Pick Crawl4AI for many different sites and output that is ready for a model.

## Crawl4AI Cloud or self-hosting

The makers of Crawl4AI sell a hosted API, Crawl4AI Cloud. It bills in shared credits, costs more for pages that need a real browser or are hard to reach, and adds tools such as web search and change watchers. It suits you if you don't want a server, or if the sites you crawl fight back. See the [Crawl4AI Cloud pricing](https://crawl4ai.com/pricing/).

Self-hosting gives you the open source crawler with no credits to count, and your URLs and results stay on your own server. Running it yourself usually means finding a server with enough memory for Chromium, keeping the API away from strangers and handling its token. This template does all three.

## Hosting Crawl4AI on Fly.io

The template runs the official Docker image on one VM that stays on, which Fly.io calls a Machine, with the 4 GB of memory that the project recommends. The Machine has no public address. Your apps in the same Fly.io organization reach the API by name over a private network, and you reach it from your laptop with `fly proxy`. The launch also generates an API token and keeps it as a Fly.io secret, so a crawl needs both a place on your network and the token. Fly.io keeps that token encrypted in a vault. You choose the region, and there is nothing else to configure.

## Why run Crawl4AI on Fly.io

- **Private from the first minute.** A crawler on the open internet is a free proxy for whoever finds it. This one has no public port, and it asks for a token too.
- **Next to the apps that use it.** Your app calls `http://<app>.internal:11235` over the private network, with no gateway to set up.
- **Always warm.** The Machine stays on with its browser ready, so an agent that asks for a page doesn't wait for a server to start.
- **Predictable bill.** You pay for one Machine by the second, and a busy month of crawling adds no charge for each page.
- **Room to grow.** Give Chromium more memory with one line in `fly.toml`.

## After you deploy

1. Save the API token that the launch shows you.
2. Install [flyctl](https://docs.fly.io/flyctl/install), Fly.io's command line tool, run the `fly proxy` command and turn your first page into Markdown.
3. Give the token to your app as a secret, and call Crawl4AI at its `.internal` address.
4. If you want a model to extract data, add your OpenAI or Anthropic key.

The deploy notes below cover the optional features, updates and larger sizes.

## Questions

### Is Crawl4AI free?

Yes. Crawl4AI is open source under the Apache 2.0 license, and the self-hosted server has no page limit or paid tier. The license asks you to credit Crawl4AI in anything public you build with it. On Fly.io you pay for the Machine it runs on.

### How much does it cost to self-host Crawl4AI?

{cost} Crawl4AI itself charges nothing. Chromium needs memory, and that is most of the price. If you use a model to extract data, your model provider bills you for that separately.

### What are the alternatives to Crawl4AI?

Firecrawl, if you want a hosted service that handles difficult sites. Jina Reader, for a quick page now and then. Apify, for ready-made scrapers. Browserless, which has a Fly.io template too, if you want to drive a browser yourself with Playwright or Puppeteer.

### Do I need an AI model key?

No. Markdown, screenshots, PDFs and extraction by CSS selector work without one. You need a key only when you ask a model to read the page and pull out the data.

### Can I use Crawl4AI with Claude and other assistants?

Yes. Crawl4AI has an MCP server built in. Run `fly proxy`, add the local address to your assistant with your token, and it can crawl pages, take screenshots and make PDFs.

### Can I put Crawl4AI on a public address?

The template leaves it off on purpose, because a public crawler attracts people who want to browse through your server. Call it from an app on your private network instead, and let that app decide who may ask for a crawl.

### Can Crawl4AI crawl any website?

It opens public pages the way a browser does. Some sites block traffic from cloud servers or show a challenge first, and a proxy provider of your own can help there. Check each site's terms and its robots.txt before you crawl it.

## Deploy Crawl4AI on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts the Machine, generates the token and keeps the API private. Then send it your first URL and point your AI app at the result.

## Links

- [Crawl4AI website](https://docs.crawl4ai.com)
- [Crawl4AI source on GitHub](https://github.com/unclecode/crawl4ai)
- [Self-hosting guide](https://docs.crawl4ai.com/core/self-hosting/)
- [Crawl4AI Cloud pricing](https://crawl4ai.com/pricing/)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)

This product includes software developed by UncleCode (<https://x.com/unclecode>) as part of the Crawl4AI project (<https://github.com/unclecode/crawl4ai>).
