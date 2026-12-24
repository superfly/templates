LiteLLM is an open source gateway that puts one OpenAI-style API in front of more than 100 AI model providers. Developers use it to change models without changing code, and to keep provider keys on one server instead of in every app. This template is the small version, with one master key, one settings file and no database.

## What you can do with LiteLLM

- Point an OpenAI SDK at it and call models from OpenAI, Anthropic, Google, AWS, Mistral and others with the same code.
- Send a request to a second model when the first one fails, with a `fallbacks` rule in the settings file.
- Spread one model name over several provider accounts or regions.
- Send embeddings, images, audio and Anthropic-style `/v1/messages` requests through the same address, where the provider supports them.

## Hosting LiteLLM on Fly.io

LiteLLM is a Python server that reads its models from `config.yaml`. It needs a good amount of memory for a proxy: its docs start load tests at 4 GB for each worker process. A Postgres database is optional, and adds an admin UI, virtual keys, budgets and spend logs.

This template runs LiteLLM on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The settings file goes with each deploy and sends every model name to OpenAI. The launch creates the master key and stores your OpenAI key.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Set your client's base URL to `https://<app>.fly.dev/v1` and its API key to the master key. Then ask for an OpenAI model by its usual name.
2. Set a spending limit in your OpenAI account. LiteLLM ignores `max_budget` when it has no database, and keeps serving requests past it.
3. To add Anthropic, run `fly secrets set ANTHROPIC_API_KEY=<key>`. Then add this to `model_list`, above the `"*"` entry:

   ```yaml
     - model_name: "anthropic/*"
       litellm_params:
         model: "anthropic/*"
         api_key: os.environ/ANTHROPIC_API_KEY
   ```

   In the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `config.yaml` and replace `raw_value` with `local_path = 'config.yaml'`, then run `fly deploy`. Clients then ask for `anthropic/<model>`.
4. Anyone can read the API reference at the app's address, though calls need the key. To hide it, add `NO_DOCS = "True"` and `NO_OPENAPI = "True"` to `[env]` in `fly.toml` and deploy.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run LiteLLM on Fly.io

- **Nothing on the Machine to back up.** The models are in `fly.toml` and the keys are secrets, so a copy of both is the whole gateway.
- **Provider keys stay out of your apps and laptops.** They are in Fly.io's encrypted secrets vault, and LiteLLM reads them as environment variables.
- **No calls, no compute bill.** The Machine stops when requests stop, and the next call starts it. That first call waits for LiteLLM to load.

## Questions

### Who can use my LiteLLM gateway?

Anyone with the master key, at your providers' expense. The settings file doesn't limit them: LiteLLM's `/openai/` paths pass any call, a file delete included, to OpenAI with your key. To replace a leaked key, run `fly secrets set LITELLM_MASTER_KEY=sk-<new key>`, and the old one stops working.

### Can I give each person their own LiteLLM key?

Not without a Postgres database, such as Fly.io's Managed Postgres. With `DATABASE_URL` and a random `LITELLM_SALT_KEY` set as secrets, LiteLLM has virtual keys with budgets and an admin UI at `/ui`. To add models there, also set `STORE_MODEL_IN_DB = "True"` in `[env]`, and never change the salt key after that.

### Does LiteLLM store my prompts?

Not in this template, because it has no database. Your model provider still receives each prompt under its own terms.

### Is LiteLLM free?

Yes, the code is under the MIT license, except the `enterprise` folder, which needs a paid license. This template uses none of those features. Your model providers bill the usage, and Fly.io bills the Machine.

## Links

- [LiteLLM website](https://www.litellm.ai)
- [LiteLLM source on GitHub](https://github.com/BerriAI/litellm)
- [LiteLLM proxy docs](https://docs.litellm.ai/docs/simple_proxy)
- [Provider settings](https://docs.litellm.ai/docs/providers)
- [Fallbacks](https://docs.litellm.ai/docs/proxy/reliability)
- [Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys)
