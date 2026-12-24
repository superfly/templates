Bifrost is an open source AI gateway from Maxim AI. Apps send requests to one OpenAI-style API, and Bifrost passes them to OpenAI, Anthropic, Google, AWS, Groq or another provider. Teams use it to give each app or person a key with its own budget, without handing out the provider keys.

## What you can do with Bifrost

- Move an app to another provider by changing the model name, such as `openai/<model>` to `anthropic/<model>`.
- List fallback models in a request, and Bifrost tries them in order when the first provider fails.
- Give each virtual key a budget, a rate limit, an expiry date and a list of models it may use.
- Read the prompt, answer, tokens and cost of each request in the dashboard.
- Run Anthropic's Claude Code or OpenAI's Codex CLI through it with a virtual key.

## Hosting Bifrost on Fly.io

Bifrost is one server that keeps its settings and request logs in SQLite files, which allow only one running copy. Its docs suggest up to 1 GB of memory for 500 requests a second. An encryption key protects the provider keys in its database and must never change.

This template runs Bifrost on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the settings and logs. The launch creates the encryption key and a setup token. The first admin account needs that token, so a stranger who finds the address first can't claim the gateway.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app, enter the setup token and create the admin account. Its password needs 12 characters, with upper and lower case, a number and a special character.
2. Under Models > Model Providers, add a provider and its API key.
3. Under Governance > Virtual Keys, create a key, then choose its providers and models. A new key allows none. Set its budget here too.
4. Point your OpenAI client at `https://<app>.fly.dev/v1`, with the virtual key as the API key. Name models as `provider/model`.
5. Bifrost stores prompts and answers for a year by default. To change that, set Disable Content Logging or Log Retention Days under Observability > Logs Settings.
6. With the app open, run `fly ssh console -C "printenv BIFROST_ENCRYPTION_KEY"` and save the key. Without it, a restored database can't read its provider keys.
7. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes one every day and keeps each for 5 days. Going back to an old image doesn't undo database changes. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Bifrost on Fly.io

- **The encryption key and the data it protects are apart.** The key is in Fly.io's encrypted secrets vault, and the database is on a Volume encrypted at rest.
- **With no calls, you pay only for storage.** The Machine stops when requests stop. The next call starts it, then waits for Bifrost to load.
- **Your own models can sit behind it.** Bifrost reaches a model server in another app of your organization over the private network, once you turn on Allow Private Network for that provider.

## Questions

### Who can call my Bifrost API?

Only someone with a virtual key: the dashboard password doesn't work as an API key. The holder can spend up to the key's budget on the models you allowed, and never sees your provider keys.

### Can a virtual key go over its budget?

Yes, a little. Bifrost checks the budget before a request and adds the cost after it, so requests already running still finish.

### Is Bifrost free?

The open source version is, under the Apache 2.0 license. Single sign-on, role-based access and clustering need Bifrost Enterprise. Your AI providers bill the usage, and Fly.io bills the Machine and Volume.

## Links

- [Bifrost website](https://www.getmaxim.ai/bifrost)
- [Bifrost source on GitHub](https://github.com/maximhq/bifrost)
- [Bifrost docs](https://docs.getbifrost.ai/overview)
- [Virtual keys](https://docs.getbifrost.ai/features/governance/virtual-keys)
- [Retries and fallbacks](https://docs.getbifrost.ai/features/retries-and-fallbacks)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
