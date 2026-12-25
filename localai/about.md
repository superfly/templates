Get an AI API of your own, with no charge per token and no prompts sent to an AI company. LocalAI is a free, open source server that runs open models and answers in the same format as OpenAI and Anthropic, so apps written for those APIs can use it by changing one address. Think of it as a self-hosted alternative to the OpenAI API, with chat, embeddings, speech and images behind one key.

This template gives you LocalAI on the internet with HTTPS and an API key, ready for you to install a first model from its gallery.

## What you can do with LocalAI

- **Swap out a paid API.** Point your app's OpenAI library at your own address, and use a small open model for tasks such as tagging or short summaries.
- **Search your own documents.** Make embeddings for help articles or notes, and find them by meaning and not only by keyword.
- **Turn speech into text.** Transcribe a recorded meeting with a Whisper model, on your own server.
- **Give an app a voice.** Turn text into speech through the same API.
- **Chat in the browser.** The built-in web page lets you talk to a model and give it files to read, with no code.
- **Pick models from a gallery.** Browse hundreds of open models and install one with a click.

## LocalAI compared with other tools

### LocalAI vs the OpenAI API

OpenAI's models are far more capable than anything that runs on a small server, and you pay for each token. LocalAI runs smaller open models at a cost that doesn't grow with each call, and the text stays with you. Pick OpenAI for hard reasoning and long documents. Pick LocalAI for simple, frequent or private jobs. Many apps use both.

### LocalAI vs Ollama

Ollama, which has a Fly.io template too, is the simplest way to run a text model, and most AI tools know it by name. It has no API key and no web page of its own. LocalAI handles more kinds of model, has both, and can sit on a public address. Pick Ollama for a private helper on one developer's computer. Pick LocalAI for an API that your apps can reach from anywhere.

### LocalAI vs LM Studio

LM Studio is a desktop app for the computer in front of you, with a friendly way to find and try models. LocalAI is a server that other programs call. Pick LM Studio to explore models on a strong laptop. Pick LocalAI when an app or a teammate needs to use the model too.

### LocalAI vs vLLM

vLLM is made for speed on graphics cards, with many users at the same time. LocalAI is made to run almost anywhere, and it runs on a plain CPU here. Pick vLLM for a busy product with GPUs to feed. Pick LocalAI for a small service that costs little to keep.

## Hosting LocalAI on Fly.io

Setting up a model server alone means picking the right image, finding disk space for models, adding HTTPS and making sure strangers can't use it. This template has those done. LocalAI runs on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for models, settings and chats. The launch makes the API key, and both the web page and the API ask for it.

It runs on the CPU and has memory for small models. When you want a larger one, you change the size of the Machine and keep everything on the disk.

## Why run LocalAI on Fly.io

- **Pay for the hours you use.** The Machine stops when requests stop and starts again on the next one.
- **Download a model once.** Models stay on the Volume through stops and updates.
- **A real address for your apps.** HTTPS is on from the start, so your website's server, a script or another app can call it.
- **Grow when you need to.** More memory and more disk are a change of settings, not a move to a new server.
- **Your data stays put.** The model runs on the same Machine that holds your files, in the region you pick.

## After you deploy

1. Open the app and sign in with the API key from the launch.
2. Under Models, install a small one, such as Alibaba's Qwen in its smallest size. Keep the tab open until it finishes.
3. Say hello on the chat page.
4. Point your app at your address with `/v1` on the end, and use the same key. Keep the key on a server, never in a web page or a phone app, because it also controls the settings.

The deploy notes below cover updates, backups, larger models and separate accounts for people.

## Questions

### Is LocalAI free?

Yes. It is open source under the MIT license, with no paid edition and no charge per token. Each model has its own license, so check it before commercial use. No model company sends you a bill, and Fly.io bills the server.

### How much does it cost to self-host LocalAI?

The software costs nothing, so the cost is the server: here, one Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The Machine stops when nobody uses it, so a quiet month costs less than a busy one.

### What are the alternatives to LocalAI?

Ollama and llama.cpp, for a simpler server for text models, and both have a Fly.io template. LM Studio or Jan, for a desktop app. vLLM, for GPUs and heavy traffic. OpenRouter, if you want many models through one key and don't mind a hosted service.

### Can LocalAI run without a GPU?

Yes, and that is how it runs here. A small model answers quickly on a CPU. Big models need more memory and patience, and the largest need graphics cards that this template doesn't use.

### Does LocalAI work with the OpenAI SDK?

Yes. Change the base URL to your server and use your LocalAI key and a model you installed. The rest of your code stays the same for the features the model supports.

### Is LocalAI private?

Yes, for models that run on your server: prompts, files and answers stay there. The chat page can also search the web, which sends those searches out, and you can turn that off in the settings.

### Can several people use one LocalAI server?

Yes. Anyone with the API key can use it, and that key also controls the settings, so share it with care. For a team, turn on accounts and invite people, as the deploy notes show.

### Which model should I start with?

A small one, such as Qwen or Gemma in the smallest size. It installs fast and shows you that everything works. Then try the next size up, and stop when the answers are good enough or the server runs out of memory.

## Deploy LocalAI on Fly.io

Choose Deploy, pick a name and a region, and save the API key that the launch shows. A few minutes later you can install a model and call your own AI API from any app you have.

## Links

- [LocalAI website](https://localai.io)
- [Set up models](https://localai.io/docs/models/setting-up-models/)
- [Accounts and API keys](https://localai.io/docs/administration/authentication/)
- [LocalAI source on GitHub](https://github.com/mudler/LocalAI)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
