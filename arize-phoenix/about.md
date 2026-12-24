See what your AI agent really did, step by step, and find out why the answer was wrong. Arize Phoenix is a free LLM observability tool to trace, evaluate and debug AI apps, and a self-hosted alternative to LangSmith and Langfuse. It records each prompt, answer, document lookup and tool call, with the time and the cost of each one. Then it helps you prove that a change made things better before your users see it. All its features are in the version you host yourself, with no charge for traces or seats.

This template runs Phoenix on Fly.io with sign-in turned on, a disk for your traces and an HTTPS address that your apps can send to from anywhere.

## What you can do with Arize Phoenix

- **Find the step that went wrong.** Open a trace and see the exact prompt, the documents that came back and the tool call that failed.
- **Know what each answer costs.** Phoenix adds up tokens and cost for each call, conversation and project, so the expensive prompt stands out.
- **Score answers, not feelings.** Evaluate with an LLM as the judge, with your own code, or with ratings from people.
- **Turn failures into tests.** Save the bad answers as a data set, change the prompt, and run both versions over the same examples.
- **Keep your prompts in order.** Try versions side by side in the playground, save each one, and tag the one that production uses.
- **Let your coding agent look too.** Phoenix has an MCP server, so OpenAI's Codex or Anthropic's Claude Code can read a failed trace and suggest a fix.

## Arize Phoenix compared with other tools

### Arize Phoenix vs LangSmith

LangSmith is the commercial platform from the makers of LangChain. It is a natural fit for teams that use LangGraph, with hosted plans billed by seats and traces, and self-hosting for enterprise customers. Phoenix can be self-hosted by anyone, and it is built on OpenTelemetry, so it treats all frameworks alike. Pick LangSmith if your team lives in LangChain and wants a vendor to run it. Pick Phoenix if you want your traces on your own server.

### Arize Phoenix vs Langfuse

Langfuse is a popular open source platform for LLM traces, prompts and evaluation, with a cloud version. Hosting it yourself means two containers plus Postgres, ClickHouse, Redis and object storage, which is a good design for very large volumes. Phoenix runs as one container with one database file. Pick Langfuse for a high volume and a team to run it. Pick Phoenix to be up and tracing in minutes.

### Arize Phoenix vs MLflow

MLflow comes from machine learning: experiments, model versions and a registry, and it now traces LLM apps as well. If you train models, MLflow keeps everything in one place. If you build on models from OpenAI, Anthropic or others and care about prompts and agents, Phoenix is more direct. Fly.io has a template for each.

## Arize AX or self-hosting

Arize AI, the company that makes Phoenix, also sells Arize AX, a managed platform. It has a free plan, and the paid ones add longer retention, more volume, custom monitors and dashboards, and enterprise controls. It is the choice for large production systems. See the [Arize pricing page](https://arize.com/pricing/).

Phoenix is the version you run. There are no plan limits, you decide how long to keep traces, and prompts with customer data stay on your own server. That needs a server that is always on, storage, HTTPS and a login page. This template sets them up for you.

## Hosting Arize Phoenix on Fly.io

The template runs Phoenix from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for traces, data sets, prompts and users. Phoenix starts without a login unless you turn it on. Here sign-in is on from the first start, the launch creates the admin password, and it generates the secret that signs sessions and encrypts saved provider keys. The app gets an HTTPS address, so an app on Fly.io, on another cloud or on your laptop can send traces to it.

## Why run Arize Phoenix on Fly.io

- **No missing traces at night.** Your agents work at all hours, and the Machine stays on to receive what they send.
- **Prompts are private.** Traces often hold customer messages. Here they are on your own Volume, encrypted at rest, behind a login.
- **One place for every environment.** Development, staging and production can all report to one address, each in its own project.
- **Close to your agents.** If your agents run on Fly.io too, put Phoenix in the same region and keep the whole stack together.

## After you deploy

1. Save the admin password from the deploy's first step, and sign in as `admin@localhost`.
2. Create an API key in Settings.
3. Set the endpoint and the key in your app, and add Phoenix's tracing for your framework.
4. Run your app once and open the first trace.

The deploy notes below cover the exact settings, updates and backups.

## Questions

### Is Arize Phoenix free?

Yes, to host yourself, with all features and no license key. The source is on GitHub under the Elastic License 2.0, so you may use it inside your company but not sell it as a hosted service. Fly.io bills for the server.

### How much does it cost to self-host Arize Phoenix?

The software costs nothing, so the cost is one Machine and a Volume, however many people sign in. This page shows that monthly cost before you deploy. If you evaluate with an LLM as the judge, its provider bills for those calls.

### What are the alternatives to Arize Phoenix?

LangSmith, if you want a hosted platform around LangChain. Langfuse, for large volumes. MLflow, if you train models as well. Arize AX, if you want Arize to run it for you.

### Which frameworks and models does Phoenix work with?

OpenAI, Anthropic, Google, Amazon Bedrock, LangChain, LangGraph, LlamaIndex, CrewAI, DSPy, the Vercel AI SDK and many more, in Python and TypeScript. Anything that sends OpenTelemetry traces over HTTP can use it.

### Does tracing slow my app down?

Hardly, when you turn on batching. Your app collects traces and sends them in the background, so users don't wait for them.

### Can my team use it?

Yes. The admin invites people from Settings and gives each one a role. Nobody can sign up without an invitation.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set Phoenix's root URL to the new address.

## Deploy Arize Phoenix on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the admin account and the HTTPS address. A few minutes later you sign in, create an API key and watch your agent's first trace arrive.

## Links

- [Arize Phoenix website](https://phoenix.arize.com)
- [Phoenix source on GitHub](https://github.com/Arize-ai/phoenix)
- [Phoenix docs](https://arize.com/docs/phoenix)
- [Arize AX plans](https://arize.com/pricing/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
