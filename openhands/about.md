Hand a coding task to an agent and get working code back, from any browser. [OpenHands](https://openhands.dev) is a free, open source coding agent and a self-hosted alternative to Devin. Tell it what you need, such as a bug fix, a new feature or a set of tests, and it reads the code, edits the files, runs the commands and shows you each step. Teams pick it because they can read its source, choose the model behind it, and keep their code on a computer they control.

This template gives OpenHands a private Linux computer in the cloud, with a password in front of it, so the agent can run any command without touching your laptop.

## What you can do with OpenHands

- **Clear the small tickets.** Hand over the bug that never makes it into the sprint, and review a finished change instead of a plan.
- **Get tests for old code.** Point it at a module with none, and let it write them, run them and fix what fails.
- **Understand a new codebase.** Ask how payments work or where a setting comes from, and get an answer with the files named.
- **Do the dull upgrades.** It bumps a dependency, reads the errors and works through them one at a time.
- **Use the agent you prefer.** The same web app can run Anthropic's Claude Code, OpenAI's Codex, Google's Gemini CLI and OpenCode next to OpenHands' own agent.
- **Turn a repeated job into an automation.** Start from a ready-made one, such as a review of open pull requests, and run it when you need it.

## OpenHands compared with other tools

### OpenHands vs Devin

Devin, from Cognition, is a hosted AI software engineer. You give it work from the web, Slack or a ticket, and it runs in Cognition's cloud on a plan with a usage allowance. OpenHands does the same kind of work with open source code, a model you choose, and a computer that is yours. Pick Devin if you want a finished service with nothing to run. Pick OpenHands if you want to see how the agent works, bring your own model key and keep the code on your side.

### OpenHands vs Claude Code

Claude Code is Anthropic's own coding agent, tuned for Claude and used mostly from a terminal or an editor. OpenHands is a web app that works with models from many companies, and it can even run Claude Code as one of its agents. Pick Claude Code if you live in the terminal and already pay for a Claude plan. Pick OpenHands if you want one page in the browser for several agents and models.

### OpenHands vs OpenCode

Both are open source and let you choose the model. OpenCode began in the terminal, and has a desktop and a web app too. OpenHands is built around its web app, with saved model profiles, automations and a choice of agents. Pick OpenCode for a light agent to pair with. Pick OpenHands to hand over whole tasks and keep them in one place. Fly.io has a template for each.

## OpenHands Cloud or self-hosting

The makers of OpenHands run a hosted version, OpenHands Cloud. You sign in with GitHub, GitLab or Bitbucket, and their servers run the agents. They also sell plans for teams and large companies, with separate accounts, roles, single sign-on and budgets. Those fit when many people need their own access, or when agents must react to GitHub and Slack at any hour. See the [OpenHands plans](https://www.openhands.dev/pricing).

Self-hosting gives you the open source version, with your own model key and no charge for each user or session. Running it yourself usually means preparing a server, setting up a proxy for HTTPS and keeping strangers out. This template does all three.

## Hosting OpenHands on Fly.io

A coding agent installs packages, deletes files and starts servers, so it needs a computer you wouldn't mind losing. This template gives it a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

The template installs OpenHands, turns on its password, and sets up Claude as the model if you give an Anthropic key. The address is private too: the browser asks for your Fly.io sign-in before OpenHands asks for its password. There is no Docker to install and no server to look after.

## Why run OpenHands on Fly.io

- **Mistakes stay on its side.** The agent works in an isolated VM, so a bad command can't reach the files on your laptop.
- **Private from the first start.** A visitor needs your Fly.io sign-in first and the OpenHands password second.
- **Your work is where you left it.** Repositories, conversations and settings stay on the disk through every sleep.
- **Go back in time.** Save a checkpoint before a big change, and restore the whole computer if it goes wrong.
- **You don't pay for the nights.** The Sprite sleeps after you leave, and asleep it costs only the data it keeps.

## After you deploy

1. Save the password, open OpenHands and paste it in the API Key field.
2. Pick an agent, and check the model and its key.
3. Ask the agent to clone one of your repositories into the work folder.
4. Give it a small first task, and keep the tab open while it works. The Sprite sleeps after you leave, and that interrupts the run.

The deploy notes below cover updates, backups and changing the password.

## Questions

### Is OpenHands free?

Yes. OpenHands is open source under the MIT license, and you don't need an OpenHands account to run it. You pay Fly.io for the hours your Sprite is awake, and a model provider for the answers.

### How much does it cost to self-host OpenHands?

{cost} The model is usually the larger part, because a coding agent reads many files for each task. A cheaper model for small jobs helps, and OpenHands lets you save a profile for each.

### Which models work with OpenHands?

Anthropic, OpenAI, Mistral and many other providers, and you can switch models during a conversation. It also accepts an address of your own, such as a gateway that speaks the OpenAI format.

### Is OpenHands safe to run?

It runs real commands, so where it runs matters. Here that is a separate VM that holds only what you put there. Give it a Git token that reaches only the repositories it needs, and review its changes before you merge them.

### Does OpenHands keep working when I close the tab?

No. The Sprite goes to sleep shortly after you leave, which interrupts the run. Keep the tab open during a long task, or hold the Sprite awake for up to an hour with the command in the deploy notes. Scheduled automations don't run while it sleeps either.

### Is Agent Canvas the same as OpenHands?

Agent Canvas is the name of the OpenHands web app, the part you see in the browser. It comes with OpenHands' own agent and can run others beside it.

### What are the alternatives to OpenHands?

Devin, for a hosted AI engineer. Claude Code or OpenCode, for an agent in your terminal. Agent Zero, for a generalist with a desktop. Paperclip, to run several agents as a team.

## Deploy OpenHands on Fly.io

Choose Deploy, pick a name, and add your Anthropic key if you have one. A few minutes later, open the address, paste the password and give the agent its first task.

## Links

- [OpenHands website](https://openhands.dev)
- [OpenHands source on GitHub](https://github.com/OpenHands/OpenHands)
- [Agents that OpenHands can run](https://docs.openhands.dev/openhands/usage/agent-canvas/acp-agents)
- [Ready-made automations](https://docs.openhands.dev/openhands/usage/agent-canvas/prebuilt-automations)
- [OpenHands plans](https://www.openhands.dev/pricing)
- [Sprites on Fly.io](https://docs.fly.io/sprites)
