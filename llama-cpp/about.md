Run an AI model of your own, with no charge for each token and no company reading your prompts. [llama.cpp](https://github.com/ggml-org/llama.cpp) is the free, open source engine that made it practical to run open models on ordinary computers, without a GPU. Many local AI tools are built on it. It comes with a chat page and a server that speaks the same API as OpenAI, so an app made for OpenAI can use your model by changing one address and one key.

This template runs llama.cpp on Fly.io with a small Qwen model from Alibaba, an API key and an HTTPS address. A few minutes after you choose Deploy, you can chat with it or call it from your code.

## What you can do with llama.cpp

- **Chat in private.** Open the chat page, enter your key and talk to a model that runs on your own server.
- **Add AI to an app without a token bill.** Sort support emails, tag products or pull dates out of text, as often as you like, for the cost of the server.
- **Get answers your code can read.** Ask for JSON that follows a schema, and the server makes the model stick to it.
- **Build and test for less.** Develop against your own endpoint, and switch to a larger hosted model when you go live.
- **Try open models.** Thousands on Hugging Face come in GGUF, the format llama.cpp reads. Change one setting and deploy to try another.
- **Use the tools you have.** Editors, chat apps and agent frameworks that accept an OpenAI-style address work with it.

## llama.cpp compared with other tools

### llama.cpp vs Ollama

Ollama makes local models easy, with short commands to download, list and switch between them. llama.cpp is closer to the engine. It gets support for new models and settings early, has its own chat page, and its server can require an API key. Pick Ollama to try many models from the command line. Pick llama.cpp for a small, direct server that you put behind an app. Fly.io has a template for both.

### llama.cpp vs vLLM

vLLM is made for GPUs and for many users at the same time, and it's what you'd choose to serve a large model to thousands of people. llama.cpp is made to run well on whatever you have, including a plain CPU. Pick vLLM when you have GPUs and heavy traffic. Pick llama.cpp for a small model, a few users and a small bill.

### llama.cpp vs the OpenAI API

OpenAI's models are far more capable than any small model on a CPU, and there is no server to think about. You pay for each token, and your text goes to OpenAI. Your own llama.cpp costs the same however many tokens you use, and your text stays on your server. Pick OpenAI for hard questions and long documents. Pick llama.cpp for simple, frequent or private jobs.

## Hosting llama.cpp on Fly.io

You could compile llama.cpp, find a model that fits in memory, work out the settings, and add HTTPS and a key. This template has done that work. It picks a model that suits the server's memory, downloads it from Hugging Face on the first start, and locks the API and the chat page with a key made at launch.

The recommended choice is a VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the model. Its address is public, so your apps can call it from anywhere with the key. The next request starts it again.

If it's only for you, choose the other option: a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Its address is private to your Fly.io organization.

## Why run llama.cpp on Fly.io

- **An API that rests between requests.** The Machine stops when it's idle and starts by itself when your app calls, so you don't pay for a quiet night.
- **The model downloads once.** It stays on the disk, so a restart loads it and doesn't fetch gigabytes again.
- **Close to your app.** Run it in the same region as an app you have on Fly.io, and requests make a short trip.
- **Room to grow.** Change the size to give it more memory or dedicated CPUs, then pick a larger model.

## After you deploy

1. Save the API key from the launch page.
2. Open the chat page and enter the key. The first start downloads the model, so give it a minute.
3. Ask it something short and see how fast it writes.
4. In your app, set the OpenAI base URL to your app's address with `/v1` at the end, and use the key you saved.

If the server was stopped, the first request waits while the model loads. The deploy notes below cover changing the model, updates and larger sizes.

## Questions

### Is llama.cpp free?

Yes. It is open source under the MIT license. The two models this template offers are free too, under the Apache 2.0 license, which allows commercial use.

### How much does it cost to self-host an LLM with llama.cpp?

{cost} There is no charge for the software or for tokens, so the cost is the server, billed by Fly.io for the time it runs. A model needs more memory than most small apps. When the Machine stops, you pay only for its disk and its Volume.

### What are the alternatives to llama.cpp?

Ollama, if you want an easy way to switch models. LocalAI, if you want text, images and speech from one server. vLLM, if you have GPUs and many users. LM Studio, if you want an app on your own computer.

### Can llama.cpp run without a GPU?

Yes, that's what it's known for. Small models answer at a comfortable reading speed on a CPU. Large ones are slow there, so stay with models of a few billion parameters.

### Is a small model good enough?

For sorting, tagging, short summaries, rewriting and simple questions, often yes. For difficult reasoning, long documents or code, use a large hosted model. Test it with your own examples before you decide.

### Does llama.cpp work with OpenAI clients?

Yes. It has the same chat and embeddings routes, so the official OpenAI libraries work once you change the base URL and the key. It also accepts requests in the format of Anthropic's Messages API.

### Which models can I run?

Any model in GGUF format that fits in the server's memory, including versions of Llama, Google's Gemma, Mistral and Qwen. The deploy notes show how to switch.

### Is my data private?

Your prompts and answers stay on your server and aren't sent to a model provider. Every request needs your API key, and the connection uses HTTPS.

## Deploy llama.cpp on Fly.io

Choose Deploy, pick a name, a model and a region, and Fly.io creates the server, its disk and the HTTPS address. A few minutes later you open the chat page, enter your key and talk to a model that's yours.

## Links

- [llama.cpp source on GitHub](https://github.com/ggml-org/llama.cpp)
- [llama.cpp server docs](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- [GGUF models on Hugging Face](https://huggingface.co/models?library=gguf)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [How Machines stop and start](https://docs.fly.io/launch/autostop-autostart)
- [Sprites](https://docs.fly.io/sprites)
