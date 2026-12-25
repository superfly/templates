Use the best model for each question, and stop paying for three chat subscriptions. [LibreChat](https://www.librechat.ai) puts models from OpenAI, Anthropic, Google and hundreds more in one chat window that you host yourself: a free, open source alternative to ChatGPT for one person, a family or a whole team. You pay the AI providers for what you use, not for each seat, and the chat history stays in your own database. People pick it because it feels familiar from the first minute, and because they can change models in the middle of a conversation.

This template gives you LibreChat with its database, search and file storage already connected, on an HTTPS address, so the first thing you do is create your account.

## What you can do with LibreChat

- **Change models mid-chat.** Draft a contract with OpenAI's GPT, then ask Anthropic's Claude to find the holes in it, in the same conversation.
- **Give a team one place to ask.** Ten people share one API key and pay for tokens, where a subscription would charge for ten seats.
- **Build an agent for a job.** Write its instructions, give it tools, and share it with the people who need it: one that answers from your price list, or one that turns meeting notes into tickets.
- **Connect your tools with MCP.** Let a model look up a customer or open an issue through any MCP server you add.
- **Find that answer from March.** Search every conversation you've had, whichever model wrote it.
- **Try an idea twice.** Fork a conversation at any message, take it somewhere else, and keep the original.

## LibreChat compared with other tools

### LibreChat vs ChatGPT

ChatGPT is ready the moment you sign up and gets OpenAI's newest features first. Each paid user costs a monthly fee, and the models are OpenAI's. LibreChat looks familiar to anyone who knows ChatGPT, works with models from many companies, and has no charge per person. You can bring your old ChatGPT conversations with you. Pick ChatGPT if you want nothing to run. Pick LibreChat if you use more than one company's models, or if a team would share the cost of one key.

### LibreChat vs Open WebUI

Open WebUI is the other big self-hosted chat. It grew up around Ollama and models on your own hardware, and it searches your documents out of the box. Its license asks larger installs to keep the Open WebUI name and logo. LibreChat has the MIT license with no such rule, and puts more weight on agents and on switching between hosted models. Pick Open WebUI if you chat with documents every day or run your own models. Pick LibreChat for agents, many providers and a license without conditions. Fly.io has a template for each.

### LibreChat vs TypingMind

TypingMind is a polished chat app for your own API keys. You buy a license, and your chats stay in the browser unless you turn on its cloud sync. LibreChat costs nothing, keeps the history on a server so every device sees the same chats, and has accounts for other people. Pick TypingMind if you work alone and want nothing to host. Pick LibreChat if you share it or want the history in your own hands.

### LibreChat vs AnythingLLM

AnythingLLM is built around workspaces, each with its own documents and a chat about them. LibreChat is a general chat first, with agents and a choice of models at the center. Pick AnythingLLM if asking questions about your files is the whole job. Pick LibreChat to replace the chat app you use every day. Fly.io has a template for AnythingLLM too.

## Hosting LibreChat on Fly.io

LibreChat has more parts than most chat apps: MongoDB for the chats, Meilisearch for the search box, a place for uploads, and a set of keys that must be exactly the right length. This template starts them all together and connects them for you.

LibreChat, MongoDB and Meilisearch run side by side on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for accounts and chats. Images and files go to a private bucket on Tigris. You can enter your provider keys at launch, or leave them empty and let each person use their own.

## Why run LibreChat on Fly.io

- **One Machine, not three.** The app, its database and its search share it, so you don't pay for three servers to run one chat site.
- **The database has no public door.** MongoDB and Meilisearch answer only LibreChat, and nobody can reach them from the internet.
- **API keys stay encrypted.** Fly.io keeps the keys you enter at launch in an encrypted vault, and LibreChat encrypts the ones that people save for themselves.
- **Chats on an encrypted disk.** The Volume is encrypted at rest and gets a snapshot every day.
- **Ready when the team is.** The Machine stays on, so the first question in the morning gets an answer without a wait.

## After you deploy

1. Open `/register` on your site right away and create your account. The first account is the admin.
2. Pick a model and ask it something you'd normally ask ChatGPT.
3. Close sign-ups, so only the people you choose can use your keys.

The deploy notes below cover closing sign-ups, adding people, more providers, updates and backups.

## Questions

### Is LibreChat free?

Yes. It is open source under the MIT license, with no paid edition and no charge per user. Your AI provider bills the model usage, and Fly.io bills the server.

### How much does it cost to self-host LibreChat?

{cost} The software costs nothing, so the cost is the server: here, one Machine and a Volume that hold LibreChat, its database and its search. Model usage is on your AI provider's bill, and for light use it is often less than a chat subscription. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to LibreChat?

ChatGPT, Claude and Google's Gemini, if you want a hosted app. Open WebUI, AnythingLLM and NextChat, if you want to host the chat yourself. TypingMind, for a paid app that works with your own keys.

### Which AI models work with LibreChat?

Models from OpenAI, Anthropic and Google, with a key from each. OpenRouter is the shortcut: one key brings hundreds of models from most companies. You can also add any provider with an OpenAI-style API, including a model server of your own.

### Can I import my ChatGPT history?

Yes. Export your data from ChatGPT, then import the file in LibreChat's settings. It reads exports from Claude too, so the old conversations sit next to the new ones.

### Can my whole team use one API key?

Yes. Enter the key at launch, and everyone with an account can use it without seeing it. If you'd rather keep the bills apart, leave the key empty and each person adds their own.

### Is LibreChat private?

Your accounts, chats and files stay in your own database and bucket. The messages you send still go to the provider of the model you chose, under that provider's terms.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set the new address in LibreChat's settings, as the deploy notes show.

## Deploy LibreChat on Fly.io

Choose Deploy, paste an API key or skip that step, and pick a region near the people who will use it. When it's ready, open the site, create the first account and ask your first question.

## Links

- [LibreChat website](https://www.librechat.ai)
- [LibreChat docs](https://www.librechat.ai/docs)
- [LibreChat source on GitHub](https://github.com/LibreChat-AI/LibreChat)
- [Agents in LibreChat](https://www.librechat.ai/docs/features/agents)
- [Import conversations](https://www.librechat.ai/docs/features/import_convos)
- [Tigris object storage](https://docs.fly.io/tigris)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
