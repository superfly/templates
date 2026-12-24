Have an assistant that is always on, remembers you, and gets better at your work each week. Hermes Agent is a free, open source AI agent from Nous Research that you message like a friend, from Telegram, Discord, Slack or WhatsApp. It is a self-hosted alternative to assistants such as OpenAI's ChatGPT, and to OpenClaw. What sets it apart is that it learns: when it works out how to do something, it saves the steps as a skill and uses them the next time.

This template gives you a Hermes that never goes to sleep, on a server of its own, with a dashboard that only you can reach.

## What you can do with Hermes Agent

- **Ask from your phone.** Send "what did I decide about the kitchen tiles?" in Telegram, and it answers from what it remembers.
- **Wake up to a briefing.** Describe it in plain words, such as "every weekday at 7, the weather and the top AI news", and it arrives in your chat.
- **Teach it once.** Walk it through your monthly report one time, and it keeps the steps as a skill.
- **Let it do the work, too.** It runs commands, edits files and writes scripts on its own server, so it can finish a task and not only describe it.
- **Share one agent with a team.** Add it to a Slack or Discord channel, and approve who may talk to it.
- **Start from other people's skills.** Install ready-made ones from the Skills Hub.

## Hermes Agent compared with other tools

### Hermes Agent vs OpenClaw

These are the two names people compare for a personal agent of their own. Both are open source, and both have a Fly.io template. OpenClaw connects to more chat apps and has a larger collection of ready-made skills. Hermes puts its effort into learning: it writes its own skills and improves them as it works. Pick OpenClaw if you want the widest choice of add-ons. Pick Hermes if you want an agent that adapts to how you work.

### Hermes Agent vs ChatGPT

ChatGPT is a finished app with strong models, and there is nothing to run. Hermes works inside the chat apps you already use, runs with the model you choose, and keeps its memory in a folder that you own. It also has a computer of its own to work on. Pick ChatGPT for quick answers and a polished app. Pick Hermes for ongoing jobs, schedules and a memory that belongs to you.

### Hermes Agent vs AstrBot

AstrBot, which has a Fly.io template too, is a chatbot platform: it connects models to many chat apps, with plugins for groups and communities. Hermes is an agent first, and does tasks for the people it knows. Pick AstrBot to run a bot for a community. Pick Hermes for a personal or team assistant.

## Nous Portal or self-hosting

Nous Research also hosts Hermes. The paid plans on [Nous Portal](https://portal.nousresearch.com) include a cloud agent, model usage and tools such as web search, with no server to look after. Self-hosting gives you the same open source agent with your own model provider, your own limits and your files on your own disk. Running it yourself usually means a server that never sleeps, a disk, secrets, and a safe way to reach the dashboard. This template sets them up.

## Hosting Hermes Agent on Fly.io

An agent that answers chats has to stay online. On a laptop, Hermes goes quiet when the lid closes, and the morning briefing never comes. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for its memory, skills, chats and keys.

The dashboard can change keys and open a terminal, so the template gives the app no public address at all. You open the dashboard through a private tunnel from your own computer. The chat apps still work, because Hermes connects out to them. At launch you enter an OpenRouter key, and the dashboard's password is made for you.

## Why run Hermes Agent on Fly.io

- **It's there when you write.** The Machine stays on, so chats get answers and scheduled jobs run on time.
- **No door on the street.** With no public address, there is no sign-in page for strangers to find.
- **It works on its own computer.** Commands the agent runs happen on the Machine, away from your laptop and your files.
- **One disk holds the whole agent.** Everything Hermes learns is on a Volume that is encrypted at rest, with a snapshot every day.
- **It recovers by itself.** If the agent crashes, it starts again without you.

## After you deploy

1. Open the private tunnel from the deploy notes, and sign in to the dashboard.
2. Choose a model on the Models page. The first one is costly, so pick a cheaper one for everyday chat.
3. Connect Telegram, Slack or another app on the Channels page, and send your first message.
4. Ask for a daily briefing, and see it arrive tomorrow.

The deploy notes below cover the tunnel, chat apps, updates and backups.

## Questions

### Is Hermes Agent free?

Yes. It is open source under the MIT license. The model isn't included: OpenRouter, or another provider you choose, bills the usage, and some models there are free. Fly.io bills the server.

### How much does it cost to self-host Hermes Agent?

The software costs nothing, so the cost is the server: here, one Machine that stays on and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. The model is a separate bill, and it depends on how much you ask and which model answers.

### What are the alternatives to Hermes Agent?

OpenClaw, for the closest rival. AstrBot, for bots in group chats. n8n, for automations that follow fixed steps. All three have a Fly.io template. ChatGPT or Claude, if you don't want to run anything.

### Which chat apps work with Hermes Agent?

Telegram, Discord, Slack, WhatsApp, Signal, email and more. Telegram is the quickest to connect: the dashboard makes the bot for you when you scan a code with your phone. You can use several at once, and they share one memory.

### Which models can Hermes Agent use?

Any model on OpenRouter with the key you enter at launch, which covers most of the well-known ones. You can also add a key for another provider, or sign in to Nous Portal. You change the model in the dashboard at any time.

### Is Hermes Agent safe to run?

It can run commands and use the keys you give it, so treat it like a new helper: start small, and let in only people you trust. It answers only people you allow, checks risky commands, and works on its own server and not on your computer.

### Can Hermes Agent run on my laptop instead?

Yes, and it has a desktop app for that. The laptop version stops when the laptop does. A server is the better home for chat apps and schedules.

## Deploy Hermes Agent on Fly.io

Choose Deploy, paste an OpenRouter key and pick a region. Hermes takes a few minutes to start for the first time. Then open the dashboard, connect a chat app, and introduce yourself, because it will remember.

## Links

- [Hermes Agent website](https://hermesagent.com)
- [Hermes Agent docs](https://hermesagent.com/docs)
- [Hermes Agent source on GitHub](https://github.com/NousResearch/hermes-agent)
- [Hermes Agent on Fly.io](https://docs.fly.io/blueprints/hermes-agent-on-fly-io)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
