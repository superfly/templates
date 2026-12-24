Ask your own documents a question and get an answer that shows where it came from. AnythingLLM is a free, open source AI app that you host yourself, and a private alternative to ChatGPT for people who work with their own files. Upload contracts, manuals, research or meeting notes into a workspace, pick the AI model you like, and start asking. It works with OpenAI, Anthropic, Google's Gemini, OpenRouter, Ollama and dozens of other providers, and you can change your mind about the model without moving your files.

This template runs AnythingLLM on Fly.io behind a private address and a password, with its document reader and search database already set up. You bring an API key and a file.

## What you can do with AnythingLLM

- **Find the answer in a pile of PDFs.** Drop in a folder of contracts and ask which ones renew this year. The answer comes with its sources, so you can check it.
- **Keep projects apart.** Each workspace has its own documents, chats and settings, so client A's files never show up in client B's answers.
- **Use the right model for the job.** Send quick questions to a cheap model and hard ones to a strong one, and choose per workspace.
- **Put agents to work.** Agents can browse the web, read your documents and use your tools through MCP, and you can build one without writing code.
- **Give the team one place to ask.** Turn on multi-user mode, and each person gets an account with the access you choose.
- **Connect your own apps.** A developer API lets your scripts add documents and ask questions.

## AnythingLLM compared with other tools

### AnythingLLM vs ChatGPT

ChatGPT is polished, runs OpenAI's models and needs no setup. Your files live in your OpenAI account, and each person needs a plan of their own. AnythingLLM works with models from many companies, keeps the documents on your server, and charges nothing per person. That server can fit in Fly.io's Free plan. Pick ChatGPT for a ready-made assistant. Pick AnythingLLM when the documents are the point and you want to choose who sees them.

### AnythingLLM vs Open WebUI

Open WebUI is a chat app for many models that can also read documents, with a large community and plenty of add-ons. AnythingLLM starts from the documents: you make a workspace, fill it, and chat inside it. Pick Open WebUI for everyday chat with many models. Pick AnythingLLM for answers from a set of files. Fly.io has a template for both.

### AnythingLLM vs LibreChat

LibreChat brings many AI providers into one familiar chat, with strong sign-in options for larger teams. Its document search is a separate service that you run next to it, together with its databases. AnythingLLM has document search built in, with nothing else to run. Pick LibreChat for a big team that mostly chats. Pick AnythingLLM for a smaller group that mostly asks about its files.

## AnythingLLM Cloud or self-hosting

AnythingLLM's makers sell a hosted version, a private instance that they run and update for you. Their [cloud page](https://anythingllm.com/cloud) lists the plans. It's a good choice if nobody on your team wants to look after a server.

Self-hosting gives you the same open source app with no monthly plan, on a server you control. Doing that by hand means a server with enough memory, three parts to build and connect, secret keys and HTTPS. This template sets all of that up.

## Hosting AnythingLLM on Fly.io

AnythingLLM saves your provider, model and API keys in a settings file next to the app, so it does best on a computer that keeps its whole disk. This template installs it on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

The setup installs the web page, the server and the document reader, creates the keys that protect sign-ins and saved data, and sets your password. The search database and the model that indexes your documents are built in, so you don't need a separate vector database or a second API key for them.

## Why run AnythingLLM on Fly.io

- **Two locks on your documents.** The address opens only for people you allow in your Fly.io organization, and AnythingLLM asks for its own password after that.
- **Settings last.** The Sprite keeps its whole disk, so your keys, models and workspaces are still there after every sleep.
- **Pay when you ask.** The Sprite sleeps when nobody uses it, and a sleeping Sprite costs only its stored data. The next visit wakes it.
- **Room to work.** Reading documents and building an index takes memory, and a Sprite has more of it than a small server.

## After you deploy

1. Save the password from the launch page, then open the app and sign in.
2. Pick your AI provider and model, and paste the API key.
3. Create a workspace and upload a document.
4. Ask it something you know the answer to, then something you don't.

The first setup builds the app, which takes about 15 minutes, so start it and get a coffee. The deploy notes below cover updates, backups and changing the password.

## Questions

### Is AnythingLLM free?

Yes. It is open source under the MIT license, and the self-hosted version includes workspaces, agents and multi-user mode. You pay your AI provider for the model you use, and Fly.io for the server.

### How much does it cost to self-host AnythingLLM?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to AnythingLLM?

Open WebUI and LibreChat, if you mostly want chat with many models. Open Notebook, if you want research notebooks and podcasts. ChatGPT or Google's Gemini Notebook, if you want a hosted service.

### Is my data private with AnythingLLM?

Your documents, chats and index stay on your own server. When you ask a question, the relevant passages go to the AI provider you picked, so choose one whose terms you trust. If you run your own model server, such as Ollama, the text stays with you there too.

### What files can AnythingLLM read?

PDFs, Word documents, text files and many other formats. Drag them into a workspace, and it reads and indexes them.

### Can my team use AnythingLLM?

Yes. Turn on multi-user mode in Settings > Security to give each person an account and a role. Then open the address to your Fly.io organization's members with the command in the deploy notes.

### Is AnythingLLM hard to set up?

By hand, it takes a while, because the server, the document reader and the web page each need building. This template does that part. You only sign in and paste an API key.

## Deploy AnythingLLM on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, builds AnythingLLM and gives it a private HTTPS address. When it's ready, sign in, add your API key and ask your first document a question.

## Links

- [AnythingLLM website](https://anythingllm.com)
- [AnythingLLM source on GitHub](https://github.com/Mintplex-Labs/anything-llm)
- [AnythingLLM docs](https://docs.anythingllm.com)
- [AnythingLLM Cloud plans](https://anythingllm.com/cloud)
- [Sprites](https://docs.fly.io/sprites)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
