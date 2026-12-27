See your website the way an attacker, a search engine or a curious customer sees it, on one page. [Web-Check](https://web-check.xyz) is a free, open source website scanner: enter a domain, and it shows the DNS records, SSL certificate, security headers, open ports, trackers, server location, tech stack and about 30 other things. It does in one scan what you would otherwise collect from a dozen sites such as SSL Labs, BuiltWith and a WHOIS lookup. People pick it because it explains what each result means and why it matters.

This template runs a private Web-Check on Fly.io that only your Fly.io organization can open, ready for your first scan a few minutes after you choose Deploy.

## What you can do with Web-Check

- **Check your site before launch day.** Catch the missing security header, the certificate that is about to expire and the page that search engines can't read.
- **See what you are giving away.** Find open ports, forgotten subdomains and the software names your server announces to everyone.
- **Look into a suspicious link.** See who registered the domain and when, where it is hosted and what the page looks like, without opening it in your own browser.
- **Size up a new client's site.** Bring the redirects, trackers, cookies and mail records to the first meeting, in place of a promise to look into them.
- **Fix email that lands in spam.** Read the SPF, DKIM and DMARC records of a domain in one place.
- **Feed the results to a script.** Every check is also an API call that returns JSON, for a report or a nightly job.

## Web-Check compared with other tools

### Web-Check vs SSL Labs

SSL Labs, from Qualys, is a free hosted test that goes deep on one subject: how a server handles TLS, with a grade at the end. Web-Check covers the certificate and the connection too, then moves on to DNS, headers, ports, trackers and the rest. Pick SSL Labs to tune a TLS setup. Pick Web-Check for the whole picture.

### Web-Check vs urlscan.io

urlscan.io opens a page in a browser of its own and records everything the page loads, which security teams use to study phishing. It has a huge archive of earlier scans, and scans marked public can be found by anyone. Web-Check looks at the domain and server as well as the page, and keeps no record of what you looked up. Pick urlscan.io to investigate many suspicious pages. Pick Web-Check to inspect a site without adding your scan to a public archive.

### Web-Check vs BuiltWith

BuiltWith is about technology: what a site runs, what it ran years ago, and paid lists of all the sites that use a product. Web-Check shows the technology a site uses today as one card among many. Pick BuiltWith for sales leads and market research. Pick Web-Check to understand and improve one site.

## Hosting Web-Check on Fly.io

You can try Web-Check for free at its maker's site, web-check.xyz. A copy of your own gives you scans that don't share a public server with strangers, room for your own API keys, and an API you can call from your scripts.

This template runs the official image on one VM that stays on, which Fly.io calls a Machine, with no disk of its own, because Web-Check saves nothing. The Machine has enough memory for the browser that takes the screenshots. Web-Check has no sign-in, and a scanner that is open to the world soon scans things for strangers. So the template gives it no public address: you open it through a private tunnel from your computer, with one command from Fly.io's command line tool.

## Why run Web-Check on Fly.io

- **Private without a password.** Only people and apps in your Fly.io organization can reach it. Nobody else can use your server to scan a site.
- **Your internal network stays yours.** A public scanner could be pointed at your other private apps. With no public address, that door is closed.
- **An outside view.** Checks run from Fly.io, not from your office, so you see what the internet sees and not what your own network lets through.
- **Scan from the region you choose.** Run it close to your customers, and the DNS answers, the redirects and the route are the ones they get.
- **Your API keys stay out of files.** If you add keys for Shodan or Google, Fly.io keeps them encrypted in a vault and hands them to the app when it starts.

## After you deploy

1. Install [flyctl](https://docs.fly.io/flyctl/install), Fly.io's command line tool, then run the `fly proxy` command from the deploy's first step and leave it open.
2. Open `http://localhost:3000`, enter your own domain and wait for the cards to fill in.
3. Start with the Advisory card at the top, which sorts the findings into warnings and passes.
4. Fix one thing, and scan again.

The deploy notes below cover the optional API keys, updates and turning checks off.

## Questions

### Is Web-Check free?

Yes. It is open source under the MIT license, with no paid tier and no account. On Fly.io you pay only for the Machine. A few optional checks use outside services that give you a key.

### How much does it cost to self-host Web-Check?

{cost} The software costs nothing, so the cost is the server: here, one Machine with enough memory to run a browser, billed by Fly.io. It stays on, so you can start a scan at any time, and you can run as many as you like, one after another.

### Which checks work without API keys?

Almost all of them, including DNS, SSL, headers, ports, trackers, WHOIS, redirects, the tech stack and the screenshot. Three need a key: the quality scores from Google Lighthouse, the Shodan lookup, and the malware and phishing lists. The deploy notes say where to get each key.

### Is it legal to scan a website with Web-Check?

Most checks read what a site already shows to every visitor, or what public registries publish. The port check is different, because it tries to connect to the server's common ports, and some owners and countries object to that. Check your own sites and the ones you have permission to test.

### Why does Web-Check have no public address here?

It has no login, and it opens any address it is given. On a public address, strangers could use it to scan other sites in your name, or to look at private apps on your network. The tunnel keeps it for you and your team.

### Can my team use it?

Yes. Everyone in your Fly.io organization can open the same tunnel with their own Fly.io login. There are no accounts to create in Web-Check itself.

### What are the alternatives to Web-Check?

SSL Labs, for a deep TLS test. urlscan.io, for studying suspicious pages. BuiltWith or Wappalyzer, for the technology behind a site. Shodan, for searching the internet by open port.

## Deploy Web-Check on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts the Machine on your private network. A few minutes later you open the tunnel, enter your own domain and see what your website tells everyone who asks.

## Links

- [Web-Check website](https://web-check.xyz)
- [Web-Check source on GitHub](https://github.com/lissy93/web-check)
- [Web-Check image on Docker Hub](https://hub.docker.com/r/lissy93/web-check)
- [Connect to a private app with fly proxy](https://docs.fly.io/flyctl/cmd/fly_proxy)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
