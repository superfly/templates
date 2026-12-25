Ask a question and get a written answer with links to its sources, from a search engine that belongs to you. Vane, formerly called Perplexica, is a free, open source AI search engine and a popular self-hosted alternative to Perplexity. It searches the web, reads the pages that matter, and writes an answer you can check. You choose the AI model, and there is no account, no advertising and no company building a profile from your questions.

This template runs Vane on Fly.io with its own private web search, SearXNG, already connected. You add an API key for the AI model you like and ask away.

## What you can do with Vane

- **Get an answer, not ten blue links.** Ask which of two laptops has the better battery, and read a short answer with the reviews it came from.
- **Choose how deep to go.** Use the quick mode for a fact, the balanced one for daily questions, and the quality mode when you're researching something important.
- **Search where it counts.** Limit a question to academic papers, to discussions, or to one website, such as the docs of a tool you use.
- **Ask about your own files.** Upload a PDF or a text file and ask questions about it.
- **See it, too.** Look for images and videos next to the answer, and get small cards for things like the weather, a sum or a stock price.
- **Go back to it.** Your past searches are saved on your own server, so last week's research is still there.

## Vane compared with other tools

### Vane vs Perplexity

Perplexity is quick and polished, has phone apps, and needs no setup. Your questions are stored in your Perplexity account, and its stronger models are part of a paid plan. Vane does the same basic job with the model you choose, on a server small enough to fit in Fly.io's Free plan, and you pay your AI provider only for the questions you ask. Pick Perplexity for apps and no upkeep. Pick Vane for privacy and your own choice of model.

### Vane vs ChatGPT search

ChatGPT can search the web in the middle of a conversation, which is handy if you already use it all day. Vane starts from the search. Every answer is built on pages it just read, and it shows them. Pick ChatGPT for a general assistant. Pick Vane when you want sources first.

### Vane vs SearXNG

SearXNG is a private search engine that gathers results from many others and shows you the list. Vane uses SearXNG underneath, then reads the results and writes an answer. Pick SearXNG if you like to read the results yourself, with no AI and no API key. Pick Vane if you want the summary. Fly.io has a template for both.

### Vane vs Local Deep Research

Local Deep Research spends many minutes on one question and gives you a long report. Vane gives you a shorter answer, sooner. Pick Local Deep Research for a report, and Vane for the twenty questions you have today. Fly.io has a template for that one as well.

## Hosting Vane on Fly.io

Vane needs three things around it: a SearXNG server set up the way it expects, a headless browser that reads web pages, and some protection, because it has no sign-in. Anyone who could open it could ask questions with your API key.

This template sets up all three. It runs on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Vane, SearXNG and the browser are installed together, and the HTTPS address is private to your Fly.io organization. There is nothing to fill in at launch.

## Why run Vane on Fly.io

- **Only you can spend your API key.** Fly.io checks who a visitor is before Vane sees the request, so an app with no sign-in is safe to put online.
- **Search and answers in one place.** SearXNG runs next to Vane and isn't open to the internet, so strangers can't use it up with their own searches.
- **Your history is yours.** Searches, uploads and settings stay on the Sprite's disk, through every sleep and every update.
- **It rests between questions.** The Sprite sleeps when nobody uses it and wakes when you open the page. Asleep, it costs only its stored data.

## After you deploy

1. Open the app and sign in to Fly.io if it asks.
2. Choose an AI provider, such as OpenAI, Anthropic, Google's Gemini or Groq, and paste its API key.
3. Ask something you'd normally type into a search box, and open a source or two to see how it did.
4. Bookmark the page, or set it as your browser's start page.

The first setup builds Vane from source, which takes about 12 minutes. The deploy notes below cover updates, backups and sharing with your team.

## Questions

### Is Vane free?

Yes. Vane is open source under the MIT license, with no paid edition. You pay your AI provider for the answers and Fly.io for the server.

### How much does it cost to self-host Vane?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between questions can fit in it.

### What are the alternatives to Vane?

Perplexity, if you want a hosted service. Local Deep Research, if you want long reports. Open WebUI, if you want a chat app that can also search the web.

### Is Vane the same as Perplexica?

Yes. Perplexica changed its name to Vane, and it's the same project from the same developer. Older guides and videos use the old name.

### Is Vane really private?

Your history stays on your own server, and SearXNG sends the searches, so search engines see your server and not you. The question and the pages it found go to the AI provider you picked. To keep that part to yourself too, connect a model server of your own, such as Ollama.

### Which AI model should I use with Vane?

A fast, inexpensive model is enough for most questions, because the facts come from the pages it reads. Use a stronger model for the quality mode. You can add several providers and switch between them.

### Can I use Vane on my phone?

Yes, in the phone's browser. Open the address, sign in to Fly.io, and add the page to your home screen.

## Deploy Vane on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, builds Vane with its search engine and gives it a private HTTPS address. When it's ready, paste an API key and ask your first question.

## Links

- [Vane source and docs on GitHub](https://github.com/ItzCrazyKns/Vane)
- [SearXNG docs](https://docs.searxng.org)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
