Give every app and every teammate an AI key with a budget, and keep the real keys to yourself. Bifrost is a free, open source AI gateway from Maxim AI that puts OpenAI, Anthropic, Google and many other providers behind one address. It is a self-hosted alternative to OpenRouter and Portkey, with a dashboard that shows who asked what and what it cost. Teams pick it because it ends two worries at once: provider keys copied into chat messages, and a surprise bill at the end of the month.

This template gives you Bifrost with HTTPS, encrypted provider keys and a setup that no stranger can take over.

## What you can do with Bifrost

- **Set a budget for each key.** Give the intern's prototype a small monthly limit, and the production app a larger one.
- **See where the money goes.** The dashboard lists each request with its model, tokens, cost and answer.
- **Keep working when a provider fails.** Name a fallback model, and Bifrost tries it when the first one doesn't answer.
- **Switch providers by name.** Change `openai/` to `anthropic/` in the model name, and keep the same code.
- **Control your coding agents.** Run Anthropic's Claude Code or OpenAI's Codex through a key that has a limit.
- **Limit what a key can do.** Choose the models it may use, how fast, and until when.

## Bifrost compared with other tools

### Bifrost vs OpenRouter

OpenRouter is a hosted service with one account, one bill and hundreds of models, and it adds a fee when you buy credits. Bifrost uses your own provider accounts at the providers' prices, and the logs stay on your server. Pick OpenRouter if you want many models with no accounts to open. Pick Bifrost if you already have provider keys and want to share them safely.

### Bifrost vs LiteLLM

LiteLLM, which has a Fly.io template too, is a widely used open source gateway, with a very long list of providers. It needs a Postgres database before it can give out separate keys and budgets. Bifrost does that from the first start, with its database built in and a dashboard to click through. Pick LiteLLM if you want your settings in a file, or a provider that few others support. Pick Bifrost if you want keys, budgets and logs without a second server.

### Bifrost vs Portkey

Portkey was the hosted choice for teams, and is now the Prisma AIRS AI Gateway from Palo Alto Networks, for larger companies. Pick it if your company buys its security tools there. Pick Bifrost if you want similar everyday controls on a server of your own, for free.

### Bifrost vs New API

New API, which has a Fly.io template too, is made for sharing or reselling access to many accounts, with quotas for each user. Bifrost is made for teams that build software. Pick New API if you run a service for many users. Pick Bifrost for your own apps and colleagues.

## Hosting Bifrost on Fly.io

A gateway holds the keys to every AI account you have, so a careless setup is a costly one. On your own, you'd need HTTPS, an encryption key, a disk for the database, and a way to make sure that you, and not a stranger, create the first admin account. This template sets up all four. The launch gives you a setup token, and without it nobody can claim the gateway.

Bifrost runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for settings, keys and logs.

## Why run Bifrost on Fly.io

- **Locked from the start.** The setup token means a stranger who finds the address first can't become the admin.
- **The lock and the key are apart.** Provider keys are encrypted on the Volume, and the key that opens them is in Fly.io's secrets vault.
- **You don't pay for quiet hours.** The Machine stops when requests stop, and the next call starts it.
- **Reach your own models privately.** A model server in another app of your Fly.io organization can sit behind Bifrost with no public address.
- **Put it where your apps are.** Choose the region, and keep the trip to the gateway short.

## After you deploy

1. Open the app, enter the setup token and create your admin account with a long password.
2. Add a provider, such as OpenAI, and paste its key.
3. Create a virtual key, choose its models and give it a budget.
4. Use your address with `/v1` as the OpenAI base URL, and the virtual key as the API key.

The deploy notes below cover updates, backups, log settings and the encryption key.

## Questions

### Is Bifrost free?

Yes. The gateway is open source under the Apache 2.0 license, and it includes virtual keys, budgets, fallbacks and logs. Bifrost Enterprise adds single sign-on, roles and clusters. Your AI providers bill the model usage, and Fly.io bills the server.

### How much does it cost to self-host Bifrost?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Bifrost?

LiteLLM and New API, if you want to host the gateway yourself. OpenRouter, for a hosted service with one bill. Cloudflare AI Gateway or Vercel AI Gateway, if your app already runs there.

### Does Bifrost work with the OpenAI SDK?

Yes. Change the base URL and the key, and put the provider in front of the model name, such as `openai/` or `anthropic/`. The same code then reaches every provider you added.

### Can I use Claude Code with Bifrost?

Yes. Point Claude Code at your gateway and use a virtual key. You then see what it costs in the dashboard, and the key's budget puts a limit on it.

### Is it safe to put my API keys in Bifrost?

Bifrost encrypts them in its database, and people only ever see the virtual keys you make. If a virtual key leaks, you delete it, and your provider account isn't touched. Use a long admin password, because that account controls everything.

### Does Bifrost store my prompts?

Yes, by default, so that you can read them in the logs. You can turn that off or shorten how long they are kept, and the deploy notes show where.

### Is Bifrost hard to set up?

No. The first start asks for the setup token and an admin password, and the rest is done in the dashboard: one provider, one virtual key, one test request. You don't edit a settings file.

## Deploy Bifrost on Fly.io

Choose Deploy, pick a name and a region, and save the setup token. A few minutes later you add your first provider and hand out a key that can't spend more than you decide.

## Links

- [Bifrost website](https://www.getmaxim.ai/bifrost)
- [Bifrost docs](https://docs.getbifrost.ai/overview)
- [Virtual keys](https://docs.getbifrost.ai/features/governance/virtual-keys)
- [Retries and fallbacks](https://docs.getbifrost.ai/features/retries-and-fallbacks)
- [Bifrost source on GitHub](https://github.com/maximhq/bifrost)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
