# llama.cpp

[llama.cpp](https://github.com/ggml-org/llama.cpp) runs open AI models on CPU. Its `llama-server` has a chat page and an OpenAI-style API (`/v1/chat/completions`), so apps that talk to OpenAI can use your own model instead. This template runs release v1.2.0 (build b13368), on a Machine or on a Sprite, with a small Qwen model from Hugging Face.

## Which target

| | Machine (recommended) | Sprite |
|---|---|---|
| Good for | Apps that call the API | One person chatting |
| When nobody uses it | Stops, and starts on the next request | Sleeps, and keeps the model on its disk |
| Address | Public, every request needs the API key | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users` |

## What it creates

- **Machine:** one `shared-cpu-4x` with 4 GB, from the official server image. A 10 GB volume at `/models` keeps the downloaded model, so it downloads once.
- **Sprite:** one Sprite at the default size. `sprite/setup.sh` installs the same build from the release files and starts it as a service. The model is in `~/llama-data/models`.
- **Two inputs:** the model (Qwen3 1.7B or Qwen3.5 0.8B, both Apache-2.0) and the API key, generated if you leave it empty.

## Monthly cost

- **Machine:** at most $28.29 in Ashburn (`iad`): $26.79 for the Machine if it runs all month, and $1.50 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $1.64 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).
- **Sprite:** billed for the CPU and memory it uses while awake. Answering uses all its CPUs, so a busy hour costs more than an idle one. Asleep, it pays only for the disk.

## First sign-in

1. Save the API key from the deploy's steps. On a Machine, read it later with `fly ssh console -a <app> -C "printenv LLAMA_API_KEY"`.
2. Open the chat page. The first start downloads the model, about 1 minute for Qwen3 1.7B. The page asks for the API key and keeps it in the browser.
3. From your apps, use `https://<app>.fly.dev/v1` as the OpenAI base URL and the API key as the key: `curl https://<app>.fly.dev/v1/chat/completions -H "Authorization: Bearer <key>" -H "Content-Type: application/json" -d '{"messages":[{"role":"user","content":"Hello"}]}'`

To change the model on a Machine, set another Hugging Face GGUF repo and deploy: `fly secrets set LLAMA_ARG_HF_REPO=ggml-org/Qwen3.5-4B-GGUF:Q4_K_M -a <app>`. A bigger model needs more memory than 4 GB.

## Known limits

- **Shared CPUs are fast in bursts and slow under steady load.** One chat at a time got about 26 tokens a second. Four clients asking without a pause for a minute drained the CPU quota: answers then took 45 to 100 seconds, and two of 34 timed out at 120 seconds. For steady use by an app, use `size = "performance-2x"` (about $66 a month always on).
- **4 GB is the smallest size that works with Qwen3 1.7B.** It had 1.8 GB free under load. At `shared-cpu-2x` with 2 GB, one short chat timed out with 180 MB free.
- **Two chats run at once** (`LLAMA_ARG_N_PARALLEL`), with 8,192 tokens of context between them (`LLAMA_ARG_CTX_SIZE`). More requests wait their turn.
- **The first request after the Machine stops waits** while it starts and loads the model, about 15 seconds.
- **No GPU.** Models over a few billion parameters are slow on CPU.
- Not tested: Qwen3.5 0.8B, image input, and an upgrade on a Machine.

## Update and back up

- **After a dashboard launch of a Machine,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update a Machine:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The model stays on the volume.
- **Update a Sprite:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<build> bash setup.sh`, with a build such as `b13368`. Without `VERSION`, it installs the build in the script. It keeps the model and the API key.
- **Back up:** nothing to copy but the API key. The model downloads again from Hugging Face, and the chat page keeps its chats in your browser.
- **Change the model or the API key:** on a Machine, run `fly secrets set LLAMA_ARG_HF_REPO=<repo>:<quant> -a <app>`, or set `LLAMA_API_KEY` the same way. On a Sprite, edit `~/llama-data/settings.env`, then run `sprite-env services restart http`.

## Troubleshooting

- **401 on every request.** The API key is missing or wrong. Send it as `Authorization: Bearer <key>`.
- **503 `Loading model`.** The model is still downloading or loading. Wait a minute.
- **The Machine restarts while answering.** It ran out of memory: choose a smaller model or raise `memory` in `fly.toml`.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 5 s to create, then 17 s with the Qwen3.5 0.8B download |
| Machine | Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | `iad` | 55 s, with the model download |
| Sprite | Dec 17, 2026 | v0.5.37, with `fly launch --template` from a development build | chosen by Sprites | 24 s, with the model download |

On Sprites 2, a request without the API key got 401 and a chat request with it got 200. A second run took 8 s and started a new process. An update to build b13842 and back to b13368 each started a new process that reported the right build.

On both targets, a request with no key got 401, and the generated key got an answer from Qwen3 1.7B. On the Machine, a wrong key got 401, and the key and the model stayed through a restart and a redeploy, with no second download. On the Sprite, a second run of `setup.sh` kept the key and the model.

The logo is [`ui/lib/ui/static/favicon.svg`](https://github.com/ggml-org/llama.cpp/blob/7b923e60af99239b876f33c192b736623ab573cf/ui/lib/ui/static/favicon.svg) from the llama.cpp repo.
