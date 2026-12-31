Ask a hard question and come back to a report with its sources. [Local Deep Research](https://github.com/LearningCircuit/local-deep-research) is a free, open source alternative to deep research in OpenAI's ChatGPT and Perplexity, one that you host yourself. It plans the searches, reads the web and academic sources such as arXiv and PubMed, and writes an answer with a citation for each point. You choose the model and the search engines, and the results collect in a library that only you can open.

This template runs Local Deep Research on Fly.io, always on, with an HTTPS address and a disk for your encrypted library, so a long report keeps going after you close the tab.

## What you can do with Local Deep Research

- **Get a cited answer in minutes.** Quick Summary searches, reads and answers, with links you can check.
- **Turn a question into a report.** Ask for a detailed report on a market, a law or a medical topic, and get sections, a table of contents and references.
- **Read the literature faster.** Search arXiv, PubMed and Semantic Scholar together, and let the journal checks flag weak sources.
- **Build a library that grows.** Save the papers and pages a run finds, add your own documents, and ask questions across all of them.
- **Follow a topic.** Subscribe to a subject, and a fresh digest is ready when you sign in each morning.
- **Take it with you.** Export a report as PDF or Markdown, or start research from your own code over the API.

## Local Deep Research compared with other tools

### Local Deep Research vs ChatGPT deep research

Deep research in ChatGPT is polished and needs no setup. It picks from OpenAI's models, and your plan sets how much you can run. Local Deep Research works with models from OpenAI, Anthropic, Google and others, or one you host, and nothing but your own API budget limits the number of reports. Pick ChatGPT if you already pay for it and run a few reports a month. Pick Local Deep Research if you want to choose the model and the sources, and keep the library.

### Local Deep Research vs Perplexity

Perplexity is a hosted answer engine, and it is hard to beat for a quick question. Local Deep Research is for the questions where one search isn't enough. It searches, reads, finds what is missing and searches again. You also see which engines it used and can point it at your own documents.

### Local Deep Research vs GPT Researcher

GPT Researcher is another open source project that writes research reports, and developers like it as a Python library to build on. Local Deep Research is closer to a finished app, with accounts, a searchable library, topic subscriptions and history in the browser. Pick GPT Researcher to put research inside your own product. Pick Local Deep Research to use it yourself, today.

### Local Deep Research vs Vane

Vane, once known as Perplexica, is a self-hosted answer engine. You type a question, it searches the web, and you get a short answer with sources. It is quicker and simpler. Local Deep Research goes further, with long reports, academic sources and a library. Fly.io has a template for both.

## Hosting Local Deep Research on Fly.io

The usual install is a set of containers on your own computer, and the research stops when the computer sleeps. This template runs Local Deep Research from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the library, the reports and the settings. The app gets an HTTPS address, so you can start a run at your desk and read the result on your phone. The model is a service you connect with an API key, so you don't need a graphics card.

## Why run Local Deep Research on Fly.io

- **Close the laptop, keep the research.** Runs take minutes and go on in the background, because the Machine stays on.
- **Your library is encrypted twice.** Each account has its own database, encrypted with that account's password, on a Volume that is encrypted at rest too.
- **Digests are ready when you are.** The server never sleeps, so topic subscriptions run in the background for up to two days after each sign-in.
- **Connect a private model server.** Apps in one Fly.io organization share a private network, so a model you run there doesn't need a public address.

## After you deploy

1. Open the app and register your account right away. Until you close sign-up, anyone who opens the URL can register too.
2. Close sign-up with the command in the deploy's steps.
3. In Settings, add your model provider's API key and pick a search engine.
4. Ask your first question.

The deploy notes below cover updates, backups and more memory for long runs.

## Questions

### Is Local Deep Research free?

Yes. It is open source under the MIT license, with no paid edition. The model provider you connect bills for its usage, some search engines charge for an API key, and Fly.io bills for the server.

### How much does it cost to host Local Deep Research?

{cost} The software costs nothing, so you pay for one Machine and a Volume, plus the model calls. A smaller model for everyday questions keeps the rest low.

### What are the alternatives to Local Deep Research?

Deep research in ChatGPT, Google's Gemini and Perplexity, if you want a hosted service. GPT Researcher, if you want a library for your own code. Vane, if short answers with sources are enough.

### Which search engines can it use?

arXiv, PubMed, Semantic Scholar and Wikipedia need no key. For the whole web, add a key for Tavily, Brave Search or SerpAPI, or connect a SearXNG of your own with the setting in the deploy notes.

### Does it need a GPU?

Not on Fly.io. The writing and thinking happen at the model provider you choose, so the server only runs the searches and the app. If you have a model server elsewhere, connect it through its OpenAI-style API.

### Is my research private?

Your reports, documents and API keys are in a database encrypted with your password, and the project has no telemetry. Your questions still go to the search engines and the model provider you choose. Keep your password safe, because nobody can reset it, not even the server's owner.

### Can my team use it?

Yes. Each person registers an account with a separate, encrypted library. Let everyone sign up first, then close registration.

## Deploy Local Deep Research on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you register, add a model key and ask the question you have been putting off.

## Links

- [Local Deep Research on GitHub](https://github.com/LearningCircuit/local-deep-research)
- [Features](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/features.md)
- [Search engines guide](https://github.com/LearningCircuit/local-deep-research/blob/main/docs/search-engines.md)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
