Hand your coding work to an AI agent that lives on its own computer, and open it from any browser. [OpenCode](https://opencode.ai) is a free, open source coding agent: an alternative to Anthropic's Claude Code, OpenAI's Codex and Cursor that works with the model you choose. Tell it what you want changed, and it reads the code, edits the files, runs the tests and tells you what it did. Developers pick it because it isn't tied to one AI company, and because they can read every line of the agent itself.

This template gives you OpenCode in the browser, on a cloud computer where it can run any command without touching your laptop.

## What you can do with OpenCode

- **Fix a bug from anywhere.** Describe it, such as "the date is a day off for users in Tokyo", and let the agent find the cause, fix it and run the tests.
- **Learn a codebase in an afternoon.** The plan agent reads and explains without editing files, so ask how sign-in works before you change it.
- **Start something new.** Ask for a small app, and watch the files appear in a clean Linux computer with room to install anything.
- **Change your mind.** In a Git project, `/undo` takes back an answer along with its file changes, and `/redo` brings them back.
- **Switch models when one gets stuck.** Move from Claude to GPT or an open model in the same project.
- **Teach it your ways.** Add skills for tasks you repeat, and MCP servers for the tools you use.

## OpenCode compared with other tools

### OpenCode vs Claude Code

Claude Code is Anthropic's own agent, tuned for Claude and included in Claude's paid plans. OpenCode is open source and works with models from Anthropic, OpenAI, Google and many others, and it has free models to start with. Pick Claude Code if you already pay for a Claude plan and want Anthropic's tool. Pick OpenCode if you want to choose the model, or host the agent and its web app yourself.

### OpenCode vs Cursor

Cursor is a code editor with AI all through it, plus agents that run in Cursor's cloud, sold as a subscription. OpenCode isn't an editor: it is an agent with a terminal, a desktop app and a web app. Pick Cursor if you want to write code by hand with AI beside you. Pick OpenCode if you'd rather describe the work and review the result, with your own keys and your own server.

### OpenCode vs Codex

Codex is OpenAI's coding agent, and it comes with ChatGPT plans. It is a good choice if you use OpenAI's models only. Pick Codex if ChatGPT is already your tool. Pick OpenCode if you want to use OpenAI's models one day and another company's the next.

## Hosting OpenCode on Fly.io

A coding agent runs real commands: it installs packages, deletes files and starts servers. By default OpenCode does that without asking, so the best place for it is a computer you wouldn't mind losing. This template gives it one. OpenCode runs on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

The template installs OpenCode, starts its web app, sets a password and hands it your Anthropic key if you give one. The address is private too: the browser asks for your Fly.io sign-in before OpenCode asks for its password. There is no server to prepare and no Docker file to write.

## Why run OpenCode on Fly.io

- **A mistake stays in the box.** The agent works in an isolated VM, so a bad command can't reach the files on your laptop.
- **Your project is where you left it.** Code, sessions and settings stay on the disk through every sleep.
- **Go back in time.** Save a checkpoint before a big change, and restore the whole computer if it goes wrong.
- **You don't pay for the nights.** The Sprite sleeps when you leave, and asleep it costs only the data it keeps.
- **Any computer will do.** The work happens on the Sprite, so a borrowed laptop or a tablet with a recent browser is enough.

## After you deploy

1. Open the app, sign in to Fly.io if the browser asks, choose Use password and enter yours.
2. Ask the agent to clone one of your repositories, or to start a new project.
3. Connect another provider in the web app if you want more than Claude and the free models.
4. Push your work to Git when you like the result.

The deploy notes below cover updates, permissions, changing the password and sharing with a team.

## Questions

### Is OpenCode free?

Yes. It is open source under the MIT license, and it comes with some free models that have a daily limit. Several of them may learn from what you send, so use your own key for private code. For other models, the provider whose key you use bills the usage. Fly.io bills the server. This template is not built by the OpenCode team and is not affiliated with it in any way. OpenCode and the OpenCode logo are trademarks of Anomaly.

### How much does it cost to self-host OpenCode?

{cost} The software costs nothing, so the cost is the server: here, one Sprite, billed by Fly.io for the time it is awake and the data it keeps. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to OpenCode?

Claude Code and Codex, from the companies that make the models. Cursor and GitHub Copilot, if you want AI inside an editor. If you want a normal editor in the browser with no agent, code-server has a Fly.io template too.

### Which models work with OpenCode?

Models from Anthropic, OpenAI, Google and many more, plus open models through providers such as OpenRouter. You connect a provider with an API key or a sign-in, and you can switch in the middle of a project. OpenCode's makers also sell model access, and you don't need it to use the agent.

### Can I use OpenCode in the browser?

Yes, that is what this template sets up. The web app shows the chat, the files and the changes. It needs a recent Chrome, Edge, Firefox or Safari.

### Is it safe to let an AI agent run commands?

It is safer on a computer that holds only the project. The agent can still change anything on the Sprite and use any key you give it, so give it only the access it needs. You can also make it ask before each command.

### Does OpenCode keep working when I close the tab?

Keep the tab open while it works. The Sprite goes to sleep soon after the last connection closes, and it picks up from the same files when you come back.

### Can my team share one OpenCode?

Yes, with care. You can open the address to everyone in your Fly.io organization, and they share one password and one set of keys. For separate projects, a Sprite for each person is cleaner.

## Deploy OpenCode on Fly.io

Choose Deploy, set a password, and add an Anthropic key if you have one. Fly.io creates the Sprite and installs OpenCode. Then open the address and give your agent its first task.

## Links

- [OpenCode website](https://opencode.ai)
- [OpenCode docs](https://opencode.ai/docs)
- [OpenCode web app](https://opencode.ai/docs/cli/web)
- [OpenCode permissions](https://opencode.ai/docs/permissions)
- [OpenCode source on GitHub](https://github.com/anomalyco/opencode)
- [Sprites](https://docs.fly.io/sprites)
