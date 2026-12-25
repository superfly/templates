Paste something unreadable, and find out what it is. CyberChef is a free, open source web app for decoding, decrypting, unpacking and inspecting data, often called the Swiss Army knife of cyber security. Decode Base64, read a JWT, unzip a file, or pull every address out of a log. You drag operations into a recipe, and the answer changes as you type. It was made at GCHQ, the UK's intelligence, security and cyber agency.

This template runs your own copy of CyberChef on Fly.io, with an HTTPS address for your team. Everything you paste is handled in your browser, not on the server. A few minutes after you choose Deploy, it's ready to use.

## What you can do with CyberChef

- **Work out a mystery string.** Paste it in, and let the Magic operation guess how it was encoded.
- **Take apart a suspicious file.** Decode, decompress and decrypt a script in one recipe, and see each layer.
- **Pull facts out of a log.** Extract URLs, IP addresses, domains and email addresses from thousands of lines.
- **Check tokens and certificates.** Look inside a JWT or an X.509 certificate without sending it to a website you don't know.
- **Do the small daily jobs.** Convert timestamps, format JSON, make a hash, compare two texts or turn hex into words.
- **Save how you did it.** Share a recipe as a link, so a colleague can run the same steps on their own data.

## CyberChef compared with other tools

### CyberChef vs online decoder websites

A search for "Base64 decode" finds a hundred small sites. Most do one job, many show ads, and some send what you paste to their server. CyberChef does hundreds of jobs on one page, and your input stays in the browser. Use a small site for text that doesn't matter. Use CyberChef for tokens, customer data and anything you wouldn't post in public.

### CyberChef vs the public CyberChef page

GCHQ's project publishes CyberChef on its own page, free for everyone, and your input stays in the browser there too. That page loads Google Analytics and changes whenever the project publishes. Your own copy has no analytics, changes only when you update it, and has an address your company can allow. Use the public page for a quick job. Run your own for a team, or for work where the version matters.

### CyberChef vs dCode and command-line tools

dCode is strong on puzzles and classic ciphers, with a page for each one. The command line, with tools such as `base64`, `openssl` and `jq`, is better for jobs that you run every night. CyberChef sits between them: you try steps by hand, see each result, and don't have to remember any options. Pick dCode for puzzles, the command line for automation, and CyberChef for working out what you're looking at.

## Hosting CyberChef on Fly.io

CyberChef is a set of files for the browser, so the server only has to hand them out. All the work happens on the visitor's computer. This template runs it on one very small VM that stops when nobody uses it, which Fly.io calls a Machine. The next visit starts it again in a few seconds. There is no database, no disk and no account to create, on a server small enough to fit in Fly.io's Free plan.

## Why run CyberChef on Fly.io

- **Your data doesn't reach the server.** The app has nowhere to store it, and your recipes and input stay in the browser.
- **The same version for everyone.** A shared recipe gives the same result to the whole team, because you decide when to update.
- **It costs almost nothing to keep.** The Machine stops between uses, and a stopped Machine isn't billed for CPU or memory.
- **An address your company can allow.** Put it on your own domain, and send people there instead of to a decoder site nobody has checked.

## After you deploy

1. Open the app, and paste some text into the input.
2. Drag "Magic" into the recipe if you don't know what the text is, or search for the operation you need.
3. Save a recipe you'll want again. It stays in that browser.
4. Share a recipe with its link. Untick "Include input" first if the data is private.

The deploy notes below cover updates, your own domain and the few operations that contact other services.

## Questions

### Is CyberChef free?

Yes. It's open source under the Apache 2.0 license, with every operation included. On Fly.io you pay only for the server while it runs.

### How much does it cost to host CyberChef?

Very little: one very small Machine that stops when nobody uses it, and no disk. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to CyberChef?

dCode for ciphers and puzzles, and command-line tools for jobs you repeat. For JWTs alone, many people use jwt.io.

### How do I decode Base64 in CyberChef?

Paste the text into the input, and drag "From Base64" into the recipe. The answer appears as you type. If the result is still unreadable, add "Magic" to look for the next layer.

### Is CyberChef safe for confidential data?

Your input and recipes are never sent to the CyberChef server. Three operations do contact other services from your browser: "DNS over HTTPS", "HTTP request" and "Show on map". Leave those out of a recipe with private data.

### Can I put a password on it?

CyberChef has no sign-in, so anyone with the address can use your copy. They can't see your work, because it isn't on the server.

### How big a file can it open?

Up to around 2 GB, depending on the browser. Turn off Auto Bake for a large file, so the recipe runs only when you ask.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Do it early, because a browser keeps saved recipes for each address.

## Deploy CyberChef on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine and the HTTPS address. A few minutes later your team has one page for all the things nobody can read.

## Links

- [CyberChef source and docs on GitHub](https://github.com/gchq/CyberChef)
- [CyberChef wiki](https://github.com/gchq/CyberChef/wiki)
- [CyberChef public page](https://gchq.github.io/CyberChef/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
