Ollama downloads and runs open models, such as Gemma, with one command each, and serves them through an API. Developers use it to put open models behind their own apps, scripts and coding tools, with an API that also speaks a subset of OpenAI's. It is open source under the MIT license, and when a model runs locally, Ollama doesn't see your prompts.

## What you can do with Ollama

- Chat with an open model from any Ollama client, or call its API from a script with `curl`.
- Point code that already uses an OpenAI client library at Ollama by changing the base URL.
- Make embeddings for semantic search and retrieval with an embedding model.
- Get JSON that follows a schema you give, or let the model call functions you define.
- Build your own model from a Modelfile, with a base model, a system prompt and settings.

## Hosting Ollama on Fly.io

Ollama is one server on port 11434. Each model must fit in memory, and on a CPU that means the computer's own memory. Models live on disk, from hundreds of megabytes to many gigabytes each. The API has no sign-in, so anyone who can reach the port can use it. The server has no chat page: you use a client, a script or the terminal.

This template installs Ollama on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The setup script installs Ollama, starts it as a service and pulls a small Gemma model, so the first question works right away. Ollama runs on the CPU. The Sprite's address stays private, and you reach Ollama through a tunnel from your own computer.

## After you deploy

1. Start the tunnel with `fly sprites proxy` and leave it running. Ollama clients then use `http://localhost:11434`, and OpenAI clients use `http://localhost:11434/v1`.
2. For a quick chat, open a shell with `fly sprites console` and run `ollama run gemma3:1b`. To add a model, run `ollama pull <model>`. `ollama ls` lists the models and `ollama rm` deletes one.
3. Ollama reads its settings from environment variables. On this Sprite they go in the service command that the setup script writes.
4. To update, run the setup script again with the new version.
5. Everything Ollama keeps is under `~/.ollama`. A model from the library downloads again, and your own models rebuild from their Modelfiles, so keep those. A Sprite checkpoint saves the whole disk.

## Why run Ollama on Fly.io

- **An API with no sign-in stays private.** Each Sprite URL is private until you make it public, and a private one asks for a Fly.io sign-in. Ollama isn't open to the internet unless you open it.
- **Models stay downloaded.** A model can take gigabytes. The Sprite keeps them on its disk through every sleep, so a wake doesn't mean a new download.
- **Idle time costs almost nothing.** The Sprite sleeps when nobody uses it, and a sleeping Sprite costs only its stored data.
- **Each Sprite is its own VM.** Ollama runs in a dedicated microVM with hardware isolation, apart from your other apps.

## Questions

### Why can't my app call the Sprite's URL?

Ollama's API has no sign-in, so the URL stays private and asks for a Fly.io sign-in. Connect through `fly sprites proxy` from the computer that runs your app.

### Does it work with OpenAI client libraries?

Yes, with the base URL `http://localhost:11434/v1`. Ollama supports a subset of the OpenAI API, including chat completions.

### Which models can I run?

Any model from Ollama's library that fits in the Sprite's memory. It runs on the CPU: `gemma3:1b` wrote about 43 tokens a second in the template's test, and larger models are slower. On a CPU, Ollama gives a model a 4k-token context by default.

### Can several people use it at once?

By default Ollama answers one request at a time for each model and queues the rest. A setting raises that, and each extra request uses more memory.

### Does Ollama send my prompts to ollama.com?

Not for local models. Only models marked `:cloud` run on Ollama's servers, and a setting turns those off.

## Links

- [Ollama website](https://ollama.com)
- [Ollama source on GitHub](https://github.com/ollama/ollama)
- [Ollama docs](https://docs.ollama.com)
- [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [Ollama FAQ](https://docs.ollama.com/faq)
- [Sprites](https://docs.fly.io/sprites)
