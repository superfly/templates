# LocalAI

[LocalAI](https://localai.io) runs open models for chat, embeddings, speech and images on CPU, behind an OpenAI-compatible API. You install models from its gallery in the web UI. This template runs the official CPU image, version 5.3.1.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when idle and starts on the next request.
- **One volume:** 10 GB at `/data`, for models, backends, settings and generated files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A generated secret:** `LOCALAI_API_KEY`. The web UI and every API call need it.

## Monthly cost

About $1.50 a month for the volume. Running all month, the Machine adds $13.39 in Ashburn (`iad`). While it is stopped, you pay only for the volume and for the Machine's own disk, about $1.65 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

1. Save the API key that the launch shows.
2. Open the app and sign in with the key.
3. Open **Models** and install a small model. `qwen3-0.6b` (about 460 MB) answers in under a second on this Machine.
4. Point your OpenAI client at `https://<app>.fly.dev/v1`, with the API key as the key and the model's name as the model.

## Known limits

- **Model size:** 2 GB of memory fits models of about 1B parameters. For larger models, run `fly scale vm performance-2x -a <app>` (4 GB) and extend the volume.
- **Slow first answer:** after the Machine starts, the first answer took about 40 to 50 seconds while LocalAI loaded its backend and the model. Later answers took under a second.
- **Constant chat uses up the CPU.** The Machine's shared CPUs have a burst balance. Four clients that chatted for two minutes without a pause used it up, and then answers took more than a minute. For steady use, pick a `performance` Machine.
- **CPU only.** This image has no GPU support.
- **One Machine only.** Models and settings are on one volume.
- **A deploy doesn't upgrade the backends.** They stay on the volume. After you move to a new version, open **Backends** in the web UI and install the upgrades it shows.
- **Sign-in limits are per visitor address.** Each gets 5 tries a minute in the web UI. `LOCALAI_TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that LocalAI finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- Not tested: speech and images.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Then open **Backends** in the web UI and install the upgrades it shows.
- **Read the API key:** open the app, so the Machine runs, then run `fly ssh console -C "printenv LOCALAI_API_KEY"`.
- **Keep the tab open while a model installs.** Without requests, the Machine can stop in the middle of a download.
- **A larger model:** raise `memory` under `[[vm]]` in `fly.toml`, and `size` if the deploy refuses it, then run `fly deploy`. The whole model must fit in memory.
- **More disk:** run `fly volumes extend <volume id> -s <size in GB>`. A volume can't shrink again. LocalAI's docs suggest free space of 2 to 3 times a model's size for its download.
- **Separate accounts:** set `LOCALAI_AUTH = "true"` and `LOCALAI_REGISTRATION_MODE = "invite"` under `[env]`, deploy, and register at once, because the first account becomes the admin. Without the second setting, anyone who finds the address can register. Accounts don't see earlier chats.
- **The API key is an admin key.** Its holder can change settings, delete models and let a chat run commands on the Machine, also after you turn on accounts.

## Troubleshooting

- **401 from the API.** Send the key as `Authorization: Bearer <key>`.
- **"no model found" when installing by API.** Use the gallery's full name, such as `Official model library@qwen3-0.6b`, or install from the web UI.
- **The Machine runs out of memory.** The model is too big for 2 GB. Pick a smaller model or a bigger Machine.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 41 s |

Without the key, or with a wrong key, the API answered 401. `qwen3-0.6b` installed from the gallery in 44 seconds and answered a chat. The model survived a restart, a redeploy and an upgrade from 5.2.0. Four clients chatting for 60 seconds got 52 answers, all 200, and left 342 MB free. After a restart, the first chat answered in 43 seconds.

On Dec 24, one address entered wrong keys until it was refused. The right key still worked from another address, and a faked address header didn't get around the limit.

The logo is [`core/http/static/favicon.svg`](https://github.com/mudler/LocalAI/blob/238b1cbdb5d3c60cb33e62f3afef347c520a6921/core/http/static/favicon.svg) from the LocalAI repo.
