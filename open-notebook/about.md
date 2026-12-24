Turn a pile of papers, videos and web pages into notes you can question, search and even listen to. Open Notebook is a free, open source alternative to Google's NotebookLM, now called Gemini Notebook, that you host yourself. Add your sources, chat with them, keep the good answers as notes, and make a podcast that explains it all on your way to work. You choose the AI models, from Anthropic, OpenAI, Google and many other providers, and your library stays on your own server.

This template runs Open Notebook on Fly.io with its database, its background worker and a password already set up. You add an API key and your first source.

## What you can do with Open Notebook

- **Read less and find more.** Add twenty papers and ask what they disagree on. Answers cite the sources they used, so you can check them.
- **Mix every kind of source.** PDFs, web pages, YouTube videos, audio files and your own text can sit in the same notebook.
- **Listen to your research.** Make a podcast from a notebook with one to four speakers, and edit who they are and how they talk.
- **Run the same analysis on everything.** Set up a transformation, such as "list the methods and the sample size", and apply it to each new source.
- **Search by meaning.** Look for an idea across all your notebooks, not only for the exact words.
- **Decide what the AI sees.** Choose which sources and notes go into each chat, so a private one stays out.

## Open Notebook compared with other tools

### Open Notebook vs NotebookLM

Google's NotebookLM, now Gemini Notebook, is easy to start, needs no API key and has a free tier. It uses Google's models, keeps your sources in your Google account, and limits how many you can add to a notebook. Open Notebook lets you pick the model, puts no limit on sources, and gives you more say over the podcast's speakers. Pick Google's for the quickest start. Pick Open Notebook when the research is private or you want a different model.

### Open Notebook vs AnythingLLM

AnythingLLM is built for asking questions about a set of documents, with agents and accounts for a team. Open Notebook is built for one person's research, with notes, summaries and podcasts next to the chat. Pick AnythingLLM for a shared company knowledge base. Pick Open Notebook for studying a subject. Fly.io has a template for both.

### Open Notebook vs Obsidian or Notion

Obsidian and Notion are where many people keep finished notes, and they're better places to write. Open Notebook does the step before that, reading the sources and pulling out what matters. Plenty of people use both, and copy the best notes across.

## Hosting Open Notebook on Fly.io

Open Notebook has four parts: the web page, an API, a worker that reads sources and makes podcasts, and a SurrealDB database. Set up by hand, they each need starting, connecting and keeping alive, along with a key that encrypts your saved API keys.

This template installs all four on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The launch creates your password, and the setup makes the encryption key and the database password for you. The database isn't reachable from outside, and the HTTPS address opens only for people in your Fly.io organization.

## Why run Open Notebook on Fly.io

- **Private research stays private.** A visitor needs access to your Fly.io organization, and then the app's own password.
- **One disk for everything.** The database, your files and your podcasts sit together on the Sprite's disk and survive every sleep.
- **Four services, nothing to manage.** The Sprite starts them in the right order each time, so you never see a container file.
- **Made for bursts.** Research comes in sessions. The Sprite sleeps between them, and a sleeping Sprite costs only its stored data.

## After you deploy

1. Save the password from the launch page, then open the app and sign in.
2. Open Models, add your AI provider's API key, and choose a language model and an embedding model. The embedding model powers the search. Add a speech-to-text model if you have audio or video files.
3. Create a notebook and add a source, such as a PDF or a link.
4. Ask a question about it, and save a good answer as a note.

Keep the page open while a long podcast or a big source is in progress. The deploy notes below cover updates, backups and the encryption key.

## Questions

### Is Open Notebook free?

Yes. It is open source under the MIT license, with no paid edition. You pay your AI provider for the models you use, and Fly.io for the server.

### How much does it cost to self-host Open Notebook?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to Open Notebook?

Google's Gemini Notebook, if you want a hosted service. AnythingLLM or Open WebUI, if you want a self-hosted AI app for a team. Zotero, if you mainly need to collect and cite papers.

### Can Open Notebook make podcasts like NotebookLM?

Yes. It writes a script from your sources and reads it with the voices you choose, for one to four speakers. You need a text-to-speech provider for the voices, such as OpenAI, ElevenLabs or Google.

### Which AI model should I use?

Start with one you already have a key for. A model with a long context helps with big sources, and a cheaper one is fine for summaries. You can set a different model for chat, for transformations and for search.

### Is my data safe?

Your sources and notes stay on your own server, and your API keys are encrypted there. The passages used in an answer go to the AI provider you chose. If you run your own model server, such as Ollama, you can keep those with you too.

### Can I share it with my team?

Open Notebook has one password and no separate accounts, so everyone who signs in sees the same notebooks. That works for a pair or a small lab. The deploy notes have the command that opens the address to your Fly.io organization.

## Deploy Open Notebook on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs the four services and gives them a private HTTPS address. A few minutes later you sign in, add an API key and ask your first source a question.

## Links

- [Open Notebook website](https://www.open-notebook.ai)
- [Open Notebook source on GitHub](https://github.com/lfnovo/open-notebook)
- [Open Notebook docs](https://github.com/lfnovo/open-notebook/tree/main/docs)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
