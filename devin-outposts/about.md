Give Devin a machine of its own for every task, inside your own Fly.io account. [Devin Outposts](https://docs.devin.ai/cloud/outposts/overview) let Devin, the AI software engineer from Cognition, run its commands, edits and Git work on infrastructure that you control. This template makes that infrastructure for you. Each session gets a separate Linux VM that keeps its disk, sleeps when Devin pauses and is there when the work goes on. Fly.io calls these VMs Sprites.

This template runs the dispatcher that connects your outpost to Sprites, so your team can start a session and pick your own machines from Devin's menu.

## What you can do with Devin Outposts

- **Keep the code on your side.** Checkouts, builds and test runs happen on Sprites in your organization, while Devin plans the work in its own cloud.
- **Run many sessions at once.** Ten people can start ten sessions, and each one works on its own VM, with its own files and ports.
- **Pick up a paused task.** A session that sleeps keeps its uncommitted changes and installed packages, and goes on from there.
- **Skip the setup in every session.** Prepare one template with your repositories and tools, and each new session starts as a copy of it.
- **Start work from Slack.** Mention Devin with the name of your outpost, and the session opens on your machines.
- **Limit where a session can connect.** The network rules of a Devin security profile apply to the Sprite as well.

## Devin Outposts compared with other tools

### Devin Outposts vs one VM of your own

Cognition's worker can turn any machine into an outpost with one command, and for one person that is a fine start. On one machine, though, sessions share the same disk, and the next one can find what the last one left behind. This template starts a clean VM for each session and puts it to sleep when it isn't needed. Pick a single VM for a machine with special hardware. Pick this template for a team.

### Devin Outposts vs a Kubernetes cluster

Cognition publishes an operator that runs outposts on Kubernetes. If your company already has a cluster and people who look after it, use it. If not, a cluster is a lot to run for a coding agent. Here you run one small dispatcher, and Fly.io runs the VMs.

### Devin Outposts vs Amp Orbs on Sprites

Amp Orbs follow the same idea for Amp, another coding agent. The agent's tools run on machines in your account. The choice follows the agent your team uses. Fly.io has a template for each.

## Devin's cloud machines or self-hosting

By default, Devin works on machines that Cognition runs. There is nothing to set up, they can use a browser and a desktop, and for many teams they are enough. See the [Devin plans](https://devin.ai/pricing).

An outpost is for the cases where the place matters. The code has to stay in your account, the work needs your own tools, or you want each session's machine where you can open and inspect it. Outposts come with the Pro, Max and Teams plans. You would normally write an orchestrator that watches the queue, starts machines and cleans them up. This template is that orchestrator, ready to deploy.

## Hosting Devin Outposts on Fly.io

The dispatcher runs on one small VM that stays on, which Fly.io calls a Machine, with no public address and no disk of its own. It watches your outpost's queue. When a session arrives, it copies the prepared template into a new Sprite and starts Devin's worker there. When the session sleeps, so does the Sprite, and when the session ends, the Sprite is deleted. You enter the outpost's name and two tokens in the launch form, and Fly.io keeps them as secrets. There is no port to open and no VPN to set up, because all connections go out.

## Why run Devin Outposts on Fly.io

- **Each session is walled off.** Every Sprite is a hardware-isolated VM, so one session can't read another one's files.
- **Pay for work, not for waiting.** Sprites sleep when Devin pauses, and the dispatcher needs only a small Machine.
- **Limited keys.** The Sprites token works only on machines with the outpost's prefix, so the dispatcher can't touch your other Sprites.
- **Open the machine and look.** Connect to a session's Sprite from your terminal to see what Devin did or to fix something by hand.

## After you deploy

1. Watch the logs until the dispatcher says it is serving your outpost.
2. In Devin, start a session and choose your outpost under Virtual environment.
3. Ask Devin to run `hostname`. The name starts with `outpost-`.
4. Add your repositories and tools to the template, so later sessions start prepared.

The deploy notes below cover the tokens you need first, updates and cleaning up.

## Questions

### What is a Devin Outpost?

An outpost is a named queue of Devin sessions that run on your own machines instead of Cognition's. It shows up as a machine option when you start a session. Devin still thinks and plans in Cognition's cloud.

### Is Devin Outposts free?

Outposts are part of Devin's Pro, Max and Teams plans, and the dispatcher in this template is open source under the Apache 2.0 license. Fly.io bills for the small Machine and for the Sprites while they work. The Devin name and logo belong to Cognition. This template is not made or endorsed by Cognition.

### How much does it cost to self-host Devin's machines?

{cost} The fixed part is the dispatcher. On top of that, each session's Sprite costs compute while Devin works and storage while it sleeps. Your Devin plan is billed by Cognition.

### What are the alternatives?

Devin's own cloud machines, for no setup. A single VM or a Kubernetes cluster, if you already run them. Cognition's docs also list partners for special needs, such as macOS machines or GPUs.

### What do I need before I start?

A Devin plan with Outposts, a shared Linux outpost, a Devin token that may serve it, and a Sprites token from a Fly.io organization with Sprites 2 turned on. The deploy notes show how to make each one.

### Does my code leave my infrastructure?

The checkouts and the commands stay on your Sprites. Devin's model runs in Cognition's cloud, so it receives the parts of the code and the output that it needs to do the work.

### How many sessions can run at once?

Ten by default, and more sessions wait in the queue. You can change the limit in the dispatcher's settings.

### How long does a paused session keep its files?

A paused session's Sprite stays for a day after its last use by default, then it is deleted to save storage. You can set a longer time or keep Sprites until you remove them.

## Deploy Devin Outposts on Fly.io

Create the outpost and the two tokens, choose Deploy and paste them into the form. Fly.io starts the dispatcher and prepares the template, and your next Devin session can run on a machine of your own.

## Links

- [Devin Outposts on Sprites guide](https://docs.fly.io/sprites/integrations/devin-outposts)
- [Source on GitHub](https://github.com/superfly/sprites-devin-outposts)
- [Devin's docs on Outposts](https://docs.devin.ai/cloud/outposts/overview)
- [Devin plans](https://devin.ai/pricing)
- [Turn on Sprites 2](https://docs.fly.io/sprites/sprites-2/overview)
