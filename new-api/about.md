Share your AI accounts with a team, and decide how much each person can use. New API is a free, open source gateway that puts OpenAI, Anthropic, Google, DeepSeek and other providers behind one address, with accounts, quotas and a usage log for each user. It is a self-hosted alternative to OpenRouter, and a more complete successor to the well-known One API project it grew from. People pick it because one person can add the provider keys once, and everybody else gets a key of their own.

This template gives you New API with HTTPS, a database that needs no setup, and a console where you do everything by clicking.

## What you can do with New API

- **Give out keys without giving away yours.** Each person makes API keys that draw on a quota you set.
- **Use one model in any format.** An app written for OpenAI, one for Anthropic and one for Gemini can all call the same gateway.
- **Join several accounts into one.** Put two provider keys behind one model name, and choose which one goes first.
- **See who used what.** The log shows the model, tokens and cost of each call.
- **End access on a date.** Give a contractor or a class a key that expires, for only the models they need.
- **Run a small AI service.** Turn on prices and user accounts, and let people pay for what they use, where your providers' terms allow it.

## New API compared with other tools

### New API vs One API

One API is the project that made this kind of gateway popular, but its code hasn't changed for more than a year. New API builds on it, with a new console, more providers and more request formats, and it is updated often. Pick One API if you run it already and it does what you need. Pick New API for a new setup.

### New API vs OpenRouter

OpenRouter is a hosted service: you buy credits, pay a fee on them, and call hundreds of models. New API uses your own provider accounts, and you're the one who gives out credit. Pick OpenRouter if you only need model access for yourself. Pick New API if you want to manage access for other people.

### New API vs LiteLLM

LiteLLM, which has a Fly.io template too, is a developer's gateway with a settings file and a very long list of providers. New API is a console with users, quotas and prices, and it keeps them in a built-in database. Pick LiteLLM if one app needs many providers. Pick New API if many people need one gateway.

### New API vs Bifrost

Bifrost, which has a Fly.io template too, gives keys and budgets to the apps of one team. New API adds accounts that people sign in to, with a balance for each. Pick Bifrost for software you build. Pick New API for a group of users, such as a class, a club or a company.

## Hosting New API on Fly.io

The usual way to run New API is a server with Docker, a database, a web server for HTTPS and a secret that keeps people signed in. This template takes care of those. New API runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for users, keys, quotas and logs. The database is SQLite, a single file on that disk, so there is no second server to run.

There is nothing to fill in at launch. You open the address and a short setup page asks for your administrator's name and password.

## Why run New API on Fly.io

- **Always ready.** The Machine stays on, so the first call of the day is as quick as the last.
- **One small server for the whole group.** New API is light, and the people who use it only need the address and a key.
- **HTTPS without a proxy to set up.** Every app on Fly.io gets a secure address at once.
- **Your provider keys on an encrypted disk.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Your own domain.** Use an address such as `ai.example.com`, with the certificate handled for you.

## After you deploy

1. Open the app at once and create the administrator, before somebody else does.
2. Turn off sign-up in the system settings, unless you want strangers to register.
3. Add a channel with your provider's key, choose its models and test it.
4. Create an API key, and use your address with `/v1` as the base URL in your app.

The deploy notes below cover updates, backups, quotas, security settings and your own domain.

## Questions

### Is New API free?

Yes. It is open source under the AGPL 3.0 license, with no charge per user or per call. Your model providers bill the usage, and Fly.io bills the server.

### How much does it cost to self-host New API?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to New API?

One API, the project it is built on. LiteLLM and Bifrost, for developers and teams, and both have a Fly.io template. OpenRouter, if you want a hosted service and no users to manage.

### Which AI providers work with New API?

OpenAI, Anthropic, Google Gemini, DeepSeek, Azure, AWS and many more, plus any service with an OpenAI-style API. You add each one as a channel, with its own key and list of models.

### Can I use New API with ChatGPT-style apps?

Yes. Any app that lets you set an OpenAI address and key can use it. Open WebUI and NextChat are common partners, and both have a Fly.io template.

### Can strangers use my New API server?

Not if you do the first two steps: create the administrator at once, then turn off sign-up. Even with sign-up on, a new account starts with no quota, so it can't spend your money until you give it some.

### Can I move from One API to New API?

Yes, by starting fresh: add your channels again, create the users, and point your apps at the new address. Most apps only need the new address and a new key. Keep One API running until the last app has moved.

### Can I use my own domain with New API?

Yes. Run `fly certs add <domain>` and point the domain at the app. The deploy notes list the two settings to change afterwards.

## Deploy New API on Fly.io

Choose Deploy and pick a region. There are no fields to fill in. Open the address as soon as it's ready, create the administrator, and add your first provider.

## Links

- [New API website](https://www.newapi.ai)
- [New API docs](https://docs.newapi.ai/en/docs)
- [Common questions](https://docs.newapi.ai/en/docs/support/faq)
- [New API source on GitHub](https://github.com/QuantumNous/new-api)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
