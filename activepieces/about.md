Hand the copying and pasting between your apps to a flow that never forgets a step. [Activepieces](https://www.activepieces.com) is an open source automation tool with a visual builder that people outside engineering can use: pick what starts the flow, add the steps, and publish. It connects to hundreds of apps, from Gmail, Slack and Google Sheets to Stripe and HubSpot, and it can hand a step to an AI model when a rule isn't enough. Many teams pick it as a self-hosted alternative to Zapier, because runs on your own server have no fee.

This template hosts Activepieces on Fly.io as one server with its database and queue built in, so there is nothing else to set up or pay for. You get an HTTPS address for the builder and for your webhooks, and the first account you create is the admin.

## What you can do with Activepieces

- **Answer new leads in minutes.** A form entry goes to your CRM, the right person gets a Slack message, and the lead gets an email with a link to book a call.
- **Let AI sort the inbox.** A step reads each support email, labels it as billing, bug or question, and drafts a reply for a person to send.
- **Ask a human before it matters.** Pause a refund flow until your manager presses approve in an email or in Slack, then carry on.
- **Build the Monday report on Sunday night.** Pull sales from Stripe and visits from your analytics, put them in a sheet and send the summary to the team.
- **Keep small data beside your flows.** Use the built-in tables for a list of customers or open orders, with no other database to set up.
- **Give your AI assistant hands.** The built-in MCP server lets Claude, Cursor and other assistants use the apps that you connected.

## Activepieces compared with other tools

The usual question is whether to pay for each step in the cloud or to run the tool yourself. These four come up most.

### Activepieces vs Zapier

Zapier connects to thousands of apps, far more than anyone else, and it needs no setup at all. It counts each task that a workflow completes, so a busy workflow with many steps costs more every month. Pick Zapier if you depend on a rare app or never want to think about a server. Pick Activepieces if your flows run often and you want them on your own infrastructure.

### Activepieces vs n8n

n8n is the stronger tool for developers: more control over data, code in the middle of a workflow, and a larger community of examples. Activepieces is easier for a marketing or operations team, with a step-by-step builder instead of a canvas of nodes. Its core is under the MIT license, while n8n uses a fair-code license. Pick n8n if engineers will build most of the workflows. Pick Activepieces if the whole company will. Fly.io has a template for n8n too.

### Activepieces vs Make

Make has a rich visual canvas and a large catalog, and it bills credits for each action that a scenario performs. It's a hosted service only. Pick Make if you like to see complex branching drawn out and your volume is modest. Pick Activepieces if you want to host it yourself and stop counting operations.

## Activepieces Cloud or self-hosting

Activepieces also sells a cloud service that is billed by credits, and it keeps the servers running for you. Your own server has no credits: a flow can run as often as the Machine can handle. The free edition includes the builder, the app connections, AI steps, tables and the MCP server.

Some features for larger companies need a paid license on your own server too: saved agents and the built-in chat, single sign-on, SCIM, custom roles, audit logs, your own branding, Git sync between environments, and outside secret managers.

## Hosting Activepieces on Fly.io

This template runs Activepieces from its official Docker image on one VM that stays on, which Fly.io calls a Machine. The builder, the run queue and an embedded Postgres database share that Machine, and your flows, connections and past runs are stored on a volume that stays through restarts and updates. The launch generates the encryption key and the session key, and gives the app an HTTPS address. You choose a name and a region.

This is the setup Activepieces offers for one person or a small team. Flows run one at a time at first, and one setting raises that. If many people will build flows, or flows run all day, start on Managed Postgres and Redis instead. The deploy notes list the settings.

## Why run Activepieces on Fly.io

- **Schedules fire and webhooks land.** The Machine never goes to sleep, so the 6 a.m. flow runs at 6 a.m. and a payment webhook finds someone home.
- **No meter on your flows.** The price follows the size of the server, not the number of runs or steps.
- **Your app logins are encrypted.** Activepieces encrypts each saved connection with your own key, the volume is encrypted at rest, and the key sits in Fly.io's encrypted vault.
- **Daily snapshots.** Fly.io copies the volume every day, and you can take a snapshot yourself before an update.
- **Reach your private services.** Flows can call other apps in your Fly.io organization over the private network, such as an internal API that has no public address.
- **Room to grow.** Give the Machine more CPU and memory, and raise the number of runs at once when the queue gets long.

## After you deploy

1. Open the sign-up page as soon as the app is ready, and create the admin account.
2. Choose Build a Flow, and start from scratch or from a ready-made one.
3. Connect the first two apps, test each step and publish.
4. Save a copy of the encryption key, which a restored backup needs.

The deploy notes below cover email, more runs at once, updates, backups and your own domain.

## Questions

### Is Activepieces free to self-host?

Yes. The core is open source under the MIT license, with no limit on flows or runs. Features for larger companies, such as single sign-on and audit logs, are under a separate paid license.

### How much does it cost to self-host Activepieces?

{cost} The price covers the Machine, with the database and the queue on it, and the volume. If your flows call an AI model or another paid service, that company bills you for it.

### Is Activepieces a good alternative to Zapier?

Yes, if the apps you need are in its list, which has several hundred and keeps growing. For an app that is missing, use the HTTP step or write a small piece in TypeScript. Zapier still wins on the number of ready connections.

### Can Activepieces use OpenAI or Claude?

Yes. Add your key from OpenAI, Anthropic or another provider, and use AI steps to write, sort or extract text. Agents can also choose which tools to use for a task.

### Does Activepieces need Postgres and Redis?

Not for a small setup. It has an embedded Postgres database and a queue in memory, and this template uses both. Its makers recommend a separate Postgres and Redis for a busy team, and there is no tool to move the embedded database there later, so choose before you build a lot.

### Can other people sign up on my server?

No. The first account becomes the admin, and after that new people need an invitation. Create that first account right after the launch.

### Do I need to know how to code?

No. Most flows are built by picking apps and filling in fields. If you do write code, a Code step runs TypeScript or JavaScript with npm packages. Give access only to people you trust, because those steps can read the server's settings.

### What are the alternatives to Activepieces?

Zapier, if you need the largest choice of apps and nothing to host. Make, if you like to draw complex branches and your volume is modest. n8n, if developers will build most of the workflows.

## Deploy Activepieces on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, its volume and an HTTPS address. A few minutes later you can publish your first flow and give its webhook to another app.

## Links

- [Activepieces website](https://www.activepieces.com)
- [Activepieces source on GitHub](https://github.com/activepieces/activepieces)
- [Activepieces docs](https://www.activepieces.com/docs)
- [List of app connections](https://www.activepieces.com/pieces)
- [Activepieces pricing and paid features](https://www.activepieces.com/pricing)
- [Activepieces with separate Postgres and Redis](https://www.activepieces.com/docs/install/options/docker-compose)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
