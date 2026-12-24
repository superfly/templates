Put an AI assistant in the chat apps your friends, community or team already use. AstrBot is a free, open source AI chatbot that you host yourself, for Telegram, Discord, Slack, LINE, WeChat, QQ, Lark and more. Mention it in a group or message it directly, and it answers with the model you choose, from OpenAI, Anthropic, Google, DeepSeek or a server of your own. You set all of it up from a web dashboard, with no bot code to write, and thousands of community plugins add the rest.

This template runs AstrBot on Fly.io, always on, with a disk for its data and an HTTPS address for the dashboard, so your first bot is a few minutes away.

## What you can do with AstrBot

- **Give your group an assistant that is always there.** Members ask a question in Discord or Telegram and get an answer in the same chat, at any hour.
- **Answer the same question once.** Upload a handbook, a FAQ or course notes to a knowledge base, and the bot answers from your documents.
- **Get news and reminders without asking.** Tell the bot to search for technology news every morning, and it posts a summary to the group.
- **Run one bot on several platforms.** Connect Telegram, Slack and LINE to the same AstrBot and manage them in one place.
- **Add a skill in one click.** Install a plugin from the marketplace, or connect an MCP server so the bot can use your own tools.
- **Give it a character.** Write a persona for each bot: a patient tutor, a support agent or a character from your game.

## AstrBot compared with other tools

### AstrBot vs LangBot

LangBot is the closest match. It is also open source, it also runs from a web dashboard, and it has many of the same chat platforms. It leans toward teams, with roles for the people who manage it, visual workflows and a hosted version. AstrBot leans toward communities and personal assistants, with its own agent, a built-in web chat and a very large plugin marketplace. Pick LangBot if several people run the bots together. Pick AstrBot if you want plugins and personality. Fly.io has a template for each.

### AstrBot vs Coze

Coze is a hosted builder from ByteDance. You make a bot in its editor and publish it to chat apps, with nothing to run. With AstrBot, the bot, its history and its documents stay on your own server, and you choose any model provider. Pick Coze if you want a hosted editor. Pick AstrBot if you want control of the data and the model. You can also use both: AstrBot can connect to an agent you built in Coze or Dify.

### AstrBot vs writing your own bot

A bot of your own gives you full control, and you write and maintain the code for each platform, the chat memory, the model calls and the admin page. AstrBot has those parts already. If you need something special, you write one plugin in Python and keep the rest.

## Hosting AstrBot on Fly.io

A chatbot only answers while its server is running, so a laptop is a poor home for one. This template runs AstrBot from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the settings, chat history, plugins and knowledge base. The dashboard gets an HTTPS address, and the launch generates its first password and keeps it as a Fly.io secret. You choose the region. There is no server to patch and no reverse proxy to set up.

## Why run AstrBot on Fly.io

- **The bot stays online.** The Machine is always on, so AstrBot keeps its connections to Telegram, Discord and Slack open and scheduled tasks run on time.
- **Ready for webhooks.** Some chat platforms only talk to a public HTTPS address, and the app has one from the first deploy.
- **Plugins stay installed.** Plugins, settings and documents are on the Volume, so they survive a restart or an update.
- **Your tokens stay on a disk of your own.** The Volume that holds your model keys and bot tokens is encrypted at rest, and Fly.io takes a snapshot of it every day.

## After you deploy

1. Save the password from the deploy's first step, sign in as `astrbot` and set a new one.
2. Add a model provider with its API key.
3. Connect a chat platform. Telegram is the quickest: create a bot with BotFather and paste its token.
4. Say hello to your bot.

The deploy notes below cover updates, backups and platforms that use webhooks.

## Questions

### Is AstrBot free?

Yes. AstrBot is open source under the AGPL-3.0 license, with no paid edition and no limit on bots or users. Your model provider, such as OpenAI or Anthropic, bills for the messages the bot answers, and Fly.io bills for the server.

### How much does it cost to host AstrBot?

The software costs nothing, so the cost is one small Machine and a Volume, plus what your model provider charges. This page shows the monthly cost on Fly.io before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to AstrBot?

LangBot, if a team manages the bots together. Coze, if you want a hosted builder. Hermes Agent, if you want a personal agent that builds up skills and memory over time.

### How do I add an AI bot to Discord or Telegram?

Create a bot in Discord's developer portal or with Telegram's BotFather, and paste its token into AstrBot's dashboard. Add a model provider's API key, and the bot answers in your server or group. No code is needed.

### Which chat platforms does AstrBot support?

Telegram, Discord, Slack, LINE, WeChat official accounts, WeCom, QQ, Lark, DingTalk, Mattermost, Misskey, KOOK and more. Community plugins add others, such as Matrix and Rocket.Chat.

### Can AstrBot use local models?

Yes. It works with Ollama, LM Studio and any server with an OpenAI-style API, as long as the Machine can reach it. Many people start with a hosted model and move later by changing one setting in the dashboard.

### Can the bot run code?

It can, and you decide for whom. By default, only the administrators you name can have the agent run commands, and other members can't. Those commands run inside this app's own Machine, so make administrators only of people you trust.

### Is my data safe?

Chats, documents and tokens stay on your own Volume, encrypted at rest, behind the dashboard's sign-in. Messages go to the model provider you choose, as with any AI bot. Turn on two-factor sign-in in the dashboard's security settings for more protection.

## Deploy AstrBot on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you sign in, add a model and a bot token, and your group has an assistant that stays online.

## Links

- [AstrBot website](https://astrbot.app)
- [AstrBot source on GitHub](https://github.com/AstrBotDevs/AstrBot)
- [AstrBot docs](https://docs.astrbot.app/en/what-is-astrbot.html)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
