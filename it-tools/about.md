Stop pasting tokens and customer data into whichever converter site comes up first. [IT-Tools](https://it-tools.tech) is a free, open source collection of online tools for developers: more than 80 converters, generators, formatters and parsers on one clean page. It replaces the pile of bookmarks for Base64, JWT, JSON, UUID, cron and regex sites, and it has no ads and no accounts. People pick it because every tool looks and works the same way, and because the work happens in the browser, so what you paste isn't sent to a server.

This template gives you a self-hosted IT-Tools at your own HTTPS address, so your whole team opens the same tools from one link.

## What you can do with IT-Tools

- **Read a token without leaking it.** Paste a JWT and see its header, claims and expiry date, without sending it to somebody else's website.
- **Get test data in one click.** Generate UUIDs, ULIDs, passwords, lorem ipsum or an RSA key pair, as many as you need.
- **Move between formats.** Turn YAML into JSON, JSON into CSV or TOML, and Markdown into HTML, then compare two versions side by side.
- **Stop guessing at syntax.** Read a cron schedule back in plain words, work out a `chmod` number, or test a regular expression, with a cheat sheet for the parts you forget.
- **Turn a `docker run` line into a Compose file.** Paste the command from a README and get the YAML back.
- **Sort out a network.** Calculate a subnet, expand an IPv4 range or look up who made a device from its MAC address.

## IT-Tools compared with other tools

### IT-Tools vs CyberChef

CyberChef, from the British intelligence agency GCHQ, chains hundreds of operations into a recipe: decode this, unzip that, then extract the addresses. It is the better tool for unpicking strange data. IT-Tools gives each job a page of its own with the right fields already there, which is quicker for everyday work. Pick CyberChef for forensics and puzzles with many steps. Pick IT-Tools for the ten things you look up every week. Fly.io has a template for each.

### IT-Tools vs DevToys

DevToys is a free desktop app with a similar set of tools. It works offline and can suggest a tool from what is on your clipboard, but each person has to install it. IT-Tools is a web page, so it works on any computer, including one where you can't install software. Pick DevToys if you work alone and like native apps. Pick IT-Tools if you want one link for a team.

### IT-Tools vs OmniTools

OmniTools is another self-hosted toolbox, aimed at files: resizing images, trimming video, splitting PDFs, and lists and text. IT-Tools is aimed at developers and administrators, with tokens, hashes, data formats and network math. Pick OmniTools for media and documents. Pick IT-Tools for code and servers.

## Hosting IT-Tools on Fly.io

You can use IT-Tools for free at its maker's own site, it-tools.tech. A copy of your own helps when company rules forbid pasting data into outside sites, or when you want a version that changes only when you change it.

IT-Tools is a set of static files, because every tool runs in the browser. This template serves them from the official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because there is nothing to save. The app gets an HTTPS address from the first deploy, which some browser features, such as the clipboard and the camera, need. There is no database, no password and no setting to fill in.

## Why run IT-Tools on Fly.io

- **It costs almost nothing between uses.** People open a converter for a minute and leave. The Machine stops when nobody is there and starts again on the next visit.
- **Nothing on the server to steal.** The tokens and keys people paste stay in their own browser. The server holds the app's public files and no data.
- **In a VM of its own.** Fly.io isolates the app from other customers in hardware, and you decide which version it runs.
- **One link for the whole team.** Put it on a company address with a free certificate, and new colleagues find it in the onboarding doc.
- **Nothing to maintain.** With no database and no accounts, there is nothing to back up. If you change your mind, delete the app and nothing is lost.

## After you deploy

1. Open the app and press Ctrl+K, or Cmd+K on a Mac, to search for a tool by name.
2. Mark the ones you use most as favorites, and they move to the top of the page.
3. Send the address to your team. Each tool has its own link, so you can share the exact one.

The deploy notes below cover updates and your own domain.

## Questions

### Is IT-Tools free?

Yes. It is open source under the GPL-3.0 license, with no paid edition, no ads and no accounts, and you can use it at work. On Fly.io you pay only for the Machine.

### How much does it cost to self-host IT-Tools?

{cost} The software costs nothing, so the cost is the server: here, one small Machine, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Is IT-Tools safe for passwords, tokens and keys?

The tools run in your browser, so what you paste isn't sent to the server. That makes it a much better place for a JWT or a private key than an unknown converter site. For keys that protect production, generating them on your own computer is still the safest habit.

### What tools does IT-Tools have?

More than 80, in groups: crypto, converters, web, images and videos, development, network, math, measurement, text and data. The best known are the JWT parser, the UUID and token generators, the hash and Base64 tools, the JSON and YAML formatters, the QR code generator, the crontab builder and the subnet calculator.

### Can I put a password on it?

IT-Tools has no sign-in. Anyone with the address can open the tools, but nobody can see what you type into them, because nothing is stored. Most teams simply share the address.

### What are the alternatives to IT-Tools?

CyberChef, for long chains of operations on data. DevToys, for a desktop app. OmniTools, for images, video and PDFs. The public it-tools.tech site, if you don't need a copy of your own.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Fly.io issues the certificate and renews it for you.

## Deploy IT-Tools on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts the Machine and gives it an HTTPS address. A minute or two later the whole toolbox is open at your own link, with nothing to sign in to. Press Ctrl+K, type "jwt" and paste your first token.

## Links

- [IT-Tools website](https://it-tools.tech)
- [IT-Tools source on GitHub](https://github.com/CorentinTh/it-tools)
- [IT-Tools image on Docker Hub](https://hub.docker.com/r/corentinth/it-tools)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
