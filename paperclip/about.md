Run a team of AI agents the way you would run a team of people. [Paperclip](https://paperclip.ing) is a free, open source app where you write down a goal, hire agents such as Anthropic's Claude Code and OpenAI's Codex, and hand them tasks. It looks like a task manager, with an org chart, budgets and approvals behind it. If you have ever lost track of which terminal was doing what, this is the tool for you.

This template sets up Paperclip on a private computer in the cloud, with the coding agents already on it, so you can manage the work from a browser or your phone.

## What you can do with Paperclip

- **Give agents real jobs.** Hire a CEO, an engineer and a marketer, each with a role, a manager and a model of its own.
- **Hand over a goal, not a prompt.** Tasks carry the company's goal with them, so an agent knows why it is doing the work.
- **Cap the spending.** Set a monthly budget for an agent or a whole company. Paperclip warns you as it fills up and pauses the agent at the limit.
- **Stay in charge.** Approve a new hire or a plan before it goes ahead, and pause or reassign any agent.
- **Read back everything.** Every task keeps its conversation, its files and the history of each run in one thread.
- **Run more than one venture.** One Paperclip holds many companies, each with separate agents, tasks and budgets.

## Paperclip compared with other tools

### Paperclip vs OpenClaw

OpenClaw is one assistant that you talk to in your chat apps. Paperclip is the office where many agents work. Its makers put it this way: if OpenClaw is an employee, Paperclip is the company. You can even hire an OpenClaw agent into Paperclip. Pick OpenClaw for a personal assistant. Pick Paperclip when several agents share one goal and somebody has to keep score. Fly.io has a template for each.

### Paperclip vs CrewAI

CrewAI is a framework for developers: you describe a crew of agents in Python and run it from your own code, and its hosted platform bills by workflow executions. Paperclip needs no code. You hire agents and assign tasks on a web page, and it runs the coding agents you already know. Pick CrewAI to build agents into a product. Pick Paperclip to direct a team of agents from a web page.

### Paperclip vs Linear

Linear is a polished issue tracker for product teams, billed for each user, and it lets you assign issues to agents. People stay at the center of it. Paperclip starts from the agents: they have managers, budgets and a shared goal, and the people review. Pick Linear if a human team plans the work and agents help. Pick Paperclip if agents do most of the work and you direct them.

## Hosting Paperclip on Fly.io

Agents that write code run real commands, install packages and leave files behind, so they need a computer that isn't yours. This template gives them a Linux VM of their own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites.

Paperclip arrives already installed, so it is ready about a minute after you deploy, with sign-in turned on and your Anthropic or OpenAI key in place if you give one. Claude Code and Codex are already there. Paperclip brings its own database and backs it up every hour, so there is nothing else to create. The address is private: the browser asks for your Fly.io sign-in before Paperclip asks for its own.

## Why run Paperclip on Fly.io

- **Agents get a computer of their own.** They work in an isolated VM, so a bad command can't reach the files on your laptop.
- **Two sign-ins, not one.** The address asks for your Fly.io sign-in, and then Paperclip asks for its own.
- **The whole company stays on disk.** Tasks, files, agents and their sign-ins survive every sleep.
- **Undo a bad day.** Save a checkpoint before a big change, and restore the whole computer if it goes wrong.
- **Quiet weeks cost next to nothing.** The Sprite sleeps after you leave, and asleep it costs only the data it keeps.

## After you deploy

1. Open Paperclip, create your account and claim the instance. The first person to claim it is the admin.
2. Name your organization and your first agent.
3. Connect a model: sign in with a Claude or ChatGPT subscription, or paste an API key. Paperclip needs one of them to finish its setup.
4. Set the agent's budget, give it a task, and keep the tab open while it runs. The Sprite sleeps after you leave, and that interrupts the run.

The deploy notes below cover teammates, model keys, updates and backups.

## Questions

### Is Paperclip free?

Yes. Paperclip is open source under the MIT license, and you don't need a Paperclip account to run it. You do need one model key or subscription, such as Claude or ChatGPT. You pay Fly.io for the hours your Sprite is awake, and your model provider for what the agents use.

### How much does it cost to self-host Paperclip?

{cost} The larger bill is usually the models. Paperclip's budgets help there: give each agent a monthly limit, and it stops when it reaches it.

### Do agents keep working when I close the tab?

No. Agents work while the Sprite is awake, and it goes to sleep shortly after you leave, which interrupts a run in progress. Keep Paperclip open while a task runs, or hold the Sprite awake for up to an hour with the command in the deploy notes. A schedule doesn't fire while the Sprite is asleep either.

### Which agents work with Paperclip?

Claude Code, Codex, Google's Gemini CLI, Cursor, OpenCode, OpenClaw, Hermes Agent and others, plus your own through a command or an HTTP endpoint. Different agents can use different models in the same company.

### Can my team use it too?

Yes. Let other members of your Fly.io organization open the Sprite's address, then invite them from Paperclip and choose what each may do.

### What are the alternatives to Paperclip?

CrewAI, if you want to write agents in Python. Linear, if people do most of the work. OpenClaw or Hermes Agent, for one assistant. The makers of Paperclip are also working on a hosted version, Paperclip Cloud, which has a waitlist today.

### Is it safe to let agents run commands?

Treat them like a new hire with a laptop. Here that laptop is a separate VM with only the keys you put on it. Give agents limited tokens, ask for approval on the steps that matter, and take a checkpoint before anything risky.

## Deploy Paperclip on Fly.io

Choose Deploy and pick a name. Have a model key or a Claude or ChatGPT subscription ready, because Paperclip's setup asks for one. Fly.io sets up the computer, the agents and a private address. Then claim your instance, connect your model and give your first agent a task.

## Links

- [Paperclip website](https://paperclip.ing)
- [Paperclip source on GitHub](https://github.com/paperclipai/paperclip)
- [Paperclip docs](https://docs.paperclip.ing)
- [Agents that work with Paperclip](https://docs.paperclip.ing/reference/adapters/overview/)
- [Sprites on Fly.io](https://docs.fly.io/sprites)
