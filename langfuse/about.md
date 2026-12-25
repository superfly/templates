Find out why your AI app gave that answer, what it cost, and whether your last change made it better or worse. [Langfuse](https://langfuse.com) is an open source LLM observability platform and a self-hosted alternative to LangSmith. It records every prompt, answer, tool call and token as one trace you can open and read. Prompt management, evaluations and test datasets are in the same place, so you can go from a bad answer to a tested fix without changing tools.

This template runs the full Langfuse stack on Fly.io, with ClickHouse, Postgres, a queue and file storage already connected, and your account ready when you open it.

## What you can do with Langfuse

- **Debug an agent step by step.** Open a trace and see each model call, document lookup and tool call in order, with the exact input and output. A timeline shows which step was slow.
- **See where the money goes.** Langfuse adds up tokens and cost by model, user, session and feature, so you know which customer or prompt drives the bill.
- **Change a prompt without a deploy.** Keep prompts in Langfuse with versions and labels. Move the `production` label to a new version and your app picks it up. Move it back if it was a mistake.
- **Score real answers.** Let a model act as the judge, run your own checks, collect thumbs up and down from users, or have your team review answers in a queue.
- **Test before you ship.** Turn bad answers into a dataset, run the old and new versions over it, and compare the results side by side.
- **Watch the trends.** Build dashboards for quality, cost and response time, and get an alert when a number crosses your limit.

## Langfuse compared with other tools

### Langfuse vs LangSmith

LangSmith is the commercial platform from the makers of LangChain, and it fits teams that build with LangChain and LangGraph. Hosting it yourself is part of the Enterprise plan and needs a license key. Langfuse is open source, anyone can host it, and it has integrations for LangChain, the OpenAI SDK, LlamaIndex, the Vercel AI SDK, LiteLLM and many more. Pick LangSmith if you want LangChain's own hosted tools. Pick Langfuse if you want your traces on your own server, whatever framework you use.

### Langfuse vs Arize Phoenix

Arize Phoenix covers much of the same ground in one small container with one database file. It is quick to start and light to run. Langfuse stores traces in ClickHouse, a database made for searching and adding up very large tables, and its prompt management and team features go further. Pick Phoenix for one developer or a small project. Pick Langfuse when several people work on the app and the traces keep growing. Fly.io has a template for each.

### Langfuse vs Helicone

Helicone works as a proxy. You send model calls through it, and it logs them with very little code. In 2026 Mintlify bought it, and Helicone is now in maintenance mode with security updates and bug fixes. Langfuse records from inside your app, so it also sees the steps between model calls. Pick Helicone if you already use it and logging calls is enough. Pick Langfuse for a new project, or for agents with many steps.

## Langfuse Cloud or self-hosting

Langfuse Cloud is the hosted version from the team that makes Langfuse. It has a free plan to try it, and the paid plans add more usage, longer access to your data and support. Nobody has to look after a server. See the [Langfuse pricing page](https://langfuse.com/pricing).

The version you host has the same core: tracing, prompts, evaluations, datasets and dashboards, with no limit on users or usage. You decide how long to keep traces, and prompts that hold customer data stay in your own account. Some company features need a paid license, such as project-level roles, audit logs and automatic data retention. Pick Cloud to start in a minute with nothing to run. Pick self-hosting to keep your data close and stop counting units.

## Hosting Langfuse on Fly.io

Langfuse is several programs that must find each other: a web app, a worker, ClickHouse, Postgres, a queue and an object store. Connecting them by hand is most of the work of hosting it, and this template does it for you.

The web app, the worker, ClickHouse and the queue run on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for your traces. Users, projects and prompts go to a Managed Postgres database, and raw events, images and exports go to a Tigris bucket. The launch generates the passwords and encryption keys, makes your account and your first project, and turns off sign-up for everyone else. You get an HTTPS address, so an app on Fly.io, on another cloud or on your laptop can send traces to it.

## Why run Langfuse on Fly.io

- **Nothing to wire up.** Two databases, a queue and a bucket are connected on the first start. There is no Compose file to edit.
- **Private from the first minute.** Sign-up is closed before the app has an address, and ClickHouse and the queue answer only inside the Machine.
- **Room for more traces.** Traces add up. When the disk gets full, one command makes it bigger, and Langfuse keeps the history.
- **Close to your app.** Your app loads its prompts from Langfuse, so run both in the same region and they arrive sooner.
- **Backups without a script.** Fly.io backs up the Postgres database and takes a snapshot of the traces disk each day.

## After you deploy

1. Sign in with your email and the password from the launch. Your organization and first project are already there.
2. Open the project's settings and create an API key pair for your app.
3. Set the two keys and your app's address in your code's environment, add the Langfuse SDK or an integration, and run your app once.
4. Open **Tracing** and read your first trace.

The deploy notes below cover adding teammates, email, updates and backups.

## Questions

### Is Langfuse free?

Yes. The core of Langfuse is open source under the MIT license, and you can host it for any number of users and traces. A paid license adds company features such as audit logs and project-level roles. You pay Fly.io for what the app runs on.

### How much does it cost to self-host Langfuse?

{cost} The software costs nothing, so you pay for one Machine with its disk and a small Managed Postgres database, plus the bucket once you store a lot of files. It stays the same when you add people.

### What are the alternatives to Langfuse?

LangSmith, if you build with LangChain and want a hosted platform. Arize Phoenix, for a lighter tool in one container. Opik from Comet, another open source platform with evaluation and prompt tools. MLflow, if you train models as well.

### Does Langfuse work with OpenAI, Anthropic and LangChain?

Yes. There are SDKs for Python and JavaScript, and integrations for OpenAI, Anthropic, LangChain, LlamaIndex, the Vercel AI SDK, LiteLLM and many other tools. Langfuse also accepts OpenTelemetry traces, so other languages can send to it.

### Does Langfuse slow down my app?

The SDKs send traces in the background, so your users don't wait for them. Prompts are cached inside your app after the first load.

### Can Langfuse see my prompts and customer data?

No, its makers can't. Your traces stay in your own Fly.io account and your own bucket. This template also turns off the usage reports that a self-hosted Langfuse sends to its makers.

### Can my whole team use it?

Yes. Invite people to your organization and choose what each can do there. Sign-up is closed by default, so open it for a moment while a new teammate makes an account. The deploy notes show how.

### Do I need to know ClickHouse to host Langfuse?

No. Langfuse creates and updates its own tables, and the template sets ClickHouse up to run on a small server. You need to look at it only when you want more disk or memory.

## Deploy Langfuse on Fly.io

Choose Deploy, type your email, and pick a region. Fly.io creates the databases, the bucket and the Machine, and a few minutes later you can sign in. Create an API key, add it to your app, and watch the first trace arrive.

## Links

- [Langfuse website](https://langfuse.com)
- [Langfuse documentation](https://langfuse.com/docs)
- [Langfuse on GitHub](https://github.com/langfuse/langfuse)
- [Self-hosting guide](https://langfuse.com/self-hosting)
