# LocalAI

[LocalAI](https://localai.io) runs open models for chat, embeddings, speech and images on CPU, behind an OpenAI-compatible API. You install models from its gallery in the web UI. This template runs the official CPU image, version 5.2.0.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when idle and starts on the next request.
- **One volume:** 10 GB at `/data`, for models, backends, settings and generated files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **A generated secret:** `LOCALAI_API_KEY`. The web UI and every API call need it.

## Monthly cost

About $1.50 a month for the volume while the Machine is stopped. Running all month, the Machine adds $13.39 in Ashburn (`iad`).

## First sign-in

1. Save the API key that the launch shows.
2. Open the app and sign in with the key.
3. Open **Models** and install a small model. `qwen3-0.6b` (about 460 MB) answers in under a second on this Machine.
4. Point your OpenAI client at `https://<app>.fly.dev/v1`, with the API key as the key and the model's name as the model.

## Known limits

- **Model size:** 2 GB of memory fits models of about 1B parameters. For larger models, run `fly scale vm performance-2x -a <app>` (4 GB) and extend the volume.
- **Slow first answer:** after the Machine starts, the first answer took about 40 to 50 seconds while LocalAI loaded its backend and the model. Later answers took under a second.
- **CPU only.** This image has no GPU support.
- **One Machine only.** Models and settings are on one volume.
- Not tested: speech, images and an upgrade.

## Troubleshooting

- **401 from the API.** Send the key as `Authorization: Bearer <key>`.
- **"no model found" when installing by API.** Use the gallery's full name, such as `Official model library@qwen3-0.6b`, or install from the web UI.
- **The Machine runs out of memory.** The model is too big for 2 GB. Pick a smaller model or a bigger Machine.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 46 s |

Without the key, or with a wrong key, the API answered 401. `qwen3-0.6b` installed from the gallery in 49 seconds and answered a chat. The model survived a restart and a redeploy. Four clients chatting for 60 seconds got 89 answers, all 200, and left 518 MB of 1,971 MB free. From stopped, the first chat answered in 53 seconds.

The logo is [`core/http/static/favicon.svg`](https://github.com/mudler/LocalAI/blob/238b1cbdb5d3c60cb33e62f3afef347c520a6921/core/http/static/favicon.svg) from the LocalAI repo.
