Let your coding agents work on machines you own, and close your laptop while they do. [Amp Orbs](https://docs.fly.io/sprites/integrations/amp-orbs) are the cloud computers where Amp, the coding agent, runs commands, edits files and tests its work. This template lets you self-host them. Each Orb gets a Linux VM of its own in your Fly.io organization, and each one keeps its disk and sleeps when the work stops. Fly.io calls these VMs Sprites. You keep using Amp as you do today, only the machines change, and Amp doesn't charge for Orbs you host yourself on its Hobby, Individual and Teams plans.

This template runs the small service that connects Amp to your organization, so your next Amp thread can start in an Orb of your own.

## What you can do with Amp Orbs on Sprites

- **Start a long task and leave.** The agent works in the cloud, so it goes on when your laptop is closed, and you check on it from your phone.
- **Run several agents at once.** Each thread has its own machine, so two agents never fight over one checkout, one port or one test database.
- **Come back to the same machine.** Continue an old thread, and its files and installed tools are where the agent left them.
- **Let the agent do the whole job.** It can install packages, start your app and run the full test suite, with admin rights on a machine where nothing else lives.
- **Keep the code in your own account.** Working files and build output sit on Sprites in your organization, next to your other apps.
- **Set it up once for the team.** Register the provider for your Amp workspace, and everyone can start threads on it.

## Amp Orbs on Sprites compared with other tools

### Amp Orbs on Sprites vs Amp on your laptop

On your laptop, Amp uses the files and tools you already have, and there is nothing to set up. It also uses your battery, your ports and your credentials, and it stops when the lid closes. Pick the laptop for quick edits that you watch. Pick Orbs for long tasks, for several tasks at once, and for code you would rather not run next to your own files.

### Amp Orbs on Sprites vs Orbs on Docker

Amp's docs show how to run Orbs as Docker containers on a server you manage. That works well if you have a big machine with room to spare, and you look after its disk, its memory and the isolation between containers. With Sprites, each Orb is a separate VM with hardware isolation, it is created when a thread needs it, and there is no host to size or patch.

### Amp Orbs on Sprites vs Devin Outposts

Devin Outposts do the same for Devin, the coding agent from Cognition: Devin thinks in its own cloud, and its commands run on your machines. The choice follows the agent your team uses. Fly.io has a template for each.

## Amp-hosted Orbs or self-hosting

Amp's own Orbs need no setup. They also keep running processes through a pause and start new threads from a prepared copy of your project, and Amp says they give the best experience. If those matter most, use them. See [Amp's pricing](https://ampcode.com/pricing).

Self-host when the place matters, because you want the code and the machines in your own account, on the same bill and near the same private services as the rest of your work. Amp doesn't charge for self-hosted Orbs on its Hobby, Individual and Teams plans. To build it yourself, you would write a program that creates, pauses and deletes machines on Amp's request. This template is that program, already running.

## Hosting Amp Orbs on Sprites on Fly.io

One small VM, which Fly.io calls a Machine, stays on and holds the connection to Amp. It has a disk of its own, a Volume, for its records, and it has no public address, because it only calls out. When a thread needs an Orb, it creates a Sprite. When Amp pauses the Orb, the Sprite goes to sleep, and when you delete the thread, the Sprite goes too. You enter two tokens and a name prefix in the launch form, and Fly.io keeps them as secrets.

## Why run Amp Orbs on Sprites on Fly.io

- **Idle Orbs sleep.** You can keep dozens of old threads. A sleeping Sprite uses no compute, and you pay only for the storage it holds.
- **A wall around each agent.** Every Orb is its own hardware-isolated VM, so a mistake in one thread stays in that thread.
- **A token with narrow rights.** The service can touch only Sprites with your prefix, not the rest of your organization.
- **From agent to production in one place.** The app your agent builds can deploy to the same Fly.io organization that its Orb runs in.

## After you deploy

1. Open Orbs in Amp's settings and check that your provider is connected.
2. Start a thread on it and ask the agent to run `hostname`.
3. Find the new Sprite in your Fly.io dashboard.
4. Make the provider your default Orb.

The deploy notes below cover the tokens you need before you start, updates and token renewal.

## Questions

### What is an Amp Orb?

An Orb is a cloud computer for one Amp thread. The agent runs its commands there instead of on your laptop, with your code, your tools and a terminal you can open. It pauses when the work stops and comes back when you send another message.

### Is it free?

The connecting service is open source under the MIT license, and Amp doesn't charge for self-hosted Orbs on its Hobby, Individual and Teams plans. Fly.io bills for the small Machine and for the Sprites while they work, and the model usage is billed by Amp, or by your own provider if you connect a subscription or an API key. The Amp name and logo belong to Amp. This template is not made or endorsed by Amp.

### How much does it cost to self-host Amp Orbs?

{cost} The fixed part is the small Machine that stays connected. The rest follows your use: Sprites cost compute while agents work and storage while they sleep.

### What do I need before I start?

An Amp account, a Fly.io organization with Sprites 2 turned on, and two tokens: one from Amp's Orbs settings, and a Sprites token limited to your prefix. The deploy notes show where to get each one.

### What are the alternatives to Amp Orbs on Sprites?

Amp's own hosted Orbs, for the least setup. Docker or Kubernetes, if you already run a cluster. Devin Outposts, if your team uses Devin.

### Is it safe to let the agent do what it wants?

The agent has admin rights on its own Sprite and can change anything there. It can't reach the files of another Orb or your laptop. Give it only the credentials that its task needs, as you would on any machine.

### Is it ready for my whole team?

Try it with a few threads first. The integration is new, and custom images and Amp's project snapshots aren't supported yet. Commands, saved files, short pauses and deletion all work with real Orbs.

## Deploy Amp Orbs on Sprites on Fly.io

Get the two tokens, choose Deploy and paste them into the form. Fly.io starts the service, it connects to Amp, and your next thread can run on a machine in your own organization.

## Links

- [Amp Orbs on Sprites guide](https://docs.fly.io/sprites/integrations/amp-orbs)
- [Source on GitHub](https://github.com/superfly/amp-orbs-on-sprites)
- [Amp's docs on self-hosted Orbs](https://ampcode.com/docs/orbs/self-hosted)
- [Amp pricing](https://ampcode.com/pricing)
- [Turn on Sprites 2](https://docs.fly.io/sprites/sprites-2/overview)
