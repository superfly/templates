LocalAI is an open source server that runs open AI models on your own machine, behind an API in the OpenAI and Anthropic formats. Developers use it to give apps a private model without paying for each token. This template runs it on CPU, with no GPU.

## What you can do with LocalAI

- Point an app that uses the OpenAI SDK at your own server by changing its base URL and key.
- Install a model from the built-in gallery, or import one from a Hugging Face link.
- Make embeddings for search over your own documents.
- Turn recordings into text with a Whisper model, or text into speech.
- Chat with a model in the browser and give it files to read.

## Hosting LocalAI on Fly.io

LocalAI is a small core that downloads an engine, which it calls a backend, for each kind of model you install. Memory sets the limit: the whole model has to fit, plus room for the conversation. LocalAI's docs suggest free disk space of 2 to 3 times a model's size for its download.

This template runs LocalAI on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for models, backends, settings and chats. It starts with no model and enough memory for one of about 1 billion parameters.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and sign in with the API key (`fly ssh console -C "printenv LOCALAI_API_KEY"` prints it).
2. Under Models > Explore, install a small model, such as Alibaba's `qwen3-0.6b`. Keep that tab in view until it finishes, because without requests the Machine can stop in the middle of a download.
3. Point your client at `https://<app>.fly.dev/v1`, with the API key and the model's name.
4. For a bigger model, raise `memory` under `[[vm]]` in `fly.toml`, and `size` if the deploy refuses it, then run `fly deploy`. To grow the disk, run `fly volumes extend <volume id> -s <size in GB>` (`fly volumes list` shows the ID). A Volume can't shrink again.
5. Before an update, run `fly volumes snapshots create <volume id>`, and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes one every day and keeps each for 5 days. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. You update backends in the web UI.

## Why run LocalAI on Fly.io

- **Models download once.** They stay on the Volume through stops and updates.
- **You pay for compute while you use it.** The Machine stops when requests stop, and costs only storage until the next one. The first answer after a stop waits while the model loads.
- **Chats and files stay on your disk.** They are on a Volume encrypted at rest, and the model runs on the same Machine.

## Questions

### Who can use my LocalAI server?

Only someone with the API key, but that key is an admin key. Its holder can change settings, delete models and let a chat run commands on the Machine. For separate accounts, set `LOCALAI_AUTH = "true"` and `LOCALAI_REGISTRATION_MODE = "invite"` in `[env]`, deploy, and register at once, because the first account becomes the admin. Without the second setting, anyone who finds the address can register. Accounts don't see earlier chats, and the API key stays an admin key.

LocalAI allows five sign-ins a minute for all visitors together, so a stranger can block the sign-in page, but not the API.

### Do my prompts leave the server?

Not for a model that runs in LocalAI itself. In the web UI, a chat can also search the web or open pages, which sends those searches out. An admin can turn off both tools in the settings.

### Is LocalAI free?

Yes, under the MIT license. Fly.io bills the Machine while it runs, and the Volume. Each model has a license of its own, so check it before commercial use.

## Links

- [LocalAI website](https://localai.io)
- [LocalAI source on GitHub](https://github.com/mudler/LocalAI)
- [Set up models](https://localai.io/docs/models/setting-up-models/)
- [Accounts and API keys](https://localai.io/docs/administration/authentication/)
- [Runtime errors](https://localai.io/docs/reference/runtime-errors/)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
