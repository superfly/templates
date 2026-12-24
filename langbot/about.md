Let an AI assistant answer your community, your customers and your team in the chat apps they already open every day. LangBot is an open source platform for AI chatbots on Discord, Telegram, Slack, LINE, WeChat, QQ, Lark and more, and a self-hosted alternative to hosted bot builders. You pick the model, load your documents, connect a channel and watch every conversation from one dashboard. The software is free, with no charge per bot and no message limit.

This template runs LangBot on Fly.io, always on, with a disk for its data and an HTTPS address, ready for your first bot a few minutes after you choose Deploy.

## What you can do with LangBot

- **Look after a community while you sleep.** The bot answers new members in Discord or Telegram from your own docs and helps keep order.
- **Take routine questions off your team.** Connect Slack or Lark, load the internal wiki into a knowledge base, and people ask the bot first.
- **Answer customers from your real product guides.** Put FAQs and pricing pages in a knowledge base, so common questions get an answer at once.
- **Bring the agent you already built.** If it lives in Dify, n8n, ByteDance's Coze or Langflow, LangBot connects it to every chat app you use.
- **Automate the small jobs.** Build a workflow on a visual canvas for reminders, event sign-ups or forwarded alerts.
- **See what your bots are doing.** The dashboard keeps the message history, the model calls and the success rate of each one.

## LangBot compared with other tools

### LangBot vs Dify

Dify is a platform for building AI apps: prompts, workflows and document search, published as a web app or an API. LangBot is about where the conversation happens. It connects to the chat platforms, handles groups, mentions and rate limits, and can answer by itself or pass the question to a Dify app. Pick Dify if you are building an AI product of your own. Pick LangBot if you want the AI in Discord, Slack or Telegram. Many teams use the two together.

### LangBot vs AstrBot

AstrBot is another open source chatbot platform with a web dashboard. It has a larger plugin marketplace and suits personal assistants and hobby communities. LangBot is built for teams. Several people can manage the bots with different roles, message and model logs export to CSV, and its Apache 2.0 license is easy on commercial use. Fly.io has a template for each.

### LangBot vs n8n

n8n automates work between hundreds of business apps, and a chat message can be one of its triggers. It doesn't manage a chatbot across many platforms for you. Pick n8n when the chat is one step in a longer process. Pick LangBot when the chat is the point, and let it call your n8n workflow when a job needs one.

## LangBot Cloud or self-hosting

LangBot Cloud is the hosted version from LangBot's makers. There is nothing to run, and its free plan is a quick way to try one bot. Its plans set how many bots, knowledge bases and extensions you get, and the free one also limits the messages a day. See the [LangBot pricing page](https://langbot.app/en/pricing).

Self-hosting has none of those plan limits, and your conversations and documents stay on your own server. Usually that also means finding a machine that never sleeps, and setting up Docker, HTTPS and storage. This template does that part for you.

## Hosting LangBot on Fly.io

LangBot is a web dashboard, a plugin system and a set of live connections to chat platforms, and it has to keep running to answer anyone. This template runs all of it from the official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database, the plugins and the settings. The app gets an HTTPS address from the first deploy. LangBot's Docker setup normally spreads plugins and its code runner over extra containers. Here they start together with it, so there is one thing to look after.

## Why run LangBot on Fly.io

- **Someone always answers.** The Machine stays on, so your bots reply at three in the morning and scheduled workflows run on time.
- **Close to your other apps.** Apps in one Fly.io organization share a private network, so LangBot can reach an n8n or Langflow that you run there.
- **A public address for webhooks.** Platforms such as LINE deliver messages to an HTTPS URL, and the app has one from the start.
- **Conversations on a disk that is yours.** The Volume is encrypted at rest, and Fly.io takes a snapshot of it every day and keeps each one for 5 days.

## After you deploy

1. Open LangBot and create the admin account right away. Until someone does, anyone who opens the URL can.
2. Under Models, add a provider and its API key.
3. Under Bots, connect a platform. For Telegram, paste the token that BotFather gives you.
4. Send your bot a message.

The deploy notes below cover updates, backups and the setting for platforms that use webhooks.

## Questions

### Is LangBot free?

Yes. The open source edition is free under the Apache 2.0 license, for commercial use too. Your model provider bills for the answers, and Fly.io bills for the server.

### How much does it cost to self-host LangBot?

LangBot charges nothing for the open source edition, so the cost is one Machine and a Volume, plus your model provider's usage. This page shows the monthly cost on Fly.io before you deploy.

### What are the alternatives to LangBot?

AstrBot, if you want a personal or community bot with many plugins. Dify, if you want to build a full AI app. LangBot Cloud, if you want LangBot itself without a server.

### Which AI models work with LangBot?

Models from OpenAI, Anthropic, Google, DeepSeek, xAI, Mistral and others, gateways such as OpenRouter, and your own models through Ollama or LM Studio. You can give each bot a different one.

### Can I make a ChatGPT bot for Discord or Telegram?

Yes. Add an API key from OpenAI, which makes ChatGPT, create a bot in Discord's developer portal or with Telegram's BotFather, and paste its token into LangBot. No code is needed.

### Is LangBot hard to set up?

Not with this template. Fly.io creates the server, the storage and the HTTPS address, and the rest happens in the browser. Most of the time goes to creating the bot account on the chat platform.

### Is my data safe?

The history, the documents and the keys stay on your own Volume, encrypted at rest, behind LangBot's sign-in. Questions go to the model provider you choose. Plugins and the bot's own commands run inside the app's Machine, so install plugins from sources you trust.

## Deploy LangBot on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your admin account, add a model and connect your first chat app.

## Links

- [LangBot website](https://langbot.app/en)
- [LangBot source on GitHub](https://github.com/langbot-app/LangBot)
- [LangBot features and platforms](https://langbot.app/docs/en/insight/features)
- [LangBot Cloud pricing](https://langbot.app/en/pricing)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
