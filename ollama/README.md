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

1. Connect from your terminal, and leave it running: `fly sprites proxy -s <sprite> 11434`.
2. In a second terminal, ask the model a question:

   ```sh
   curl http://localhost:11434/api/generate -d '{"model": "gemma3:1b", "prompt": "Why is the sky blue?", "stream": false}'
   ```

3. Point any Ollama client at `http://localhost:11434`, or any OpenAI client at `http://localhost:11434/v1`.

To add a model, run `ollama pull <model>` in the Sprite (`fly sprites console -s <sprite>`).

## Known limits

- **CPU only, so small models.** `gemma3:1b` wrote about 43 tokens a second. Larger models are slower, and a model must fit in the Sprite's 8 GB of memory.
- **One answer at a time.** Four questions sent at once were answered one after the other, in 4 to 16 seconds.
- **Use `fly sprites proxy` for API clients, not the Sprite's URL.** The URL asks for a Fly.io sign-in in a browser, and a token from `fly tokens create org` got 401. Fly.io's docs say that a [Sprites token](https://docs.fly.io/sprites/concepts/services) works there. That wasn't tested.
- Not tested: an upgrade to a later version.

## Troubleshooting

- **`connection refused` on localhost.** The `fly sprites proxy` command isn't running.
- **The model isn't found.** Run `ollama list` in the Sprite, and `ollama pull gemma3:1b` if it's missing.
- **Ollama doesn't answer in the Sprite.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 1 s to create, then 87 s with the model download |

Through `fly sprites proxy`, the model answered on `/api/generate` and on `/v1/chat/completions`. Without a Fly.io sign-in, the Sprite's URL answered 302. A second run of the setup script took 13 s and kept the model.

The logo is [`docs/logo.svg`](https://github.com/ollama/ollama/blob/eaa0a17dfbf61ef062452e45f676c4d8ccc30803/docs/logo.svg) from the Ollama repo.
