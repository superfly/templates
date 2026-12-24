Ollama downloads and runs open models, such as Google's Gemma, with one command each, and serves them through an API that also speaks a subset of OpenAI's. Developers use it to put open models behind their own apps and scripts. It is open source under the MIT license, and when a model runs locally, Ollama doesn't see your prompts. This template suits one developer, who reaches it through a tunnel.

## What you can do with Ollama

- Chat with an open model from any Ollama client, or call its API from a script with `curl`.
- Point code that already uses an OpenAI client library at Ollama by changing the base URL.
- Make embeddings for semantic search with an embedding model such as `nomic-embed-text`.
- Get JSON that follows a schema you give, or let a model that supports tools, such as `qwen3`, call functions you define.
- Build your own model from a Modelfile, with a base model, a system prompt and settings.

## Hosting Ollama on Fly.io

Ollama is one server on port 11434. Each model must fit in memory, and on a CPU that means the computer's own memory. Models live on disk, from hundreds of megabytes to many gigabytes each. The API has no sign-in, so anyone who can reach the port can use it. The server has no chat page: you use a client, a script or the terminal.

This template installs Ollama on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup script starts Ollama as a service and pulls Google's small `gemma3:1b`, so the first question works right away. Ollama runs on the CPU. The Sprite's address stays private, and you reach Ollama through a tunnel from your own computer.

## After you deploy

1. Start the tunnel with `fly sprites proxy -s <sprite> 11434` and leave it running. Ollama clients then use `http://localhost:11434`, and OpenAI clients use `http://localhost:11434/v1`.
2. For a quick chat, open a shell with `fly sprites console -s <sprite>` and run `ollama run gemma3:1b`. `ollama pull <model>` adds a model, `ollama ls` lists them and `ollama rm` deletes one.
3. Copy the setup script from this page into the Sprite as `setup.sh`. Ollama reads its settings from environment variables: put them in the line that creates the service.
4. To apply that change, or to update, run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script.
5. Everything Ollama keeps is under `~/.ollama`. A model from the library downloads again, and your own models rebuild from their Modelfiles, so keep those. A Sprite checkpoint saves the whole disk.

## Why run Ollama on Fly.io

- **An API with no sign-in stays private.** A Sprite's URL is private until you make it public, so Ollama isn't open to the internet unless you open it.
- **Models stay downloaded.** The Sprite keeps them on its disk through every sleep, so a wake doesn't mean downloading gigabytes again.
- **Idle time costs almost nothing.** The Sprite sleeps when nobody uses it, and a sleeping Sprite costs only its stored data.

## Questions

### Why can't my app call the Sprite's URL?

The URL is private and asks for a Fly.io sign-in, because Ollama's API has none. Connect through `fly sprites proxy` from the computer that runs your app.

### Which models can I run?

Models that fit in the Sprite's memory. It runs on the CPU, so it suits small models such as `gemma3:1b`, and larger ones are slower. `gemma3:4b` runs too.

### How do I raise the context length?

On a CPU, Ollama gives a model a 4k-token context. Set `num_ctx` in one request, or `OLLAMA_CONTEXT_LENGTH` in the service line for every request. A longer context uses more memory.

### Can several people use it at once?

By default Ollama answers one request at a time for each model and queues the rest. `OLLAMA_NUM_PARALLEL` raises that, and each extra request uses more memory.

### Does Ollama send my prompts to ollama.com?

Not for local models. Only models with `cloud` in the tag run on Ollama's servers. To turn them off, set `disable_ollama_cloud` to `true` in `~/.ollama/server.json`.

## Links

- [Ollama website](https://ollama.com)
- [Ollama source on GitHub](https://github.com/ollama/ollama)
- [Ollama docs](https://docs.ollama.com)
- [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [Ollama FAQ](https://docs.ollama.com/faq)
- [Sprites](https://docs.fly.io/sprites)
