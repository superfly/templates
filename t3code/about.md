Give your coding agents a computer of their own, and run them from a browser tab. [T3 Code](https://t3.codes) is a free, open source app that puts Anthropic's Claude Code, OpenAI's Codex, OpenCode and other coding agents behind one fast chat interface. It uses the agents and subscriptions you already have, so there is no new plan to buy and no markup on tokens. People pick it as an open alternative to Conductor and to the agent makers' own desktop apps.

This template runs T3 Code on a private server that you open in your browser, with Claude Code and Codex already installed. Start a task, watch it work, and leave your laptop out of it.

This template is unofficial: it is not affiliated with, endorsed by or maintained by T3 Tools, Inc. It installs their official release unchanged. T3 Code and its logo are their trademarks.

## What you can do with T3 Code

- **Keep every agent in one place.** Start a thread with Claude, start the next with Codex, and see both in the same list instead of in two apps.
- **Change your mind halfway.** Switch models in the middle of a thread, or let one agent hand part of a task to another.
- **Run tasks in parallel.** A thread can work in its own Git worktree, a separate copy of the project, so two agents don't overwrite each other.
- **Go from idea to pull request.** Read the diff, then commit, push and open the pull request with one button.
- **Stay in control.** Choose how much an agent may do by itself, and approve the steps you want to see first.
- **Let an agent check its own work.** The server has a browser that agents can use to open the page they just built.

## T3 Code compared with other tools

### T3 Code vs Conductor

Conductor, now part of Meta, runs a team of agents from a Mac app, and its paid plans add hosted cloud workspaces that you can share with teammates. It is closed source. T3 Code is open source under the MIT license, runs on any system and lets you host the server yourself. Pick Conductor for a finished Mac app with a managed cloud. Pick T3 Code for an open tool that runs on a machine you control.

### T3 Code vs Orca

Both are open source and run many agents side by side. Orca is an IDE, with split terminals and a long list of features. T3 Code is a chat with your agents, and it keeps the interface small and quick. Pick Orca if you want to see every terminal. Pick T3 Code if you want to describe the work and read the diff. Fly.io has a template for both.

### T3 Code vs the Codex and Claude desktop apps

The apps from OpenAI and Anthropic are made for their own agents, and they get new features for those agents first. T3 Code runs agents from both, and from others, in one window. If you use one agent and like its app, stay with it. If you switch between agents, T3 Code saves you the switching.

## Hosting T3 Code on Fly.io

T3 Code has a server, which runs the agents, and a web app that connects to it. The server needs a machine that has your code, your agents and an address you can reach safely from elsewhere. That last part is why most people keep it on a laptop.

This template puts it on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Claude Code and Codex are already there, along with the browser that agents use for previews. The HTTPS address is private to your Fly.io organization, and T3 Code opens only in a browser that you pair with a one-time link.

## Why run T3 Code on Fly.io

- **Agents work on their own computer.** A Sprite is a hardware-isolated VM, so an agent with permission to run anything can't touch the files on your laptop.
- **Your setup stays put.** Repositories, threads, installed packages and paired browsers are on the Sprite's disk and survive every sleep.
- **It costs almost nothing when you stop.** The Sprite sleeps soon after you close the tab, and a sleeping Sprite costs only its stored data.
- **Same threads, any computer.** Pair the browser at work and the one at home, and carry on with the same thread.

## After you deploy

1. Copy the pairing command from this page and run it in a terminal on your computer, with the [Fly CLI](https://docs.fly.io/flyctl/install) installed. It prints a link that works once.
2. Open the link in your browser. If Fly.io asks you to sign in first, sign in and open the link again.
3. On the Welcome page, set up Claude or Codex with the account you already have.
4. Add a project from the `work` folder, start a thread and describe what you want.

Keep the tab open while an agent works, because the Sprite sleeps when nobody is connected. The deploy notes below cover pairing, updates and backups.

## Questions

### Is T3 Code free?

Yes. The code is open source under the MIT license, and the app doesn't sell tokens. Your agents use the subscription or API key you sign in with, and their makers bill you as usual.

### How much does it cost to self-host T3 Code?

{cost} The software costs nothing, so the Sprite is the whole cost. Asleep, it costs only its stored data. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to T3 Code?

Conductor, if you want a Mac app with a hosted cloud. Orca, if you want a full IDE around your agents. OpenCode, if you want an open source agent with a web page of its own.

### Which agents does T3 Code support?

Claude Code, Codex, OpenCode, Grok Build, Antigravity, Kiro, Pi and any agent that speaks the Agent Client Protocol. Claude Code and Codex are already installed here. The others work once you install them on the Sprite and sign in.

### Can I use my Claude or ChatGPT subscription?

Yes. T3 Code runs the agents themselves, so you sign in to Claude Code or Codex the way you normally do. If your plan includes that agent, T3 Code uses the same plan.

### Can I use T3 Code from my phone?

The web app opens in a phone's browser: sign in to Fly.io, then open a pairing link made for the phone. The separate T3 Code phone apps can't pass the Sprite's private sign-in by themselves. They connect through T3 Connect, which this template doesn't set up.

### Is it safe to give an agent a whole computer?

This is a good computer to give it, because nothing else is on it. The agent can change anything on the Sprite but can't reach your own machine. Add only the repositories and keys the task needs, and treat a pairing link like a password.

## Deploy T3 Code on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs T3 Code and gives it a private HTTPS address. A few minutes later you pair your browser, sign in to your agent and start the first thread.

## Links

- [T3 Code website](https://t3.codes)
- [T3 Code source on GitHub](https://github.com/pingdotgg/t3code)
- [T3 Code docs](https://github.com/pingdotgg/t3code/tree/main/docs)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
