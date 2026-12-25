Ask your own notes a question and get an answer that shows which note it came from. [Khoj](https://khoj.dev) is an open source AI second brain that you host yourself: it reads your Markdown, PDF, Word and Org files, connects to Obsidian and Notion, and chats about all of it with the AI model you choose. If you like Google's NotebookLM but want your notes on your own server and a free choice of model, this is the app to try.

Khoj is finished software more than a moving target. It is in maintenance mode, which means bug fixes and only the odd new feature, and the team's new project is [Pipali](https://pipali.ai). Its hosted service, Khoj Cloud, has closed too, so self-hosting is the way to use it.

This template sets Khoj up on Fly.io with its database, its search models and sign-in turned on. You bring an API key from OpenAI, Anthropic, Google or another provider.

## What you can do with Khoj

- **Find a note by what it means.** Search for "the thing I boil water in" and the note about your kettle comes up, even though the words don't match.
- **Ask across everything you've written.** Put in years of meeting notes and papers, ask one question, and see which files the answer came from.
- **Keep using Obsidian or Emacs.** Khoj has plugins for both, so you can chat with your vault and find similar notes without leaving your editor.
- **Bring in the web.** Add a search key, and Khoj can mix fresh results from the internet with what you already know.
- **Research a hard question.** Research mode works through your notes and the web in several steps before it answers.
- **Make agents for the jobs you repeat.** Give each one its own instructions, documents and model, such as an editor for your drafts or a tutor for your exam.

## Khoj compared with other tools

### Khoj vs NotebookLM

NotebookLM, which Google now calls Gemini Notebook, is polished and quick to start. You make a notebook, add sources and ask, and your plan sets how many sources a notebook holds. It runs Google's models on Google's servers. Khoj searches everything you give it at once instead of notebook by notebook, works inside Obsidian and Emacs, and runs with the model you pick. Pick NotebookLM for a project with a fixed set of sources. Pick Khoj for a lifetime of notes that keeps growing.

### Khoj vs Notion AI

Notion AI is a great fit if your work already lives in Notion, because it sits inside every page. It comes with Notion's Business and Enterprise plans, billed per person with a monthly allowance of credits. Khoj can sync a Notion workspace too, next to your PDFs and Markdown files, and has no charge per person. Pick Notion AI if Notion is home. Pick Khoj if your notes are spread over several places.

### Khoj vs AnythingLLM

AnythingLLM sorts documents into workspaces, each with its own files, chats and settings, which suits client work and teams. Khoj is more personal: it searches all your notes together, and its editor plugins send them in for you. Pick AnythingLLM to keep projects apart. Pick Khoj to connect ideas across them. Fly.io has a template for each.

## Hosting Khoj on Fly.io

Khoj needs a server that is always ready, a Postgres database that can store search vectors, and a few secret keys. This template creates all of them. Khoj runs on a VM that stays on, which Fly.io calls a Machine, so its search models are already in memory when you ask something.

Your documents, chats and accounts go to Fly.io's hosted Postgres, called Managed Postgres, with vector search turned on before Khoj starts. A small disk, a Fly Volume, keeps the search models, so a restart doesn't download them again.

## Why run Khoj on Fly.io

- **Backups without the work.** Managed Postgres makes automatic backups, fails over to a replica, and encrypts data at rest and in transit.
- **Only the people you let in.** Khoj starts with sign-in on. Nobody can open it until you hand them a link from the admin panel.
- **Keys kept safe.** Volumes are encrypted at rest, and Fly.io keeps your secrets encrypted in a vault.
- **An address your apps can use.** Khoj gets its own `fly.dev` name with HTTPS, so your browser, your phone and the Obsidian plugin all reach the same notes. You can add your own domain.
- **Close to you.** Pick a region near you from North America, South America, Europe, Africa, Asia or Australia.

## After you deploy

1. Save the admin password from the launch page, sign in to the admin panel, and add your API key and a model.
2. Open Khoj, enter your email, and get your sign-in link from the admin panel.
3. Upload a few notes and ask something you know the answer to.
4. Make an API key in Khoj's settings and connect Obsidian, so new notes arrive by themselves.

The deploy notes below cover updates, backups and adding more people.

## Questions

### Is Khoj free?

Yes. Khoj is open source under the AGPL-3.0 license, and there is no paid edition. If you change the code and let other people use your version over a network, the license asks you to share your changes with them. You pay your AI provider for the model, and Fly.io for the server and the database.

### How much does it cost to self-host Khoj?

{cost} The price covers the Machine, the disk for the search models and the Postgres database. Your AI provider bills you separately for what you ask.

### What are the alternatives to Khoj?

NotebookLM and Notion AI are the best-known hosted ones. If you want to host it yourself, AnythingLLM organizes documents into workspaces, Open WebUI is a chat app for many models that can also read files, and Open Notebook is an open source take on NotebookLM. Fly.io has a template for each of those three.

### Is Khoj Cloud still available?

No. The Khoj team closed it in 2026 and points people to the self-hosted version, which has the same chat, search and agents. This template is a quick way to get your own.

### Is Khoj still maintained?

Yes, in maintenance mode: expect bug fixes, not big new features. The latest major release came out in December 2026. The team now builds Pipali, an open source AI coworker that runs on your own computer. If you want a second brain that stays the way it is, that's no bad thing.

### Which AI models work with Khoj?

OpenAI, Anthropic and Google Gemini work with an API key, and so does any service with an OpenAI-compatible API, such as DeepSeek or a server running Ollama. You can add several and switch between them in Khoj's settings. Search over your notes runs on your own server and needs no key.

### Does Khoj work with Obsidian?

Yes. Install the Khoj plugin from Obsidian's community plugins, enter your Khoj address and an API key from Khoj's settings, and the plugin keeps your vault in sync. Then you can chat with your notes and find similar ones from inside Obsidian.

### Are my notes private?

Your documents and chats stay in your own database. When you ask a question, Khoj sends the question and the matching passages to the AI provider you chose, so pick one you trust, or connect a model that you run yourself.

## Deploy Khoj on Fly.io

Enter your email, add a search key if you have one, and deploy. In a few minutes you have a second brain with its own address. Give it your notes and ask it something you'd forgotten.

## Links

- [Khoj website](https://khoj.dev)
- [Khoj documentation](https://docs.khoj.dev)
- [Khoj on GitHub](https://github.com/khoj-ai/khoj)
- [Connect Obsidian](https://docs.khoj.dev/clients/obsidian)
- [Managed Postgres](https://docs.fly.io/postgres)
