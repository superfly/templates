# LiteLLM

[LiteLLM](https://github.com/BerriAI/litellm) is a gateway with an OpenAI-style API. Clients send their requests to it, and it passes them on to the model provider, with your provider key. A master key keeps strangers out. This template runs the official image, version 1.114.1, with no database.

## What it creates

- **One Machine:** `shared-cpu-1x` with 2 GB. It stops when nobody uses it and starts again on the next request.
- **No volume.** The settings are in `config.yaml`, which goes with each deploy.
- **Two secrets:** `LITELLM_MASTER_KEY`, which is generated, and `OPENAI_API_KEY`, from the input.

## Monthly cost

At most $12.70 in Ashburn (`iad`), for the Machine if it never stops. A stopped Machine costs nothing for its CPU and memory, so light use costs less. Outbound data and the provider's own bill are extra.

## First request

1. Save the master key that the launch shows. Later, read it with `fly ssh console -a <app> -C "printenv LITELLM_MASTER_KEY"`.
2. In your OpenAI client or SDK, set the base URL to `https://<app>.fly.dev/v1` and the API key to the master key.
3. Ask for any OpenAI model by its name, such as `gpt-4o-mini`:

```sh
curl https://<app>.fly.dev/v1/chat/completions \
  -H "Authorization: Bearer <master key>" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "Hello"}]}'
```

## Add a provider

`config.yaml` sends every model name to OpenAI. To add Anthropic, for example, set its key with `fly secrets set ANTHROPIC_API_KEY=<key> -a <app>`, add this entry to `model_list` above the `"*"` entry, and run `fly deploy`:

```yaml
  - model_name: "anthropic/*"
    litellm_params:
      model: "anthropic/*"
      api_key: os.environ/ANTHROPIC_API_KEY
```

Clients then ask for `anthropic/<model>`. The [LiteLLM docs](https://docs.litellm.ai/docs/providers) list each provider's settings.

## Known limits

- **One key for everyone.** With no database there is no admin UI (`/ui` answers 503), no virtual keys, no budgets and no spend logs. Everyone who has the master key spends on your provider key. To change it, run `fly secrets set LITELLM_MASTER_KEY=sk-<new key> -a <app>`. It must start with `sk-`.
- **2 GB is the size.** LiteLLM uses about 640 MB when idle. At 1 GB, one chat request made the kernel stop it for lack of memory. At 2 GB, 10 clients sent chat requests for 45 seconds and 10 asked for the model list for 30 seconds: no request failed, no restart, and 880 MB stayed free.
- **The model list is slow.** `/v1/models` took 4 s for one client, and 14 s each with 10 at once.
- **The first request after a stop waits for LiteLLM to start,** about 30 seconds.
- **The code is MIT,** except the `enterprise/` folder, whose features need a paid LiteLLM license. This template uses none of them.
- Not tested: a real answer from a model (the test used placeholder keys, which the providers refused, as expected), and streaming.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. There is no data to back up: keep `fly.toml` and your keys.
- **Change `config.yaml` after a dashboard launch:** in the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into a `config.yaml` file and replace `raw_value` with `local_path = 'config.yaml'`. Then run `fly deploy`.
- **Set a spending limit at your provider.** Without a database, LiteLLM ignores `max_budget` and keeps serving requests past it.
- **What the master key opens:** LiteLLM's `/openai/` paths pass any call to OpenAI with your key, a file delete included. Give the master key only to people you trust.
- **Hide the API reference:** anyone can read it at the app's address, though calls need the key. Set `NO_DOCS = "True"` and `NO_OPENAPI = "True"` under `[env]` and deploy.
- **A key for each person:** this needs a Postgres database, such as Fly.io's Managed Postgres. Set `DATABASE_URL` and a random `LITELLM_SALT_KEY` as secrets, and LiteLLM has virtual keys with budgets and an admin UI at `/ui`. To add models there, set `STORE_MODEL_IN_DB = "True"` under `[env]`. Never change the salt key after that.
- **No wait on the first request:** set `min_machines_running = 1` and `auto_stop_machines = "off"` in `fly.toml` and deploy. The Machine then runs all month.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 30 s |

With no key and with a wrong key, LiteLLM answered 401. With the master key, it listed the OpenAI models and passed a chat request on to OpenAI with the app's key. The master key still worked after a restart and a redeploy. With the Anthropic entry above added, `anthropic/` models went to Anthropic and the rest to OpenAI.

The logo is [`litellm_monogram.svg`](https://github.com/BerriAI/litellm/blob/8e455fa16cafadbbad8c3301465bdc7c53c0bd17/litellm/ui/litellm-dashboard/public/assets/logos/litellm_monogram.svg) from the LiteLLM repo.
