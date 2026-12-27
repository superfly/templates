Keep your automations moving when dozens of them start at once. [n8n](https://n8n.io) is a workflow automation tool that you host yourself, and a popular alternative to Zapier and Make for technical teams. This template runs it in queue mode, the setup n8n recommends when one process is no longer enough: the editor and webhooks stay in one process, and a separate worker runs the workflows. A long import or a burst of webhooks waits its turn in a queue instead of slowing down everyone who has the editor open.

You get n8n, a worker, the queue and a Postgres database on Fly.io, already connected, with an HTTPS address for your webhooks.

## What you can do with n8n with workers

- **Take webhook bursts.** A sale starts and hundreds of orders arrive in a minute. Each one gets a place in the queue, and the worker takes several at a time.
- **Run heavy jobs in working hours.** Sync a large CRM or go through thousands of rows while your team keeps building in the editor.
- **Give AI agents time to think.** An agent that calls a model and several tools can take minutes. The worker carries it, and new webhooks still get in.
- **Serve several teams from one n8n.** Marketing's nightly report and support's ticket routing share a queue, so neither one blocks the other's editor.
- **Restart without losing the line.** Jobs that wait in the queue are saved, and the worker picks them up when it's back.
- **Start from a template.** [n8n's library](https://n8n.io/workflows) has thousands of ready-made workflows, and you can import them here too.

## n8n with workers compared with other tools

The first choice is between this and a plain n8n. After that come the hosted services and the tools made for code.

### n8n with workers vs plain n8n

In plain n8n, one process does everything: it shows the editor, answers webhooks and runs each workflow. It's cheaper and has fewer parts, and it's plenty for a person or a small team. Pick plain n8n if your workflows are short and only a few run at once. Pick n8n with workers if the editor feels slow while workflows run, if webhooks arrive in bursts, or if one long job holds up the rest. Fly.io has a template for each.

### n8n with workers vs Zapier

Zapier is fully hosted and connects to more apps than anyone else, and it bills by tasks, so every successful action step counts. A busy workflow with many steps is where that adds up. Pick Zapier if you want nothing to run and your volume is low. Pick n8n with workers if your volume is high, because a thousand more runs on your own server add no fee.

### n8n with workers vs Make

Make is a hosted visual builder that sells monthly credits, and each action in a scenario uses some. n8n gives you a similar canvas, plus code steps and AI agent nodes, on a server you control. Pick Make if you like its editor and don't want to run a server. Pick n8n with workers if you count your runs in the thousands.

### n8n with workers vs Temporal

Temporal is a system for developers who write long-running processes in code, with retries and state that survive failures. It's stronger than n8n when a process must never lose a step, and it has no visual builder. Pick Temporal if engineers will write and test each process as code. Pick n8n with workers if you want to draw the workflow, connect it to business apps and still handle a real load.

## n8n Cloud or self-hosting

n8n Cloud is n8n's own hosted version. n8n runs the servers, and its plans are priced by executions a month, where one run of a workflow is one execution. It's the quickest way to try n8n.

Self-hosting makes sense when volume grows. The free Community edition has no limit on executions, and queue mode with workers is part of it. A few things for larger companies need a paid license on your own server too: SSO, sharing workflows and projects between people, more than one main process, and the page that shows your workers in the editor. See n8n's [pricing page](https://n8n.io/pricing/) for the plans.

## Hosting n8n with workers on Fly.io

The template runs three containers on one VM that stays on, which Fly.io calls a Machine: n8n itself, a worker from the same official image, and Valkey, a free Redis-compatible store that holds the queue. The main process receives a webhook or a schedule and puts the run in the queue. The worker takes it, runs it and writes the result to a Managed Postgres database on your organization's private network.

The launch generates one encryption key and gives it to both processes, so the worker can use the credentials you save in the editor. The queue sits on a volume and answers only inside the Machine. You choose a name and a region.

## Why run n8n with workers on Fly.io

- **Four parts, one launch.** Queue mode normally means a main process, a worker, Redis and Postgres to connect by hand. Here they're connected when the app starts.
- **No cold start for a webhook.** The Machine stays on behind an HTTPS address, so nothing has to wake up first.
- **Grow one step at a time.** All containers share the one Machine. Give it more CPU and memory, or let the worker take more jobs at once. When you outgrow it, move the queue to an app of its own and run workers on more Machines.
- **A database with backups.** Managed Postgres keeps your workflows and run history off the Machine, encrypted and backed up every day.
- **Close to your other apps.** Workflows can call private services in your Fly.io organization with no public address.

## After you deploy

1. Open the app and create the owner account right away. Until someone does, anyone who opens the URL can.
2. Save a copy of the encryption key. The deploy notes have the command.
3. Build a workflow with a webhook, publish it and call its URL. The worker runs it.
4. Moving from another n8n? Export your workflows there and import them here, then connect your credentials again.

The deploy notes below cover more jobs at once, more workers, updates, backups and your own domain.

## Questions

### Is n8n with workers free?

Yes, the software is. The self-hosted Community edition includes queue mode and workers, under n8n's Sustainable Use License, for your own business or personal use. You can't resell n8n as a service.

### How much does it cost to self-host n8n with workers?

{cost} The price covers the Machine with all three containers, the queue's volume and the database. n8n charges nothing for each run or step.

### When do I need n8n workers?

When one process can't keep up: the editor is slow while workflows run, webhooks time out during a burst, or a long job delays short ones. If none of that happens, plain n8n is the better choice.

### What is n8n queue mode?

It's a way to split n8n in two. The main process receives triggers and puts each run in a Redis queue. Workers take runs from the queue, do the work and save the results in Postgres.

### How many workflows can run at the same time?

The worker takes ten at a time, which is n8n's default. You can raise that number, and give the Machine more CPU and memory to match.

### Can I add more workers?

Yes. A second worker is one more container on the same Machine. To put workers on Machines of their own, run the queue as a separate app that all of them can reach.

### What are the alternatives to n8n with workers?

Plain n8n, if your load is light. n8n Cloud, Zapier or Make, if you don't want to run a server. Temporal, if your team would rather write long-running processes in code.

## Deploy n8n with workers on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the queue, the database and the HTTPS address. A few minutes later you create the owner account and send your first webhook to the worker.

## Links

- [n8n website](https://n8n.io)
- [n8n source on GitHub](https://github.com/n8n-io/n8n)
- [n8n docs on queue mode](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/enable-queue-mode)
- [n8n plans and pricing](https://n8n.io/pricing/)
- [Workflow templates from n8n](https://n8n.io/workflows)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
