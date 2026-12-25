# Browserless

[Browserless](https://www.browserless.io) runs headless Chrome behind an API. Your app sends a request and gets a screenshot, a PDF or a page's HTML, or it connects Playwright or Puppeteer over a WebSocket. This template runs the official Chromium image, version 2.67.0.

## What it creates

- **One Machine:** `shared-cpu-2x` with 4 GB. It stops when nobody uses it and starts on the next request.
- **One secret,** `TOKEN`, generated at launch. Every request needs it.
- **No volume.** Browserless keeps nothing after a session.

## Monthly cost

At most $25.39 in Ashburn (`iad`), if the Machine never stops: $13.39 for the Machine with 2 GB and $12 for 2 GB more. A stopped Machine costs only $0.15 per GB of its disk. Outbound data is extra.

## First sign-in

Browserless has no accounts. Send a request with the token from the launch:

```
curl -X POST 'https://<app>.fly.dev/screenshot?token=<token>' -H 'Content-Type: application/json' -d '{"url":"https://example.com"}' -o page.png
```

`/pdf` and `/content` work the same way. The token can also go in a header: `Authorization: Bearer <token>`. For Playwright, connect to the browser:

```
const browser = await chromium.connectOverCDP('wss://<app>.fly.dev?token=<token>')
```

The [Browserless docs](https://docs.browserless.io) list the other routes, and `https://<app>.fly.dev/docs/` describes the ones in this version.

## Known limits

- **Two sessions run at once; ten more wait.** Long pages need a lot of memory: with 2 GB and Browserless's default of 10 sessions, four full-page screenshots of a long Wikipedia article stopped the Machine from answering for over two minutes. With this template's 4 GB and `CONCURRENT = "2"`, the same four at 1920 pixels wide finished in 29 seconds.
- **To run more sessions, add memory first:** about 2 GB for each one, in `[[vm]]`, then raise `CONCURRENT`.
- **A page can still be too heavy.** Two very long pages full of gradients at once both ended with 408 after 60 seconds. A page that asked for over 6 GB lost its Chrome process and its request got no answer in 45 seconds. In both cases the Machine kept answering other requests.
- **Chrome refuses the largest screenshots.** "Page is too large" in the logs, with a 500, means the page has too many pixels. Use a smaller `viewport`, or leave out `fullPage`.
- **The first request after a start is slow:** 29 seconds from a stopped Machine. Chrome's first launch takes about 20 of them. Later requests took about 1 second.
- **Keep the token private.** Its holder can open any page from your Machine, including private `.internal` addresses in your Fly.io organization. This version has no setting that blocks them. Don't let your app's visitors choose the URL without a check.
- **The license is SSPL.** Browserless asks for a [commercial license](https://www.browserless.io/contact) for closed-source commercial use.
- Not tested: an upgrade, Puppeteer, and sessions longer than 60 seconds.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Nothing to back up.** Browserless keeps no data.
- **Longer sessions:** a session longer than `TIMEOUT` is cut off, unless you add `&timeout=<milliseconds>` to the address. Close the browser when your script ends, so the next session can start.
- **Keep it always on:** set `min_machines_running = 1` and `auto_stop_machines = "off"` in `fly.toml` and deploy, so the first request doesn't wait. The Machine is then billed all the time.
- **Replace the token:** `fly secrets set TOKEN=<new> -a <app>`, then change it in the apps that call Browserless.

## Troubleshooting

- **A request answers 401.** The token is missing or wrong. To read it: `fly ssh console -a <app> -C "printenv TOKEN"`, while the Machine runs.
- **A request answers 408.** It took longer than `TIMEOUT`, 60 seconds here. Raise it in `fly.toml`, in milliseconds, and deploy.
- **A request answers 429.** Two sessions run and ten wait already. Try again later, or add memory and raise `CONCURRENT`.
- **The token shows in the logs.** `DEBUG` was changed. Browserless's default filter prints the whole environment at each launch, so keep the one in `fly.toml`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 1 s |

Screenshots, a PDF of a long page and a Playwright session worked. Requests with no token or a wrong one got 401. Screenshots still worked after a restart, a redeploy, and a stop and start, and the token was never in the logs.

The logo is [`assets/logo.svg`](https://github.com/browserless/browserless/blob/91091ca24aeec33cdc5c8ed0843ece55faa8f3ce/assets/logo.svg) from the Browserless repo.
