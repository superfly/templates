Give yourself, your family or your whole team a private AI chat, without paying for a seat each. Open WebUI is a chat site that you run yourself: a self-hosted alternative to OpenAI's ChatGPT and Anthropic's Claude that works with the models of your choice. Connect OpenAI, OpenRouter, Anthropic or your own Ollama, and every model shows up in one familiar chat window. People pick it because the chats and files stay on their own server, and because they pay for the tokens they use and not for seats.

This template gives you Open WebUI with an admin account, HTTPS and your AI provider already connected, so you can sign in and start chatting.

## What you can do with Open WebUI

- **Use every model in one place.** Ask two models the same question, such as "review this contract clause", and read the answers side by side.
- **Ask your own documents.** Upload a handbook or a folder of PDFs as a knowledge base, and get answers that cite their source.
- **Share it with a team.** Give people accounts and groups, and choose which models and knowledge each group can use.
- **Put prompts on a schedule.** Have a summary of the day's news or a weekly report waiting for you, with no browser tab open.
- **Give models tools.** Connect MCP servers or a web search engine, so a model can look things up and act on what it finds.
- **Take it with you.** Install it on your phone from the browser, and it opens like any other app.

## Open WebUI compared with other tools

### Open WebUI vs ChatGPT

ChatGPT is ready the moment you sign up, and it comes with OpenAI's newest features, such as voice with live video. You pay for each person on a paid plan, and you get OpenAI's models. Open WebUI has no seats to buy, works with models from many companies, and keeps the chat history on your server. Pick ChatGPT if you want everything OpenAI makes with nothing to run. Pick Open WebUI if you want to choose the model, share one API key across a team, or keep the history yourself.

### Open WebUI vs Claude

The Claude app is the home of Anthropic's models and of features built around them, such as Cowork and Claude Code. Open WebUI can call the same models with an Anthropic API key, next to models from everyone else. Pick Claude if you work with Claude all day and like its app. Pick Open WebUI if Claude is one of several models you use.

### Open WebUI vs LibreChat

LibreChat is the other popular self-hosted chat, with an MIT license and strong support for agents. It needs a MongoDB database next to it. Open WebUI runs as one server with its database inside, and grew up around Ollama and local models. Pick LibreChat if the MIT license matters to you or you already run MongoDB. Pick Open WebUI if you want fewer parts to look after.

### Open WebUI vs AnythingLLM

AnythingLLM, which has a Fly.io template too, is built around workspaces: a set of documents and a chat about them. Open WebUI is a general chat first, with documents as one of its features. Pick AnythingLLM if chatting with documents is the whole job. Pick Open WebUI if you want a daily replacement for ChatGPT.

## Hosting Open WebUI on Fly.io

Run on your own, Open WebUI needs a server that stays up, a disk for its database and uploads, HTTPS in front of it, a secret key that must not change, and an admin account made before a stranger makes one. This template does all of that at launch. You type an email, a password and your provider's API key, and the rest is set for you.

It runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for accounts, chats and files. If the chat is only for you, you can choose a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

## Why run Open WebUI on Fly.io

- **HTTPS from the first minute.** Open WebUI doesn't include HTTPS, and phones want it before they install the app. Fly.io adds it to every app.
- **Close to the people who use it.** Pick a region near your team, and pages load quickly.
- **Scheduled prompts run on time.** The Machine stays on, so the morning summary doesn't wait for someone to open a tab.
- **Your chats sit on an encrypted disk.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Private models can live next door.** Another app in your Fly.io organization, such as a search engine or a model server, can talk to Open WebUI over a private network.

## After you deploy

1. Open the app and sign in with the email and password you chose, right away.
2. Pick a model and say hello.
3. Add a second provider under Connections in the admin settings.
4. When you want company, turn on sign-ups. New accounts wait for your approval.

The deploy notes below cover updates, backups, your own domain and large documents.

## Questions

### Is Open WebUI free?

Yes. There is no charge per user and no paid edition you need. Its license lets you use and change it, and asks installs with more than 50 users to keep the Open WebUI name and logo. Your AI provider bills the model usage, and Fly.io bills the server.

### How much does it cost to self-host Open WebUI?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The model usage is on your AI provider's bill, and for light use it is often less than a chat subscription. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and an Open WebUI just for you can fit in it when you choose the Sprite.

### What are the alternatives to Open WebUI?

ChatGPT, Claude and Google's Gemini, if you want a hosted app. LibreChat, AnythingLLM and NextChat, if you want to host the chat yourself. LM Studio, if one computer of your own is enough.

### Can I use Claude or Gemini in Open WebUI?

Yes. Open WebUI connects to any provider with an OpenAI-style API, and both Anthropic and Google have one. OpenRouter is the shortcut: one key brings models from most companies.

### Does Open WebUI need Ollama?

No. Ollama is one option, for models you run yourself. With an API key from OpenAI or OpenRouter, there is no model to download and no graphics card to buy.

### Is Open WebUI private?

Your chats, files and accounts stay on your server. The messages you send still go to the provider of the model you chose, under that provider's terms. With a model you run yourself, they don't leave your own servers.

### Can my whole team use Open WebUI?

Yes. Each person gets an account, you approve who joins, and groups decide who can use what. The team shares one provider key, and nobody needs to see it.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point the domain at the app, and follow the short note in the deploy notes so that Open WebUI accepts the new address.

## Deploy Open WebUI on Fly.io

Choose Deploy, enter an admin email, a password and your AI provider's key, and pick a region near you. A few minutes later you sign in to a chat site that is yours, with the models already in the menu.

## Links

- [Open WebUI website](https://openwebui.com)
- [Open WebUI docs](https://docs.openwebui.com)
- [Open WebUI source on GitHub](https://github.com/open-webui/open-webui)
- [Open WebUI license](https://docs.openwebui.com/license)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
- [Sprites](https://docs.fly.io/sprites)
