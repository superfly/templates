Browserless runs headless Chromium, the open source browser behind Google's Chrome, as an API. Your app sends a request and gets back a screenshot, a PDF or a page's HTML, or it drives the browser with Microsoft's Playwright or Google's Puppeteer. The browser runs apart from your app, so your app's own image needs no Chrome or fonts. The source is available under the SSPL or a commercial license.

## What you can do with Browserless

- Take screenshots of pages for link previews, reports or visual checks.
- Turn a URL or your own HTML into a PDF, for invoices and tickets.
- Get the HTML of a page after its JavaScript has run, or only the elements that match your CSS selectors.
- Point an existing Playwright or Puppeteer script at a remote browser by changing the line that connects.
- Let an AI agent drive a browser over the `/chromium/agent` WebSocket.
- Measure a page with Google's Lighthouse at `/performance`.

## Hosting Browserless on Fly.io

Browserless is a Node.js server that starts a browser for each request or connection and closes it afterwards. Each open page needs memory, a long one far more.

This template runs Browserless on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The first call starts the Machine, and that call is slow because Chromium also launches for the first time. Two sessions run at once, and ten more can wait.

The launch generates one token, kept as an encrypted secret, and every API route needs it, as `?token=<token>` or in an `Authorization: Bearer` header. The API reference at `/docs/` opens without it. Whoever has the token can open any page from your Machine and run their own Puppeteer code there. That includes private `.internal` addresses in your Fly.io organization, which nothing blocks by default. Keep the token on your server, and check any URL or HTML that comes from a visitor.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `https://<app>.fly.dev/docs/`, so the Machine runs. Then print the token with `fly ssh console -C "printenv TOKEN"`.
2. Post `{"url":"https://example.com"}` as JSON to `/screenshot?token=<token>` and save the reply as a PNG. `/pdf` and `/content` take the same body.
3. For Playwright, connect with `chromium.connectOverCDP('wss://<app>.fly.dev?token=<token>')`. Close the browser when your script ends, so the next session can start. A session longer than `TIMEOUT` is cut off, unless you add `&timeout=<milliseconds>` to the address.
4. To run more sessions at once, raise `memory` under `[[vm]]` in `fly.toml` first. Then raise `CONCURRENT` and run `fly deploy`.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. Nothing on the Machine needs a backup.

## Why run Browserless on Fly.io

- **A heavy page can't take your app down.** Chromium has its own VM and memory, away from the app that calls it.
- **You don't pay for CPU and memory between jobs.** The Machine stops when no scripts are connected.
- **Playwright and Puppeteer connect with no proxy setup.** Both use WebSockets, which work on Fly.io without extra configuration.

## Questions

### Do I need a commercial license for Browserless?

Browserless says you need one to build closed-source commercial sites or apps, or to use it in a closed-source continuous integration system. An open source app under a license compatible with the SSPL can use it under the SSPL. Read the license, and ask Browserless if you aren't sure.

### Why does Browserless answer with a 408 or a 429 error?

A 408 means that the job ran past the time limit. Raise `TIMEOUT` in `fly.toml`, in milliseconds. A 429 means that every session is busy and the queue is full, so try again later or make room for more sessions.

### Does Browserless get past CAPTCHAs and bot checks?

Mostly no. CAPTCHA solving, stealth routes and managed proxies are in Browserless's paid products. This image has only a basic `stealth` launch option, and takes a proxy of your own.

## Links

- [Browserless website](https://www.browserless.io)
- [Browserless source on GitHub](https://github.com/browserless/browserless)
- [Browserless docs](https://docs.browserless.io)
- [What the self-hosted image includes](https://docs.browserless.io/enterprise/open-source)
- [Browserless settings](https://docs.browserless.io/enterprise/docker/config)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
