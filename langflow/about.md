Build an AI agent by connecting boxes, test it in a chat, and call it from your app the same afternoon. Langflow is an open source visual builder for AI agents and RAG apps, and a low-code alternative to writing LangChain code from the start. Drag in a model, a prompt, your documents and some tools, and you can see and test each step. When you need something special, you open a component and change its Python. Each flow is also an API and a tool for other agents, with no extra work.

This template runs Langflow on Fly.io with sign-in turned on, a disk for your flows and an HTTPS address, so your team and your apps can use it from anywhere.

## What you can do with Langflow

- **Show a working agent this week.** Start from a ready-made flow, swap in your own prompt and tools, and try it in the playground.
- **Chat with your documents.** Load PDFs or web pages, connect a vector database, and build a question-and-answer bot over them.
- **Change the model in seconds.** Try the same flow with models from OpenAI, Anthropic, Google or Ollama, and compare the answers.
- **Give your app an AI feature.** Call a flow over the API from your website or backend, and change the flow later without a new release of the app.
- **Hand your flows to other agents.** Langflow works as an MCP server, so Anthropic's Claude, Cursor and other MCP clients can use a flow as a tool.
- **Let several agents share a job.** One agent plans, and others search, write or check, on the same canvas.

## Langflow compared with other tools

### Langflow vs n8n

n8n automates work between business apps and has AI steps too. Its strength is hundreds of ready connections, such as Slack, Google Sheets and your CRM. Langflow's strength is the AI part: prompts, retrieval, agents and the Python behind them. Pick n8n if AI is one step in a business process. Pick Langflow if the AI is the product. Fly.io has a template for each.

### Langflow vs Dify

Dify is a wider platform. It adds a finished chat page, app management and monitoring for a whole team, in a setup of many services. Langflow is one server, close to the code, and every component is Python that you can edit. Pick Dify if people who don't write code will run many AI apps. Pick Langflow if developers want to design and prototype quickly, and keep control.

### Langflow vs Flowise

Flowise was the other well-known drag-and-drop builder for LLM apps, and its GitHub repository is now archived. If you are looking for a new home, Langflow uses the same idea of nodes on a canvas. Flows don't import from one to the other, so you rebuild them, and most common nodes have a match.

### Langflow vs LangChain

LangChain is a code library, not an app. Code gives you full control, tests and version history. Langflow lets you find the right design faster, and shows it to people who don't read code. Many teams design in Langflow, then call the flow from their own code.

## Hosting Langflow on Fly.io

Langflow Desktop is fine for trying ideas, but other people and other apps can't reach your laptop. This template runs the official Langflow image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for your flows, users and saved keys. The Machine stops when nobody uses it and starts again on the next visit or API call. The launch turns automatic sign-in off, creates your admin account, and generates the key that encrypts the API keys you save. It also gives the app an HTTPS address and enough memory for Langflow to start.

## Why run Langflow on Fly.io

- **From canvas to API at one address.** The flow you just tested is already online, so your app can call it over HTTPS.
- **Locked by default.** An open Langflow lets strangers run code and spend your model credit. Here every visitor signs in, and new accounts wait for the admin's approval.
- **Next to your data.** With one setting, flows reach a database, a vector store or an internal API on your organization's private network, with no public address.
- **Idle time costs less.** The Machine stops between sessions while you build, and one setting keeps it on when real users arrive.

## After you deploy

1. Save the admin password from the deploy's first step, and sign in. Langflow takes about a minute to start.
2. Under Settings, Global Variables, add your model's API key.
3. Create a flow from a template and select Playground to talk to it.
4. Open the flow's Share menu for the API call that runs it from your code.

The deploy notes below cover updates, backups, private network access and how to keep Langflow always on.

## Questions

### Is Langflow free?

Yes. Langflow is open source under the MIT license, for commercial use too, with no limit on flows or users. Your model provider bills for its usage, and Fly.io bills for the server.

### How much does it cost to host Langflow?

The software costs nothing, so the cost is one Machine, which stops when idle, and a small Volume. This page shows the most it costs in a month before you deploy. Model usage is separate. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Langflow that runs a few hours a day can fit in it, because it stops when nobody uses it.

### What are the alternatives to Langflow?

n8n, if you automate business apps. Dify, if you want a full platform for AI apps. LangChain or another library, if you prefer code. Langflow Desktop, if you only want to try it on your own computer.

### Do I need to know Python to use Langflow?

No. You can build useful flows with the components that come with it. Python helps when you want to change a component or write a new one.

### Is Langflow good for production?

Yes, for many internal tools and small apps. A flow gets a stable API address, saved keys are encrypted, and access needs a sign-in or an API key. For steady traffic, keep the Machine always on, so callers don't wait for it to start.

### Can I move flows from my laptop to the server?

Yes. Export the flow as a JSON file from Langflow on your computer and import it in the new one. Then add your API keys again under Global Variables.

### Is it safe to put Langflow on the internet?

Not without sign-in, because anyone who can edit a flow can run Python on the server. This template requires a password and holds new accounts until you approve them. Approve only people you trust, and install updates soon after they come out.

### Which models and databases does it support?

Models from OpenAI, Anthropic, Google, Mistral, Groq and others, plus Ollama. For vectors, it works with Pinecone, Weaviate, Qdrant, pgvector and more.

## Deploy Langflow on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the admin account and the HTTPS address. A few minutes later you sign in, open a starter flow and have an agent to talk to.

## Links

- [Langflow website](https://www.langflow.org)
- [Langflow source on GitHub](https://github.com/langflow-ai/langflow)
- [Langflow docs](https://docs.langflow.org)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
