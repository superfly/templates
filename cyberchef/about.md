CyberChef is a web page for taking data apart: decode Base64, decrypt AES, unzip a file or read a certificate. You chain operations into a recipe, and the result updates as you type. It was made at GCHQ, the UK's intelligence, security and cyber agency, and is open source under the Apache 2.0 license.

## What you can do with CyberChef

- Paste a string you don't recognize, and let the Magic operation guess how it was encoded.
- Pull the URLs, IP addresses and email addresses out of a log.
- Decode, decompress and decrypt a suspicious script in one recipe.
- Hash a file, or check what is inside a JWT or an X.509 certificate.

## Hosting CyberChef on Fly.io

CyberChef is a set of static files behind the nginx web server. The operations run in each visitor's browser, so it needs no database and no storage, and a big job uses the visitor's memory, not the server's.

This template runs CyberChef on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app, drag operations into the recipe, and paste text or drop a file into the input.
2. Select Save recipe to keep a recipe under a name. It stays in that browser only.
3. To share a recipe, copy the deep link from the same window. The link holds your input too if it is small, so untick "Include input" when the data is private. The link in the address bar holds the input as well.
4. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. There is nothing on the server to back up.

## Why run CyberChef on Fly.io

- **No analytics on the page.** The public CyberChef page loads Google Analytics. The image that this template runs doesn't.
- **Your copy changes only when you update it.** The public page changes each time the project publishes. On your copy, everyone who opens a shared recipe runs it on the version you picked.
- **It costs nothing in CPU or memory between uses.** The Machine stops when nobody uses it. The next visit starts it, so that first page waits a little.

## Questions

### Does my data leave my computer?

CyberChef never sends your input or recipes to its server. Three operations do send data out, from your browser. "DNS over HTTPS" sends the name to Google or Cloudflare, "HTTP request" can send your input to the URL you give it, and "Show on map" loads that place's map from OpenStreetMap.

### Can I put a password on it?

CyberChef has no login, so anyone with the URL can use your copy. They can't see your input or recipes, which aren't on the server.

### How big a file can it open?

Up to around 2 GB, depending on the browser, and some operations take very long on that much data. Turn off Auto Bake for a large file, so the recipe runs only when you select Bake.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. A browser keeps saved recipes for each address, so save them again at the new one.

## Links

- [CyberChef source and docs on GitHub](https://github.com/gchq/CyberChef)
- [CyberChef wiki](https://github.com/gchq/CyberChef/wiki)
- [CyberChef public page](https://gchq.github.io/CyberChef/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
