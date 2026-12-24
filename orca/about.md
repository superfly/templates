Run several coding agents at once and see all of their work in one window. Orca is a free, open source IDE for coding agents, and a popular alternative to Conductor that isn't tied to a Mac. Anthropic's Claude Code, OpenAI's Codex, Google's Gemini CLI and any other agent that runs in a terminal can work side by side, each on its own copy of your code. You watch them, answer their questions, review their changes and send them back with notes.

This template runs Orca on a computer in the cloud and opens it in your browser. Your agents get a machine of their own, your laptop stays free, and Claude Code, Codex and the Gemini CLI are already installed.

## What you can do with Orca

- **Work on several tasks at the same time.** Each agent gets its own Git worktree, a separate copy of the project on its own branch, so a bug fix and a new feature never touch the same files.
- **Pick the right agent for each job.** Give one task to Claude Code and the next to Codex, or give both the same task and keep the better answer.
- **Review before you merge.** Read each diff in Orca, leave a note on the exact line that's wrong, and send the notes back to the agent.
- **Hand off the Git chores.** Orca drafts commit messages and pull requests from the diff, and passes failing checks back to an agent to fix.
- **See everything on one screen.** Split the window into agents, terminals and diffs, and jump between projects with a shortcut.
- **Let agents run freely, away from your files.** They install packages and run commands on their own computer, not on the laptop that holds your photos and passwords.

## Orca compared with other tools

### Orca vs Conductor

Conductor, now part of Meta, is a polished Mac app for running agents in parallel, with cloud workspaces on its paid plans. It is closed source and supports a short list of agents. Orca is open source, runs on macOS, Windows, Linux and, as here, on a server, and works with any agent that has a command line. Pick Conductor if you work on a Mac and want its makers to run the cloud side. Pick Orca if you want open source, your choice of agent and your own server.

### Orca vs T3 Code

T3 Code is also open source, and also runs agents from a browser. It is built around chat threads, with a light interface that stays out of the way. Orca is closer to a full IDE, with split panes, terminals and a place for every project. Pick T3 Code if you like to work in a chat. Pick Orca if you want to see the terminals and the code while the agents work. Fly.io has a template for both.

### Orca vs Claude Code in a terminal

One agent in one terminal needs no other tool, and that is still the simplest way to start. Orca earns its place at the second agent, when you begin to lose track of which terminal is waiting for you and which branch it's on.

## Hosting Orca on Fly.io

Orca is mostly known as a desktop app, but it also has a server that you use from a browser. Setting that up yourself means a Linux machine, a long list of desktop packages, an HTTPS address and a safe way to sign in.

This template does it for you. It installs Orca on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. Claude Code, Codex and the Gemini CLI are already on it. Its HTTPS address is private to your Fly.io organization, and Orca adds a lock of its own: a browser must be paired with a one-time link before it can open anything.

## Why run Orca on Fly.io

- **Your agents get their own computer.** Each Sprite is a hardware-isolated VM. An agent that runs the wrong command does it there, not on your laptop.
- **Pick up where you left off.** Your projects, branches, installed tools and paired browsers are on the Sprite's disk, and they are there after every sleep.
- **Pay for the hours you work.** The Sprite sleeps after you close the tab, and a sleeping Sprite costs only its stored data.
- **Private twice over.** A visitor needs a Fly.io sign-in and a paired browser.
- **Work from any computer.** Open the address on another machine, pair its browser, and the same projects and agents are in front of you.

## After you deploy

1. Copy the pairing command from this page and run it in a terminal on your computer, with the [Fly CLI](https://docs.fly.io/flyctl/install) installed. It prints a link that works once.
2. Open the link in your browser. If Fly.io asks you to sign in first, sign in and open the link again.
3. Choose Add project and clone a repository into the `work` folder.
4. Open a terminal in Orca, run `claude` or `codex`, and sign in to the account you already have. Then start a second one.

Keep the tab open while your agents work, because the Sprite sleeps when nobody is connected. The deploy notes below cover pairing more browsers, updates and backups.

## Questions

### Is Orca free?

Yes. Orca is open source under the MIT license. You bring your own agents, so Claude Code, Codex and the others use the subscriptions or API keys you already pay for.

### How much does it cost to self-host Orca?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to Orca?

Conductor, if you want a Mac app with a hosted cloud. T3 Code, if you prefer a chat. OpenCode, if you want one open source agent with its own web page.

### Which coding agents work with Orca?

Any agent that runs in a terminal, including Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode, Amp and Goose. Three of them, Claude Code, Codex and the Gemini CLI, are already installed. You add others from an Orca terminal the way their docs describe.

### Is Orca hard to set up?

Not with this template. The setup script installs everything, and pairing your browser takes one command and one click. After that you sign in to your agent as you would on your own computer.

### Is it safe to let coding agents run commands?

It's safer on a computer that holds nothing else. The agents can do anything on their Sprite, including becoming root, but they can't reach your laptop. Give them only the repositories and keys the work needs, and treat a pairing link like a password.

### Can my team use it?

You can let every member of your Fly.io organization open the address, and pair a browser for each of them. Everyone then shares the same projects and the same agent accounts, so for separate accounts, deploy one Orca for each person.

## Deploy Orca on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, installs Orca and gives it a private HTTPS address. A few minutes later you pair your browser, clone a repository and put your first two agents to work.

## Links

- [Orca website](https://orca.dev)
- [Orca source on GitHub](https://github.com/stablyai/orca)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
