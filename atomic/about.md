Write notes the way you already do. Atomic finds how they connect. [Atomic](https://atomicapp.ai) is an open source, self-hosted knowledge base that turns Markdown notes into a knowledge graph: it embeds each note, tags it and links it to the notes that mean the same thing, even when they share no words. Then it writes wiki articles from your notes with citations, answers questions about them in a chat, and lets Claude and other AI tools search them over MCP. It's a self-hosted alternative to AI notes services. You choose the AI provider.

This template runs Atomic on Fly.io with its storage and a one-time setup token ready. You claim it, connect an AI provider and write your first note.

## What you can do with Atomic

- **Find notes by meaning.** Type `>` and an idea in your own words in the search box. Atomic finds the notes that put it differently. Without the `>`, the search box matches exact words.
- **Get a wiki you didn't have to write.** Atomic turns the notes under a tag into an article with inline citations.
- **Ask your notes a question.** The chat searches your knowledge base while it answers. Answers come from what you wrote, not only from the model.
- **See how ideas connect.** The canvas places similar notes near each other. Clusters and gaps show at a glance.
- **Capture from anywhere.** Save web pages with the browser extension, subscribe to RSS feeds, sync an Obsidian vault with the plugin, or write on the iOS app.
- **Give your AI tools a memory.** Claude, ChatGPT, Cursor and other MCP clients can search, read and add notes through Atomic's MCP server.

## Atomic compared with other tools

### Atomic vs Obsidian

Obsidian is a Markdown editor for files on your own device, with a large plugin ecosystem. It's the better pure writing tool. Without plugins, its links are the ones you make. Atomic is built around the links it finds for you. It runs as a server you open from any browser. With Atomic's Obsidian plugin, you can keep writing in Obsidian and use Atomic for search, wikis and chat.

### Atomic vs Notion AI

Notion is a hosted workspace for teams, with pages, databases and its own AI built in. It's the better pick for shared documents and project tracking. Atomic is for one person's knowledge. Your notes stay on your server. You choose the AI provider and the models.

### Atomic vs Khoj

Khoj is a self-hosted AI assistant that searches your documents and the web and can run tasks on a schedule. Atomic is a note store first, with tags, wiki articles and a canvas built from your notes. Pick Khoj for an assistant that reads what you already have. Pick Atomic to build a knowledge base you add to every day. Fly.io has a template for both.

## Atomic Cloud or self-hosting

Atomic's makers run Atomic Cloud, a hosted version at your own subdomain with AI included and nothing to set up. It has a free plan and a paid plan, on the [Atomic Cloud page](https://atomicapp.ai/cloud). Self-hosting is free. You can move between the two. Self-host when you want your notes on your own server, your own AI provider, or no plan limits on notes and storage.

## Hosting Atomic on Fly.io

Atomic's own Fly.io steps take five commands: copy a config file, launch the app, create a volume, make a random setup token and set it as a secret, then deploy. This template does all five in one step.

It runs Atomic's official all-in-one image on a VM that Fly.io calls a Machine. The server, the web app and its web server share one container. Your notes, settings and tokens live in SQLite databases on a disk of their own, a Volume. They survive restarts and updates. The app gets an HTTPS address. Atomic uses it for MCP sign-in with no setting. The launch makes the setup token and shows it to you once. Only you can claim the instance.

## Why run Atomic on Fly.io

- **It sleeps between visits.** The Machine suspends when nobody uses it and wakes in about a second on the next request. Everything in memory is as it was.
- **Your notes stay on your disk.** The databases sit on a Volume with daily snapshots.
- **A real HTTPS address from the start.** The browser extension, the iOS app and MCP clients need one. Atomic finds it by itself.
- **Room to grow.** A bigger knowledge base needs only a bigger Volume or more memory. Each is one command.

## After you deploy

1. Copy the setup token from the launch page, open Atomic and paste it to claim your instance.
2. Save the API token that Atomic shows. It signs you in on other devices and connects the browser extension and MCP clients.
3. Connect an AI provider: sign in with OpenRouter, or give the address of your own Ollama or OpenAI-compatible server.
4. Write a few notes. Then type `>` and an idea in other words in the search box to see the related notes.

The deploy notes below cover updates, backups, a lost API token and your own domain.

## Questions

### Is Atomic free?

Yes. Atomic is open source under the MIT license. Self-hosting it is free. You pay Fly.io for the server and your AI provider for the models.

### How much does it cost to self-host Atomic?

{cost} While the Machine is suspended, you pay only for stored data. If you close the tab after each visit, it costs less than that. The AI provider bills separately. With Atomic's default models on OpenRouter, embedding and tagging a note costs a fraction of a cent.

### Do I need an AI API key?

Yes, for the web app: its setup asks for a provider before it opens. OpenRouter works with one sign-in. An Ollama server you run yourself needs no key at all. Without a provider, notes can still be added and found by their words through Atomic's API.

### Can Claude use my Atomic notes?

Yes. Atomic has an MCP server at `/mcp` on your app's address. Claude, ChatGPT, Cursor and other MCP clients can search your notes, read them and add new ones, with an API token or by signing in.

### Can I move from Atomic Cloud to my own server?

Yes. Atomic's makers say you can migrate between Cloud and self-hosting. Their docs cover both. Atomic can also export a knowledge base as Markdown files.

### Is my data safe?

Your notes live on your own Volume. Every request for your notes needs your API token. The text that Atomic embeds, tags or puts in a chat goes to the AI provider you chose. With your own Ollama server, it stays with you too.

### Can I use my own domain?

Yes. Add a certificate with `fly certs add`. The deploy notes show how to give Atomic its new address.

## Deploy Atomic on Fly.io

Choose Deploy, pick a name, and Fly.io starts Atomic with its Volume and a fresh setup token. Half a minute later you claim it, connect a provider and write your first note.

## Links

- [Atomic website](https://atomicapp.ai)
- [Atomic source on GitHub](https://github.com/kenforthewin/atomic)
- [Atomic docs](https://atomicapp.ai/getting-started/)
- [Atomic Cloud](https://atomicapp.ai/cloud)
- [Atomic's MCP server guide](https://atomicapp.ai/guides/mcp-server/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Suspend and resume on Fly.io](https://docs.fly.io/reference/suspend-resume/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain/)
