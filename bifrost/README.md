# Bifrost

[Bifrost](https://www.getmaxim.ai/bifrost) is an AI gateway. Your apps call one OpenAI-compatible endpoint, and Bifrost sends each request to OpenAI, Anthropic, Gemini or another provider with your keys. Virtual keys let you give each app its own key, budget and allowed models. This template runs the official image, version 2.9.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB. It stops when idle and starts on the next request.
- **One volume:** 1 GB at `/app/data`, for the config database, provider keys and request logs. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:**
  - `BIFROST_SETUP_TOKEN`: creating the first admin account needs it. It stops working once the admin exists.
  - `BIFROST_ENCRYPTION_KEY`: Bifrost encrypts provider keys in its database with it. Don't change it, or the stored keys can't be read.

## Monthly cost

About $0.15 a month for the volume. Running all month, the Machine adds $6.70 in Ashburn (`iad`). While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.21 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Provider usage is billed by each provider.

## First sign-in

1. Save the setup token that the launch shows.
2. Open the app, enter the setup token, and create the admin account. The password needs an uppercase letter and a special character.
3. Under **Model Providers**, add a provider and its API key.
4. Under **Virtual Keys**, create a key, allow the provider and its models, and copy the key.
5. Point your OpenAI client at `https://<app>.fly.dev/v1` and use the virtual key as the API key. Name models as `provider/model`, such as `openai/gpt-4o-mini`.

Until the admin exists, every management call needs the setup token. Calls to `/v1` always need a virtual key.

## Known limits

- **Cold start:** the first request after the Machine stops takes about 35 seconds. To keep it on, set `min_machines_running = 1` and `auto_stop_machines = "off"` in `fly.toml` and deploy again.
- **One Machine only.** The databases are SQLite on one volume.
- **512 MB is not enough.** At 512 MB the Machine ran out of memory on its second start.
- Not tested: a real completion through a provider, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Save the encryption key:** with the app open, run `fly ssh console -C "printenv BIFROST_ENCRYPTION_KEY"`. Without it, a restored database can't read its provider keys.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes a snapshot every day and keeps each one for 5 days. Going back to an old image doesn't undo database changes.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Prompts in the logs:** Bifrost keeps prompts and answers for a year. To change that, set Disable Content Logging or Log Retention Days under Observability > Logs Settings.
- **The admin password:** use a long random one and save it. Bifrost doesn't limit guesses and has no reset link.
- **Budgets:** requests that are already running still finish, so a key can go a little over. Calls to a model that Bifrost has no price for don't count, so set a rate limit too.
- **A private model server:** turn on Allow Private Network for that provider, and Bifrost can reach another app of your organization over the private network.

## Troubleshooting

- **"virtual key is required"** The client sent no key. Use a virtual key, not the provider's key.
- **"Provider is not allowed" or "Model is not allowed"** Edit the virtual key and allow that provider and its models.
- **"no keys found for provider"** The provider key is wrong, or the provider has no model by that name.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 51 s |

The setup token created the admin; a wrong token got 403, and the token stopped working after the admin existed. Calls to `/v1` with no key or a wrong key got 401. With a virtual key and a test provider key, Bifrost sent the request on to OpenAI, which refused the test key. The admin, provider and virtual key survived a restart and a redeploy. 26 requests a second for 60 seconds through the virtual key left 362 MB of 965 MB free.

The logo is [`.github/assets/bifrost-logo.png`](https://github.com/maximhq/bifrost/blob/b87ffc62b8d40d4f3128189f620f639fb0f5d824/.github/assets/bifrost-logo.png) from the Bifrost repo, scaled to 512 px.
