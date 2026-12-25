Change AI models without changing your code. LiteLLM is a free, open source LLM gateway that puts more than 100 AI providers behind one address in OpenAI's format, so your app can call OpenAI today, Anthropic's Claude tomorrow and Google's Gemini as the backup. It is a self-hosted alternative to OpenRouter and Portkey. Teams pick it because the provider keys stay in one place that they control, and because nobody adds a fee to each token.

This template gives you a small LiteLLM with one settings file, one master key and HTTPS, and no database to look after.

## What you can do with LiteLLM

- **Try a new model in a minute.** Change `gpt` to `claude` in the model name, and leave the rest of your code alone.
- **Stay up when a provider is down.** Add a fallback, so a request that fails at OpenAI goes to a second provider.
- **Keep keys out of your apps.** Give each app the gateway's address, and store the OpenAI and Anthropic keys on the gateway only.
- **Spread the load.** Put several regions or providers behind one model name, so a busy one doesn't hold up your app.
- **Use more than chat.** Send embeddings, images and audio through the same address, where the provider supports them.
- **Connect the tools you have.** Any app that lets you change the OpenAI base URL, such as Open WebUI or n8n, can use it.

## LiteLLM compared with other tools

### LiteLLM vs OpenRouter

OpenRouter is a hosted service: one account, one bill, hundreds of models, and a fee when you buy credits. LiteLLM uses your own accounts with each provider, at the provider's prices, and the traffic goes through your own server. Pick OpenRouter if you want many models today with one card. Pick LiteLLM if you have provider accounts, credits or contracts of your own, or don't want another company between you and the model.

### LiteLLM vs Portkey

Portkey began as a hosted gateway with logs and guardrails for teams. It is now part of Palo Alto Networks, sold to larger companies as the Prisma AIRS AI Gateway. LiteLLM is free to host, whatever your size. Pick Portkey's successor if you buy security tools at company scale. Pick LiteLLM if you want to start this afternoon.

### LiteLLM vs Bifrost

Bifrost, which has a Fly.io template too, is set up in a web dashboard and gives each app its own key with a budget from the first day. This LiteLLM template is set up in one text file with one key for everyone. Pick Bifrost if several people or apps share the gateway. Pick LiteLLM for its long list of providers and settings you can keep in Git.

### LiteLLM vs calling the providers directly

For one app and one model, you don't need a gateway. Pick the provider's own library until you add a second model or a second app. Pick LiteLLM when you're tired of writing the same call in three formats.

## Hosting LiteLLM on Fly.io

A gateway needs an address your apps can reach, HTTPS, a safe place for the provider keys and enough memory for a Python server. This template sets those up. LiteLLM runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because there is nothing to store. The models are in a settings file that goes along with each deploy.

At launch you paste an OpenAI key, and the master key for your apps is made for you. Every OpenAI model works from the first request, and other providers are a few lines each.

## Why run LiteLLM on Fly.io

- **No calls, no compute bill.** The Machine stops when requests stop, and the next call starts it again.
- **Provider keys in one vault.** They are encrypted secrets on Fly.io and never appear in your apps or on laptops.
- **Near your app.** Pick the region where your app runs, so the extra stop on the way to the model is a short one.
- **Easy to rebuild.** The whole gateway is one settings file and a few secrets. There is no database to back up.
- **Room to grow.** Add a Postgres database later, and LiteLLM gains an admin page, a key for each person, budgets and spend logs.

## After you deploy

1. Save the master key from the launch.
2. In your app, set the OpenAI base URL to your app's address with `/v1` on the end, and use the master key as the API key.
3. Ask for an OpenAI model by its usual name.
4. Set a monthly limit in your OpenAI account, as a safety net.

The deploy notes below cover adding providers, updates, changing the master key and adding a database.

## Questions

### Is LiteLLM free?

Yes. The gateway is open source under the MIT license, with no charge per request. The makers sell an Enterprise edition with single sign-on, audit logs and support, which you also host yourself. Your model providers bill the usage, and Fly.io bills the server.

### How much does it cost to self-host LiteLLM?

The software costs nothing, so the cost is the server: here, one Machine, billed by Fly.io. This page shows that monthly cost before you deploy, for a Machine that never stops. This one stops when nobody uses it, so light use costs less. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a LiteLLM that runs a few hours a day can fit in it.

### What are the alternatives to LiteLLM?

OpenRouter, for a hosted service with one bill. Bifrost and New API, for a gateway with a dashboard that you host yourself, and both have a Fly.io template. Cloudflare AI Gateway, if your traffic already goes through Cloudflare.

### Does LiteLLM add a fee to my tokens?

No. You use your own provider accounts and pay the providers directly at their prices.

### Can I use Claude and Gemini through LiteLLM?

Yes. Add the provider's key and a short entry in the settings file, then ask for the model by name. LiteLLM translates between the formats, so your code keeps using the OpenAI library.

### Can each person have their own LiteLLM key?

With a Postgres database, yes: each key can have its own budget, and an admin page shows who spent what. This template starts without one, so everybody shares the master key. If you need separate keys from the start, look at the Bifrost template.

### Does LiteLLM store my prompts?

Not in this template, because there is no database to store them in. The model provider still receives each prompt under its own terms.

### How long does the first request take?

After a quiet spell, the first request waits while the server starts, which can take half a minute. The ones after it go straight through. If your app can't wait, one setting keeps the Machine on.

## Deploy LiteLLM on Fly.io

Choose Deploy, paste your OpenAI key and pick a region near your app. Save the master key, change one base URL in your code, and the next model you try is a change of name.

## Links

- [LiteLLM website](https://www.litellm.ai)
- [LiteLLM docs](https://docs.litellm.ai/docs/simple_proxy)
- [Supported providers](https://docs.litellm.ai/docs/providers)
- [LiteLLM pricing](https://www.litellm.ai/pricing)
- [LiteLLM source on GitHub](https://github.com/BerriAI/litellm)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
