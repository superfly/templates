Give an AI agent a whole computer and watch it work. [Agent Zero](https://agent-zero.ai) is a free, open source AI agent, and a self-hosted alternative to Manus, with a Linux desktop, a browser, a terminal and office apps of its own. Ask for a spreadsheet, a small program or a morning of research, and it does the clicking and typing while you follow along on the screen. You can take the mouse at any moment.

This template puts Agent Zero in the cloud, on a private computer behind a password, so it never runs on your laptop.

## What you can do with Agent Zero

- **Get finished files, not chat text.** Ask for a budget model or a slide deck, and it builds one in LibreOffice that you can open and edit.
- **Send it to the web.** It opens pages, fills in forms, takes screenshots and brings back its sources.
- **Point at what you want changed.** Open your site in the built-in browser, click the part that is wrong, and leave a note for the agent.
- **Work on code.** It clones a repository, edits files, runs the tests and explains what it did.
- **Keep jobs apart.** Each project has its own files, instructions, memory and secrets.
- **Split up big tasks.** It hands parts of a job to other agents and puts their answers together.

## Agent Zero compared with other tools

### Agent Zero vs Manus

Manus is a hosted agent with a cloud computer of its own, so there is nothing to set up, and it works through a long task alone. Each task uses up credits from your plan. Agent Zero is open source, runs on a computer that is yours, and works with the model and the key you choose. Pick Manus if you want to hand over a task and walk away. Pick Agent Zero if you want to watch the work, step in and choose the model.

### Agent Zero vs OpenClaw

OpenClaw lives in your chat apps. You message it from Telegram, WhatsApp or Slack, and it handles the errand. Agent Zero lives in a browser tab, where you see its desktop, its files and every step. Pick OpenClaw for a helper you text on the go. Pick Agent Zero for longer work that you want to watch and correct. Fly.io has a template for each.

### Agent Zero vs Hermes Agent

Hermes Agent, from Nous Research, is built to learn: it writes its own skills and remembers you across chats. Agent Zero is built around the computer: desktop apps, a browser you can annotate, and documents you both edit. Pick Hermes Agent for an assistant that is always on and gets to know you. Pick Agent Zero for hands-on work with files and apps.

### Agent Zero vs OpenHands

OpenHands is made for software teams. It runs coding agents, connects to GitHub, Slack and Linear, and has a hosted version. Agent Zero writes code too, and is a generalist: research, spreadsheets, web forms and design notes are all part of a normal day. Pick OpenHands if code is the whole job. Pick Agent Zero if code is one part of it.

## Hosting Agent Zero on Fly.io

An agent this capable needs somewhere safe to be. Its makers advise running it in an isolated environment, and never handing it your home folder. This template gives it a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

The template installs the official Agent Zero image, turns on its sign-in with a password you choose or one it generates, and passes on your model key if you give one. The address is private too: the browser asks for your Fly.io sign-in before Agent Zero asks for its password. You don't need Docker on your computer, or a server to look after.

## Why run Agent Zero on Fly.io

- **Mistakes stay on its side.** The agent works in an isolated VM, so a bad command can't reach the files on your laptop.
- **Locked from the first start.** Out of the box, Agent Zero asks for no password. Here it has one before it first runs, and your Fly.io sign-in comes before that.
- **Its desk stays as you left it.** Projects, files, memories and settings stay on the disk through every sleep.
- **Go back in time.** Save a checkpoint before a big job, and restore the whole computer if it goes wrong.
- **You don't pay for the nights.** The Sprite sleeps after you leave, and asleep it costs only the data it keeps.

## After you deploy

1. Save the password, open Agent Zero and sign in as admin.
2. Send a first message, and pick your model provider when it asks.
3. Open the Desktop or the Browser next to the chat, and give it something to do there. Keep the tab open while it works, because the Sprite sleeps after you leave.
4. Start a project for each job that needs its own files and memory.

The deploy notes below cover updates, backups and changing the password.

## Questions

### Is Agent Zero free?

Yes. Agent Zero is open source under the MIT license. You pay Fly.io for the hours your Sprite is awake, and a model provider for the answers.

### How much does it cost to self-host Agent Zero?

{cost} The models are usually the larger part. Agent Zero lets you choose a strong model for the main work and a cheaper one for small chores such as naming chats.

### Which models work with Agent Zero?

OpenRouter, Anthropic, OpenAI, Google and many other providers, and you can switch between saved presets. You can also sign in with a ChatGPT account and use OpenAI's Codex models.

### Is Agent Zero safe to run?

It runs real commands, so where it runs matters. Here that is a separate VM that holds only what you put there. Keep your main passwords out of it, give it accounts with limited rights, and read what it plans before it touches money or live systems.

### Does Agent Zero keep working when I close the tab?

No. The Sprite goes to sleep shortly after you leave, which interrupts the task. Keep the tab open during a long job, or hold the Sprite awake for up to an hour with the command in the deploy notes. Scheduled tasks don't run while it sleeps either.

### What are the alternatives to Agent Zero?

Manus, for a hosted agent with nothing to set up. OpenClaw or Hermes Agent, for an assistant in your chat apps. OpenCode or OpenHands, for coding. Paperclip, to manage several agents as a team.

### Can Agent Zero work with files on my own computer?

Yes, if you choose to let it. Its makers have a command-line connector that you install on your computer, and you decide what the agent may read and run there. Without it, the agent sees only its own disk and the files you upload.

## Deploy Agent Zero on Fly.io

Choose Deploy, pick a name, and set a password. Fly.io creates the computer, installs Agent Zero and puts it behind your sign-in. Then open it, connect a model and ask for something you would rather not do yourself.

## Links

- [Agent Zero website](https://agent-zero.ai)
- [Agent Zero source on GitHub](https://github.com/agent0ai/agent-zero)
- [Agent Zero guides](https://github.com/agent0ai/agent-zero/tree/main/docs)
- [Connect your own computer](https://github.com/agent0ai/agent-zero/blob/main/docs/guides/a0-cli-connector.md)
- [Sprites on Fly.io](https://docs.fly.io/sprites)
