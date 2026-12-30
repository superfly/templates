# Ollama

[Ollama](https://ollama.com) runs open AI models on its own computer and answers on an API, its own or an OpenAI-style one at `/v1`. This template runs v0.40.23 on a Sprite, on the CPU, and downloads one small model, `gemma3:1b`.

## Why only a Sprite

Ollama has no sign-in: anyone who reaches it can use it. A Sprite's address is private, so only the organization's admins can reach it. A Machine with a public address would be open to everyone.

## What it creates

- **One Sprite** at the default size: 8 CPUs and 8 GB of memory. `sprite/setup.sh` installs Ollama from its release, starts it as a service and downloads `gemma3:1b` (806 MB).

It asks for nothing.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it.

## First use

1. Connect from your terminal, and leave it running: `fly sprites proxy -o <org> -s <sprite> 11434`.
2. In a second terminal, ask the model a question:

   ```sh
   curl http://localhost:11434/api/generate -d '{"model": "gemma3:1b", "prompt": "Why is the sky blue?", "stream": false}'
   ```

3. Point any Ollama client at `http://localhost:11434`, or any OpenAI client at `http://localhost:11434/v1`.

To add a model, run `ollama pull <model>` in the Sprite (`fly sprites console -o <org> -s <sprite>`).

## Known limits

- **CPU only, so small models.** `gemma3:1b` wrote about 43 tokens a second. Larger models are slower, and a model must fit in the Sprite's 8 GB of memory.
- **One answer at a time.** Four questions sent at once were answered one after the other, in 4 to 16 seconds.
- **Use `fly sprites proxy` for API clients, not the Sprite's URL.** The URL asks for a Fly.io sign-in in a browser, and a token from `fly tokens create org` got 401. On Sprites 2, a token from `fly tokens create sprites -o <org> --sprite <name>=proxy` opens only this Sprite's address, but Ollama answers 403 to a request for any host name but its own, so API clients still need `fly sprites proxy`. On Sprites 1, use `fly sprites proxy` only, because a Sprites token there can run commands in every Sprite and delete it.
- Not tested: an upgrade to a later version.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh`, then run `VERSION=<version> bash setup.sh` in the Sprite. Without `VERSION`, it installs the version in the script. The models stay.
- **Change a setting:** Ollama reads its settings from environment variables. Put them in the line of `setup.sh` that creates the service, and run the script again.
- **Longer context:** on a CPU, Ollama gives a model a context of 4k tokens. Set `num_ctx` in a request, or `OLLAMA_CONTEXT_LENGTH` for every request. A longer context uses more memory.
- **More answers at once:** set `OLLAMA_NUM_PARALLEL`. Each extra answer uses more memory.
- **Turn off cloud models:** models with `cloud` in the tag run on Ollama's servers. Set `disable_ollama_cloud` to `true` in `~/.ollama/server.json`.
- **Models:** `ollama pull <model>` adds one, `ollama ls` lists them, `ollama rm <model>` deletes one, and `ollama run <model>` starts a chat.
- **Back up:** everything Ollama keeps is under `~/.ollama`. Library models download again, and your own models build again from their Modelfiles, so keep those files. A [Sprite checkpoint](https://docs.fly.io/sprites/concepts/checkpoints) saves the whole disk.

## Troubleshooting

- **`connection refused` on localhost.** The `fly sprites proxy` command isn't running.
- **The model isn't found.** Run `ollama list` in the Sprite, and `ollama pull gemma3:1b` if it's missing.
- **Ollama doesn't answer in the Sprite.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | 3 s to create, then 29 s with the model download |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 1 s to create, then 87 s with the model download |

On Sprites 2, `gemma3:1b` answered a prompt. A second run took 8 s and started a new process, and the model stayed. An update to 0.40.25 and back to 0.40.23 each started a new process that reported the right version.

Through `fly sprites proxy`, the model answered on `/api/generate` and on `/v1/chat/completions`. Without a Fly.io sign-in, the Sprite's URL answered 302. A second run of the setup script took 13 s and kept the model.

The logo is [`docs/logo.svg`](https://github.com/ollama/ollama/blob/eaa0a17dfbf61ef062452e45f676c4d8ccc30803/docs/logo.svg) from the Ollama repo.
