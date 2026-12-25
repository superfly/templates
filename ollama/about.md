Run open AI models on a server of your own, and stop counting tokens. Ollama downloads models such as Google's Gemma or Alibaba's Qwen with one command and answers on an API, so your code can use a private model in place of OpenAI's or Anthropic's. Developers pick it because it is free, works with almost every AI tool, and sends no prompt to a model company.

This template gives you Ollama on a computer in the cloud that isn't your laptop: installed, running, private to you, and with a first small model ready to answer.

## What you can do with Ollama

- **Build an AI feature without a bill per call.** Point the OpenAI library at Ollama's address and test all day against a small model.
- **Keep sensitive text to yourself.** Summarize support tickets or sort private notes with a model that runs on your own server.
- **Make embeddings for search.** Turn your documents into vectors with an embedding model, and build semantic search on top.
- **Get clean data out of text.** Give Ollama a JSON schema, such as name, date and total, and it returns answers in that shape.
- **Try new open models quickly.** Pull one, ask it ten questions, and delete it if you don't like it. Your laptop's disk and fan stay out of it.
- **Make a model your own.** Save a system prompt and settings as a named model, and use it from every script.

## Ollama compared with other tools

### Ollama vs ChatGPT

OpenAI's ChatGPT is a finished app with very large models behind it. Ollama is an engine for open models that you call from your own tools, and the small models that suit a CPU know less and reason less. Pick ChatGPT for hard questions and everyday help. Pick Ollama for private text, for experiments, and for simple jobs you run many times.

### Ollama vs LM Studio

LM Studio is a polished desktop app: you browse models, download one and chat, all on the computer in front of you. Ollama is a server with a command line, made to be called by other programs. Pick LM Studio if you want a chat window on a strong laptop. Pick Ollama if you want an API that your code and your other apps can use.

### Ollama vs LocalAI

LocalAI, which has a Fly.io template too, covers more kinds of model behind one API, such as speech and images, and has a web page and an API key. Ollama does less and is quicker to learn, and more tools support it by name. Pick LocalAI if you want one server for text, sound and pictures, or an address your apps can call from anywhere. Pick Ollama for text models and the shortest path to a first answer.

### Ollama vs vLLM

vLLM is built to serve one model to many people at once, usually on strong graphics cards. Ollama is built for one person or a small job. Pick vLLM for a product with heavy traffic. Pick Ollama to develop, test and automate.

## Ollama's cloud or self-hosting

Ollama also sells a cloud that runs large open models for you, billed by usage or by subscription ([plans](https://ollama.com/pricing)). It is the way to use a model far too big for your own computer. Running Ollama yourself means no charge per token and prompts that stay on your server, with smaller models. Doing that well usually means a spare computer, an install, a service that restarts, and a way to keep strangers out. This template sets them up.

## Hosting Ollama on Fly.io

Ollama has no password. Anyone who can reach its port can use it, so a server set up in a hurry can end up open to the whole internet. This template avoids that from the start. It installs Ollama on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The address is private, and you reach Ollama through a tunnel from your own computer, so to your code it looks like Ollama runs on `localhost`.

The template also downloads Gemma, a small model from Google that runs well without a graphics card. There is nothing to fill in before you choose Deploy.

## Why run Ollama on Fly.io

- **Private by default.** Only the admins of your Fly.io organization can reach it, so an API with no password isn't a problem.
- **It costs almost nothing while you sleep.** The Sprite sleeps when you stop using it and wakes when you come back.
- **Models stay downloaded.** The disk keeps them through every sleep, so you download each one once.
- **Your laptop stays cool.** The model uses the Sprite's memory and processors, and your battery lasts.
- **Nothing to undo.** Break something, and you delete the Sprite and deploy another. Your own computer never changed.

## After you deploy

1. Start the tunnel with the one command from the deploy notes, and leave it running.
2. Send a first question to `http://localhost:11434` from a script or any Ollama app.
3. Change the base URL in code that uses the OpenAI library to `http://localhost:11434/v1`.
4. Pull a second model from the [Ollama library](https://ollama.com/library) and compare the two.

The deploy notes below cover the tunnel, updates, adding models and settings.

## Questions

### Is Ollama free?

Yes. It is open source under the MIT license, and the models you run yourself have no charge per token. Each model has its own license, so check it before you sell something built on one. No model company sends you a bill, and Fly.io bills the server.

### How much does it cost to self-host Ollama?

The software costs nothing, so the cost is the server: here, one Sprite, billed by Fly.io for the time it is awake and the data it keeps. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Ollama?

LM Studio and Jan, for a desktop app. LocalAI and llama.cpp, for a server you run yourself, and both have a Fly.io template. vLLM, for heavy traffic on graphics cards. OpenRouter, if you want open models without running any.

### Which models can I run with Ollama?

Small open models do best here: Google's Gemma, Alibaba's Qwen, Meta's Llama and the small versions of DeepSeek. One command downloads each one, and a model must fit in the Sprite's memory.

### Can Ollama run without a GPU?

Yes. Here it runs on the CPU, which suits small models such as Gemma's smaller sizes. Larger models work as long as they fit in memory, but they answer more slowly.

### Does Ollama have an API?

Yes, and that is its strong point. It has its own API and one in OpenAI's format, so most AI libraries and apps work with it after you change the address.

### Is Ollama private?

Yes, for models that run on your server: the prompts and answers stay there. Models with `cloud` in their name are the exception, because they run on Ollama's servers. The deploy notes show how to turn those off.

### Can I use Ollama from a website or a phone app?

Not with this template directly, because the address is private on purpose. It is made for one developer and the tools on that developer's computer. For an API that your website's server can call with a key, use the LocalAI or llama.cpp template.

## Deploy Ollama on Fly.io

Choose Deploy, and Fly.io creates the Sprite, installs Ollama and downloads the first model. There are no fields to fill in. Start the tunnel, ask why the sky is blue, and you have a model of your own.

## Links

- [Ollama website](https://ollama.com)
- [Ollama docs](https://docs.ollama.com)
- [Ollama model library](https://ollama.com/library)
- [OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [Ollama source on GitHub](https://github.com/ollama/ollama)
- [Sprites](https://docs.fly.io/sprites)
