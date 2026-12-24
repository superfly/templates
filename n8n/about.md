Automate the work between your apps without paying for every step. [n8n](https://n8n.io) is a workflow automation tool that you host yourself, and a popular alternative to Zapier and Make for technical teams that want control of their data and their bill. You build each workflow on a visual canvas: a trigger such as a schedule, a webhook or a chat message, then any of more than 1,000 integrations, your own APIs and databases, and the AI models you choose. When a step needs logic of its own, you write it in JavaScript, or a little Python, in a Code node. The self-hosted Community edition is free, however busy your workflows get.

This template runs n8n on Fly.io with its own Postgres database and an HTTPS address, so your first workflow is a few minutes away.

## What you can do with n8n

- **Take the busywork out of your tools.** Pull new orders from your store's API every morning, merge them with last week's numbers and post a summary in Slack.
- **React the moment something happens.** Each workflow can have its own webhook URL, so a payment, a form or a GitHub event starts it.
- **Onboard a new hire in one run.** Create their accounts in Slack, Jira and Notion from a single workflow.
- **Build AI agents that use your tools.** Connect a model from OpenAI, Anthropic, Google or another provider, give it your APIs as tools, and have a person approve a step before the agent takes it.
- **Hand your workflows to AI assistants.** The MCP Server Trigger node offers them as tools to assistants such as Anthropic's Claude and to coding agents.
- **Start from a template.** [n8n's library](https://n8n.io/workflows) has thousands of ready-made workflows. Copy one, connect your accounts and turn it on.

## n8n compared with other tools

People usually weigh n8n against hosted automation services, and against other tools they can run themselves.

### n8n vs Zapier

Zapier is a hosted service with a very large app catalog and an easy start. It bills by tasks, and every successful action step is one task, so a ten-step workflow that runs a thousand times uses ten thousand. n8n Cloud counts a whole run as one execution however many steps it has, and the self-hosted Community edition has no execution bill at all. Pick Zapier for simple automations with nothing to run. Pick n8n for multi-step workflows, custom code and a bill that doesn't grow with every step.

### n8n vs Make

Make is hosted too, with a visual builder made for people who don't write code. Its plans are sold in monthly credits, and its free plan runs a scenario at most every 15 minutes. n8n gives you the same kind of canvas, plus code steps, AI agent nodes and the choice to run it on your own server.

### n8n vs Node-RED

Node-RED is a free, open source flow editor from the OpenJS Foundation, light enough for a Raspberry Pi and popular for devices and industrial data. n8n is built around business apps instead: ready-made nodes for hundreds of online services, saved credentials, AI agents and a history of every run. If your flows talk to sensors over MQTT, look at Node-RED. If they talk to Slack, Stripe and your CRM, n8n fits better. Fly.io has a template for each.

## n8n Cloud or self-hosting

n8n sells a hosted version, n8n Cloud, and gives away the self-hosted Community edition.

n8n Cloud lets you try n8n with nothing to set up. n8n runs the servers and the updates, and its plans are priced by executions a month. Self-hosting gives you full control over where your data lives and how n8n is set up, and the Community edition has almost the whole feature set for free. What it leaves out is mostly for larger teams: SSO, shared projects, sharing workflows and credentials between users, environments and Git version control come with n8n's paid Business or Enterprise license. See n8n's [pricing page](https://n8n.io/pricing/) for the Cloud plans.

Running n8n yourself usually means a server, a database, HTTPS and secrets to look after. This template sets all four up for you on Fly.io.

## Hosting n8n on Fly.io

The template runs n8n from its official Docker image on one VM that stays on, which Fly.io calls a Machine, with the 1 GB of memory n8n needs. It creates a Postgres database on Fly.io's Managed Postgres and connects n8n to it over your organization's private network, and the files your workflows produce go into that database too. Code nodes run in n8n's own task runner, a second container that never gets the encryption key or the database password. The launch generates n8n's encryption key, keeps it as a Fly.io secret, and points n8n's editor and webhook URLs at the app's HTTPS address, so webhooks work from the first run. You choose the region, and there is nothing else to configure.

## Why run n8n on Fly.io

- **Webhooks always answer.** The Machine stays on behind an HTTPS address, so webhooks get a reply and schedules fire on time.
- **A real database from day one.** Managed Postgres keeps workflows and run history off the Machine, encrypted and backed up every day.
- **Your data stays where you put it.** n8n and its database run in the region you choose and talk over your private network.
- **Secrets stay secret.** Fly.io keeps the encryption key and the database password encrypted in a vault and hands them to n8n when it starts.
- **Room to grow.** Move to a larger Managed Postgres plan from the dashboard, or give the Machine more memory with one line in `fly.toml`.

## After you deploy

1. Open the app and create the owner account right away. Until someone does, anyone who opens the URL can.
2. Build your first workflow, or import one from n8n's template library.
3. Invite your team from Settings, under People & access.

The deploy notes below cover updates, backups and your own domain.

## Questions

### Is n8n free?

The self-hosted Community edition is free under n8n's Sustainable Use License, for your own business or personal use, though you can't resell n8n as a service. Paid licenses add team features such as SSO. On Fly.io you pay only for the Machine and the database.

### How much does it cost to self-host n8n?

{cost} n8n charges nothing for the Community edition. You pay for the server and the database, here one Machine and a Managed Postgres database, and never for each run or step.

### What are the alternatives to n8n?

Zapier and Make, if you would rather not run anything. Node-RED, if your flows are about devices. n8n Cloud, if you want n8n itself without a server.

### Can I move from n8n Cloud to self-hosted n8n?

Yes. Export your workflows from the n8n Cloud console, or one at a time from each workflow's menu, and import them into your new instance. Exports don't carry secrets, so you connect your credentials again.

### Is n8n hard to set up?

Not with this template. Fly.io creates the Machine, the database, the secret and the HTTPS address, and you only create the owner account. Building workflows needs no code, and the Code node is there when you want it.

### Does n8n work with AI models?

Yes. Its AI Agent node works with models from OpenAI, Anthropic, Google and others, can call your APIs and other workflows as tools, and can wait for a person to approve a step.

### Can the Code node run Python?

Yes, for occasional runs. It uses much more CPU than JavaScript and can't import modules.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set n8n's editor and webhook URLs to the new address.

### Is my data safe?

Workflows and run history live in Managed Postgres, which is encrypted at rest and backed up every day. n8n encrypts every saved credential with a key that only your app holds, kept as a Fly.io secret.

## Deploy n8n on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database and the HTTPS address for you. A few minutes later you open n8n, create the owner account and build your first workflow, on infrastructure you control.

## Links

- [n8n website](https://n8n.io)
- [n8n source on GitHub](https://github.com/n8n-io/n8n)
- [n8n docs](https://docs.n8n.io)
- [n8n plans and pricing](https://n8n.io/pricing/)
- [Move from n8n Cloud to self-hosted](https://support.n8n.io/article/migrating-from-cloud-to-self-hosted)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
