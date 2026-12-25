Send a message from your phone, and come back to finished work. OpenClaw is a free, open source AI agent that lives in the chat apps you already use, such as WhatsApp, Telegram, Slack and Discord. It remembers what you tell it, runs jobs on a schedule, and works with files and commands on a computer of its own. You may know it by its first names, Clawdbot and Moltbot. It's a self-hosted alternative to assistants such as OpenAI's ChatGPT, with the AI model you choose.

This template runs OpenClaw on Fly.io on a private server that never goes to sleep, with no public address for strangers to find. A few minutes after you choose Deploy, you connect a model and say hello.

## What you can do with OpenClaw

- **Ask from any chat.** Send "turn these notes into a packing list for Lisbon" from Telegram, and read the answer there.
- **Start the day informed.** Ask for a briefing every weekday at 7, with the news and the topics you follow.
- **Stop carrying reminders.** Tell it what to follow up on and when, and it writes to you at the right time.
- **Hand over research and first drafts.** It can compare products, summarize long pages, and draft an email or a post for you to check.
- **Give it real work.** It writes scripts, sorts files and runs commands on its own server.
- **Add skills.** Install ready-made ones from ClawHub, OpenClaw's library, or write your own in plain text.

## OpenClaw compared with other tools

### OpenClaw vs Hermes Agent

These are the two names people compare for a personal agent of their own. Both are open source, both work in chat apps, and both have a Fly.io template. OpenClaw connects to more chat apps, and a nonprofit foundation runs the project. Hermes Agent, from Nous Research, is known for learning: it turns finished work into skills by itself. Pick Hermes if you want an agent that adapts to how you work. Pick OpenClaw if you want the bigger community and the widest choice of chat apps and add-ons.

### OpenClaw vs ChatGPT

ChatGPT is a polished app with strong models, and there's nothing to run. OpenClaw comes to you, in your own chats, and has a computer to work on. You can change the model whenever you like, and its memory is a set of text files that you can read and edit. Pick ChatGPT for quick answers in a finished app. Pick OpenClaw for jobs that repeat, and for an assistant that writes to you first.

### OpenClaw vs Claude Code

Anthropic's Claude Code is made for programming: you sit with it in a project and build. OpenClaw is made for the rest of the day, when you're away from the keyboard and something still has to get done. Pick Claude Code to write software. Pick OpenClaw for an assistant that's always on and answers in chat. Plenty of people use both.

## Hosting OpenClaw on Fly.io

You can run OpenClaw on a laptop, but it stops when the lid closes, and it works right next to your own files and passwords. A server of its own fixes both. This template runs OpenClaw on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for its memory, settings, chats and keys.

The usual worry with a server is the open door. OpenClaw can run commands, so a control page on the public internet is a risk. Here there's no such page. You open it through a private tunnel from your own computer, with a token made at the deploy. Telegram, WhatsApp, Slack and Discord still work, because OpenClaw connects out to them.

## Why run OpenClaw on Fly.io

- **It answers at 3 a.m.** The Machine stays on, so chats get a reply and scheduled jobs run on time.
- **No door on the street.** The app has no public address, so a scan of the internet doesn't find it.
- **Your laptop stays out of it.** Commands run on the Machine, away from your own files.
- **It keeps its memory.** Everything OpenClaw saves about you is on an encrypted Volume. Fly.io takes a snapshot every day and keeps it for 5 days.
- **Nothing to put together.** The private connection, the token and the disk are set up for you.

## After you deploy

1. Open the private tunnel with the command that the deploy shows, and sign in with your token.
2. Choose Set up a model, and connect an AI provider.
3. Say hello in the browser, and tell it your name and what you'd like help with.
4. Connect Telegram or another chat app in the settings, and send your first message from your phone.

The deploy notes below cover the tunnel, the token, updates and backups.

## Questions

### Is OpenClaw free?

Yes. It's open source under the MIT license, with no paid edition. Two things cost money: the server, which Fly.io bills, and the AI model, which your provider bills.

### How much does it cost to run OpenClaw?

The server is one Machine that stays on, and a Volume. This page shows that monthly cost before you deploy. The model is a separate bill, and it depends on how much you ask and which model answers. Set a spending limit with your AI provider on the first day, and use a cheaper model for everyday chat.

### Is OpenClaw safe to run?

Treat it like a new helper with keys to the office. It can run commands and use the accounts you connect, and a web page or a message can try to trick it. So start small, give it accounts of its own where you can, and review what it sends. A server away from your laptop and with no public address removes two of the big risks. In direct chats, OpenClaw answers strangers with a code until you approve them.

### Which chat apps work with OpenClaw?

With this template, use the ones that OpenClaw connects out to, such as Telegram, WhatsApp, Discord, Slack and Matrix. Telegram is a good first choice, because it needs only a bot token. Google Chat, Microsoft Teams and SMS need a public address, so they don't fit this private setup.

### Which AI models can I use?

Models from Anthropic, OpenAI, Google and many others, or OpenRouter for one key that covers most of them. You can switch at any time, and your memory and chats stay.

### Do I need to know how to code?

No. You copy one command into a terminal each time you want to open the settings page. The rest happens in the browser and in your chat app.

### What are the alternatives to OpenClaw?

Hermes Agent is the closest. AstrBot suits bots for group chats, and n8n suits automations with fixed steps. All three have a Fly.io template. If you don't want to run anything, use ChatGPT or Claude.

### Can my family or team share it?

Yes, if you trust each other, because everyone who gives it orders shares what it can reach. For people who need to be kept apart, deploy one for each.

## Deploy OpenClaw on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and your private token. A few minutes later you have an assistant with a memory, a schedule and a computer. Give it something small to do first.

## Links

- [OpenClaw website](https://openclaw.ai)
- [OpenClaw docs](https://docs.openclaw.ai)
- [OpenClaw source on GitHub](https://github.com/openclaw/openclaw)
- [Chat apps](https://docs.openclaw.ai/channels)
- [Security guide](https://docs.openclaw.ai/gateway/security)
- [ClawHub skills](https://clawhub.ai)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
