Build a chatbot that knows your documents, or a workflow that reads, decides and writes, without a team of engineers. [Dify](https://dify.ai) is a self-hosted platform for building LLM apps in the browser. You draw the steps on a canvas, connect the model you like, add your own files, and publish the result as a web page or an API. People pick it because prompts, document search (RAG), logs and the published app are in one place.

This template gives you your own Dify on Fly.io, with its database, document search and plugins ready. It suits a company that wants AI tools for its staff, a developer who needs an AI backend this week, and an agency that builds assistants for one client at a time.

## What you can do with Dify

- **Answer questions from your own documents.** Upload PDFs, Word files or web pages. Dify splits them up and finds the right parts, and the model answers from them and names its sources.
- **Draw workflows on a canvas.** Connect models, conditions, loops, code and web requests, then run one step at a time to see what it does.
- **Use any model.** Install OpenAI, Anthropic, Google, Mistral, Ollama and many others from the Marketplace, and change the model of an app without rebuilding it.
- **Publish in one click.** Each app gets its own web page and an API, and a chatbot also gets a chat bubble for your website.
- **See what people ask.** Dify keeps the conversations, the cost in tokens and the ratings, so you know which answers to improve.
- **Start work on a schedule or an event.** A workflow can run every morning, or when another service calls its address.

## Dify compared with other tools

Dify covers the whole path from a prompt to a published app. Other tools go deeper on one part of it.

### Dify vs n8n

n8n automates work between business apps, with ready connections to hundreds of services, and it has AI steps too. Dify starts from the AI: prompts, document search, agents, and a chat page for the people who use them. Pick n8n if AI is one step in a longer business process. Pick Dify if the AI app is what you want to ship. Fly.io has a template for each.

### Dify vs Langflow

Langflow is a smaller server, close to the code, and each of its parts is Python that a developer can edit. Dify adds the things around the flow: published pages, user feedback, logs and a team workspace. Pick Langflow if developers want to design a flow and keep control of the code. Pick Dify if people who don't write code will build and run the apps. Fly.io has a template for each.

### Dify vs Open WebUI

Open WebUI is a private chat page for a team, much like ChatGPT, and people pick a model and talk. Dify is where you build the assistants themselves, each with its own instructions, documents and steps. Pick Open WebUI if your team only needs a place to chat. Pick Dify if you want to make apps for other people. Fly.io has a template for each.

## Dify Cloud or self-hosting

The makers of Dify run Dify Cloud, with a free plan to try it and paid plans for teams. The plans set how many runs, members, apps and documents you get, and Dify looks after the servers. See [Dify's pricing page](https://dify.ai/pricing) for the plans.

With your own copy, none of those plan limits apply. You add as many members, apps and documents as the server can hold, and your documents and conversations stay in your own database. You pay for the server and for the models you use. You also look after updates.

## Hosting Dify on Fly.io

Dify is a group of services, and this template sets up all of them on one VM that stays on, which Fly.io calls a Machine. The web interface, the API, the background workers, the plugins and the code sandbox run side by side. Managed Postgres holds your apps and the search index for your documents. Files and plugins are on a disk, which Fly.io calls a Volume.

Dify can run small pieces of Python or JavaScript in a workflow, and it runs them in a sandbox. In this template, that code can work with text, numbers and JSON. It can't open network connections, read Dify's files or start other programs. So code in one workflow can't reach your database or your other apps. To call a web service, use an HTTP Request step, which can reach public addresses only.

## Why run Dify on Fly.io

- **Your documents live on your own server.** They are in your database and on an encrypted disk, and the setup's passwords and keys are encrypted in a vault. Only the model provider that you pick also sees the text that Dify sends it.
- **Close to your people.** Pick a region near your team or your customers when you deploy.
- **Always on.** Published apps answer at any hour, and scheduled workflows run on time.
- **Backups.** Managed Postgres makes them for you, and Fly.io takes a daily snapshot of the disk.
- **Nobody else can claim it.** The first page asks for a password that only you have.

## After you deploy

1. Copy the setup password and make your admin account.
2. Install a model provider and paste its API key.
3. Create an app from one of Dify's examples, and change it.

The deploy notes below cover email, updates, backups and your own domain.

## Questions

### Is Dify free?

The Community Edition is free to run yourself. Its license is Apache 2.0 with two extra conditions. You need permission from Dify's makers to run one copy as a service for many separate customers, and you keep the Dify logo in the interface. You pay for the server and the models. Dify is a trademark of LangGenius, Inc. This template is not affiliated with or endorsed by Dify.

### How much does it cost to self-host Dify?

{cost} The price covers the server, the disk and the database. Your model provider bills you for the tokens.

### Which models work with Dify?

Most of them. The Marketplace has providers for OpenAI, Anthropic, Google, Mistral, Amazon Bedrock and OpenRouter, and one for any service with an OpenAI-compatible API. You can also connect Ollama on another server.

### Can I put a Dify chatbot on my website?

Yes. Publish the app, copy the code that Dify shows, and paste it into your page. Visitors see a chat bubble.

### Can Dify answer from my own documents (RAG)?

Yes. Upload PDFs, Word files or web pages to a knowledge base, and add it to an app. Dify finds the parts that match each question, the model answers from them, and the answer names its sources.

### Can several teams use it?

Yes, in one workspace. You invite members and give each one a role, such as editor or admin. Separate workspaces for each team are a feature of Dify Enterprise.

### Does it include Dify's new Agent preview?

Not yet. The preview gives a model its own Linux shell, which needs three more services and stronger walls between them. You can still build an agent that picks its own tools, with the Agent type in the menu.

### What are the alternatives to Dify?

n8n, if you automate business apps. Langflow, if developers want to stay close to the code. Open WebUI, if your team only needs a private chat page. Dify Cloud, if you want Dify without a server.

## Deploy Dify on Fly.io

Deploy the template, make your account and connect one model. Then upload a document that people ask you about every week, and build the assistant that answers for you.

## Links

- [Dify website](https://dify.ai)
- [Documentation](https://docs.dify.ai)
- [Dify Cloud pricing](https://dify.ai/pricing)
- [Marketplace](https://marketplace.dify.ai)
- [Source code](https://github.com/langgenius/dify)
