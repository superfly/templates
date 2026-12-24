Get screenshots, PDFs and scraped pages without fighting Chrome on your own server. Browserless is headless Chrome as an API: your app sends a URL or some HTML, and gets back an image, a PDF or the finished page. It also takes over as the remote browser for scripts written with Microsoft's Playwright or Google's Puppeteer. The browser, its fonts and its memory problems move out of your app and into a service of its own.

This template runs a self-hosted Browserless on Fly.io with a private token and an HTTPS address. It stops when no job is running, so you don't pay for an idle browser.

## What you can do with Browserless

- **Make PDFs that look like your web pages.** Turn an invoice, a ticket or a report from HTML into a PDF with one request.
- **Take screenshots on demand.** Create link previews, thumbnails or a daily picture of a dashboard.
- **Read pages that need JavaScript.** Get the HTML after the scripts have run, or only the parts that match your CSS selectors.
- **Shrink your app's image.** Remove Chrome and its fonts from your Dockerfile, and connect to the browser over the network.
- **Run your end-to-end tests from anywhere.** Change one line in a Playwright script, and it uses the remote browser.
- **Give an AI agent a browser.** An agent can open pages, click and read through Browserless, away from your own computer.

## Browserless compared with other tools

### Browserless vs Puppeteer or Playwright in your app

Puppeteer and Playwright are the libraries that control a browser, and you can go on using them. The question is where the browser runs. Inside your app, each open page takes memory from your users, and a crash can take the app down. With Browserless, the browser has its own server, with a queue and a time limit for each job. Keep it in the app for one small script. Move it out when jobs run often.

### Browserless vs Gotenberg

Gotenberg is an API made for documents. It turns HTML and Office files into PDFs, and merges, splits and signs them. It isn't made for scraping, and you can't connect a Playwright script to it. Pick Gotenberg if documents are all you need. Pick Browserless for scraping and full control of the browser. Fly.io has a template for each.

### Browserless vs a screenshot service

Hosted screenshot APIs need no setup and charge for each image. They suit a few hundred pictures a month of public pages. Browserless has no price per image, and it can reach pages that only your own network can open.

## Browserless cloud or self-hosting

The makers of Browserless run it as a hosted service, with a free tier and paid plans by browser time. The cloud adds what sites with bot checks call for: stealth, CAPTCHA solving, residential proxies and recorded sessions. If you scrape sites that try to stop you, that is the better pick. See the [Browserless pricing page](https://www.browserless.io/pricing).

The self-hosted image has the screenshot, PDF and scraping API and the Playwright and Puppeteer connections, with no count of units. It suits your own pages, documents, tests and friendly sites. Chrome is hard to size and easy to crash, and this template has already chosen the memory, the number of sessions and the time limit.

## Hosting Browserless on Fly.io

The template runs Browserless from its official image on one VM with no disk of its own, which Fly.io calls a Machine. The Machine has enough memory for heavy pages, two jobs run at once and more wait in a queue, and a stuck page is cut off. It stops when nobody uses it and starts again on the next request. The launch generates the token that every request needs, keeps it as a Fly.io secret, and gives the API an HTTPS address that WebSocket clients can use too.

## Why run Browserless on Fly.io

- **Pay for jobs, not for a waiting browser.** Browsers need a lot of memory. Here you pay for it only while the Machine runs.
- **A bad page can't hurt your app.** The browser has a VM of its own, so a page that eats all the memory stops there.
- **WebSockets work at once.** Playwright and Puppeteer connect over `wss://` with no proxy to set up.
- **It can open your internal pages.** Browserless is on your Fly.io organization's private network, so it can turn a private admin report into a PDF.

## After you deploy

1. Copy the token from the deploy.
2. Send your first request to `/screenshot` with a URL. The deploy notes have a `curl` command to paste.
3. Open the image it returns.
4. Connect Playwright or Puppeteer by changing the line that starts the browser.

The deploy notes below cover error codes, more sessions at once and updates.

## Questions

### Is Browserless free?

You can host it free of charge for open source projects under its SSPL license. Browserless asks for a commercial license if you use it in a closed-source commercial product or CI system, so check [its license page](https://github.com/browserless/browserless#licensing) before you build a business on it. Fly.io bills for the server.

### How much does it cost to self-host Browserless?

The cost is one Machine with plenty of memory, for the time it runs. This page shows the most it costs in a month if it never stops, and a few jobs a day cost a small part of that.

### What are the alternatives to Browserless?

Gotenberg, for PDFs only. Browserless's own cloud, for sites with bot checks. Puppeteer or Playwright inside your app, for small jobs. A hosted screenshot API, for a few images a month.

### Does it work with Playwright and Puppeteer?

Yes. Both can connect to a remote browser. You replace the line that launches Chrome with one that connects to your Browserless address, and the rest of the script stays as it is.

### Can Browserless get past CAPTCHAs?

Not the self-hosted version. CAPTCHA solving and stealth browsing are part of the paid cloud and enterprise products.

### Why is the first request slow?

The Machine was stopped, so it has to start, and Chrome opens for the first time. The requests after it are much quicker. If you need every request to be quick, keep the Machine always on.

### Is it safe to expose?

Every API request needs the token, so keep it on your server and out of web pages. Whoever has the token can open any page the browser can reach, private ones included. If your visitors can type a URL, check it before you pass it on.

## Deploy Browserless on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the token and the HTTPS address. A few minutes later one `curl` command gives you your first screenshot.

## Links

- [Browserless website](https://www.browserless.io)
- [Browserless source on GitHub](https://github.com/browserless/browserless)
- [What the self-hosted image includes](https://docs.browserless.io/enterprise/open-source)
- [Browserless pricing](https://www.browserless.io/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
