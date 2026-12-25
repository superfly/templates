Have every AI model you use in one place, with agents that know their job and files they can read. [LobeHub](https://lobehub.com) is an AI chat workspace that you host yourself, and a self-hosted alternative to OpenAI's ChatGPT and Anthropic's Claude app. It used to be called LobeChat, and more than 80,000 people have starred it on GitHub. Bring your own API keys, pick a model for each conversation, and pay for the tokens you use and not for a seat for each person.

This template runs LobeHub on Fly.io with its own Postgres database, private storage for files, an HTTPS address and a sign-up page that only accepts the people you name.

## What you can do with LobeHub

- **Switch models in the middle of a chat.** Draft with a small, cheap model, then ask a stronger one to check the result, in the same conversation.
- **Build an agent for each job.** Give one agent your house style and another your code review rules, each with its own model and instructions.
- **Put agents in a group.** Let a researcher, a writer and a critic work on the same question, and read how they disagree.
- **Ask your own files.** Upload manuals, contracts or notes to a knowledge base, and an agent finds the passages that answer you.
- **Connect your tools.** Add an MCP server by its address, so an agent can look something up or act on it.
- **Start from somebody else's work.** Paste a GitHub link, and LobeHub finds the skills in it and adds the ones you pick.

## LobeHub compared with other tools

### LobeHub vs ChatGPT

ChatGPT is ready the moment you sign up, and it gets OpenAI's newest features first. Each person on a paid plan has a seat, and the models are OpenAI's. LobeHub works with models from OpenAI, Anthropic, Google, DeepSeek and dozens more, and the chat history is in your own database. Pick ChatGPT if you want one company to run everything. Pick LobeHub if you want to choose the model for each task, or share one API key with your team.

### LobeHub vs Open WebUI

Open WebUI is the best-known self-hosted chat site, with accounts, groups and an admin who decides which models each group can use. It keeps everything on one server and works very well with local models. LobeHub puts agents first: you build them, group them and give each one its own knowledge. Pick Open WebUI for a chat site that an admin manages for many people. Pick LobeHub if you want to work with a set of agents. Fly.io has a template for each.

### LobeHub vs AnythingLLM

AnythingLLM starts from the documents: you make a workspace, fill it, and chat inside it. LobeHub starts from the agent, and documents are one of the things you give it. Pick AnythingLLM if asking a set of files is the whole job. Pick LobeHub if chat, agents and images matter as much as the files. Fly.io has a template for both.

## LobeHub Cloud or self-hosting

LobeHub's makers run a hosted version, LobeHub Cloud. It includes models without API keys of your own, cloud machines for agents and scheduled runs, with a free plan to try it and paid plans that set how much you can use. See [LobeHub's pricing](https://lobehub.com/pricing).

Self-hosting gives you the chat, the agents and the knowledge bases, with your own provider keys and no usage plan. Agents work while the page is open. Scheduled runs need one more service, which the deploy notes name. Chats, agents and files stay in your own database and storage. Doing it by hand means a server, Postgres with the vector extension, S3 storage that browsers can upload to, HTTPS and encryption keys. This template prepares all of that.

## Hosting LobeHub on Fly.io

This template runs LobeHub on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. Chats, agents and knowledge bases are in a Postgres database on Fly.io's Managed Postgres, with vector search turned on. Uploaded files go to a private storage bucket from Tigris, straight from the browser. The launch generates the key that encrypts saved API keys and the one that signs sessions, and asks for the email addresses that may sign up. You can add an OpenAI key at launch, or any provider's key later.

## Why run LobeHub on Fly.io

- **Strangers can't use your API key.** Only the addresses you name can make an account, from the first minute, so an open sign-up page doesn't turn into somebody else's bill.
- **Knowledge bases need no extra vector database.** Managed Postgres has pgvector, so the text and its search index live next to your chats.
- **Chats and keys are protected.** The database is encrypted at rest and reached over your organization's private network. LobeHub encrypts saved provider keys, and Fly.io keeps the key for that in a vault.
- **Your history survives the server.** Chats are in Postgres and files are in the bucket, so replacing or resizing the Machine never touches them.
- **Answers stream without a proxy to tune.** Fly.io passes a model's reply through word by word, as it is written.

## After you deploy

1. Create your account with the email address you entered at launch.
2. Say hello in a new chat, which answers right away if you gave an OpenAI key at launch. For another provider, open Settings, paste its API key and pick one of its models.
3. To use knowledge bases and image generation, add a signing key as the second step shows. LobeHub's docs have a button that makes one.
4. Make your first agent, and give it a file to read.

The deploy notes below cover updates, backups, adding people and your own domain.

## Questions

### Is LobeHub free?

Yes, to run yourself, also at work. Its community license is based on Apache 2.0, with one main condition: you need a commercial license to distribute your own changed version. Your AI provider bills the tokens, and Fly.io bills the server and the database.

### How much does it cost to self-host LobeHub?

{cost} The price covers one Machine and a Managed Postgres database, for as many people as you let in. Upstash Redis is billed for each command, and LobeHub sends none while nobody uses it. Your model provider's bill comes on top, and depends on which models you use.

### What are the alternatives to LobeHub?

ChatGPT and Claude, if you would rather not run anything. Open WebUI, if you want an admin to manage a chat site for a group. AnythingLLM, if you mostly ask questions about documents. LibreChat is another self-hosted chat with support for many providers.

### Is LobeHub the same as LobeChat?

Yes. LobeChat became LobeHub with version 2, which moved from a chat app to a workspace for agents. This template runs the new version, with its server database.

### Which AI models work with LobeHub?

More than 70 providers, including OpenAI, Anthropic, Google, DeepSeek and OpenRouter, each with your own API key. It can also call models you run yourself, with Ollama for example.

### Can my team use it?

Yes. Add their email addresses, or your company's whole domain, and each person gets an account with their own chats and agents. An API key that you set on the server is shared by everyone who can sign up.

### Is there a desktop or phone app?

LobeHub has a desktop app that can connect to your own server once you add a signing key. There are apps for iPhone and Android too, but LobeHub's docs describe them only with its hosted version. On a phone, open your own site in the browser and add it to the home screen.

### Is my data safe?

Your chats are in Managed Postgres, encrypted at rest and backed up every day, and files are in a private bucket. What you ask a model goes to the provider you chose, so pick one you trust with it, or run your own model.

## Deploy LobeHub on Fly.io

Choose Deploy, enter your email address, pick a name and a region, and Fly.io creates the Machine, the database, the storage and the HTTPS address. A few minutes later you sign up, connect a model and build your first agent, in a workspace that belongs to you.

## Links

- [LobeHub website](https://lobehub.com)
- [LobeHub source on GitHub](https://github.com/lobehub/lobehub)
- [LobeHub docs](https://lobehub.com/docs)
- [LobeHub Cloud pricing](https://lobehub.com/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage on Fly.io](https://docs.fly.io/tigris)
