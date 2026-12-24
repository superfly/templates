Stop guessing which AI model gives the better answer. Ask several at once and compare. Big-AGI is an open source AI chat workspace that works with models from OpenAI, Anthropic, Google, DeepSeek, OpenRouter and many others, side by side in one window. You bring your own API keys and pay the providers directly, with no markup and no monthly chat subscription. It is made for people who use AI all day: engineers, founders, researchers and writers.

This template runs your own private Big-AGI on Fly.io, with no public address, so only people in your Fly.io organization can reach it.

## What you can do with Big-AGI

- **Get a second opinion on every answer.** Beam sends one question to several models at once and shows the replies next to each other.
- **Merge the best parts.** Combine the replies into one answer, and use the places where models disagree to see what to check.
- **Switch models in the middle of a chat.** Start with a fast, cheap model and hand the hard part to a stronger one, with no copy and paste.
- **Keep your experts ready.** A persona holds its own instructions, documents and model settings, such as a code reviewer or an editor for your style.
- **Work with more than text.** Attach PDFs and images, talk to a model by voice, and draw diagrams and pictures in the same chat.
- **See what you send.** The AI Inspector shows the request, the settings and the cost of each call.

## Big-AGI compared with other tools

### Big-AGI vs ChatGPT

OpenAI's ChatGPT is one company's models in a polished app, with a free plan and paid monthly ones. Big-AGI puts models from OpenAI next to those from Anthropic, Google and others, and you pay each provider for what you use. Pick ChatGPT if you want an app with memory, phone apps and nothing to run. Pick Big-AGI if you compare models, want control over their settings, or don't use enough to justify several subscriptions.

### Big-AGI vs Open WebUI

Open WebUI is a chat server for a team: accounts, groups, shared documents and history kept on the server. Big-AGI is a workspace for one person. Chats and keys live in your browser, and the tools go deeper into comparing and tuning models. Pick Open WebUI to give a whole company one chat page. Pick Big-AGI for yourself. Fly.io has a template for each.

### Big-AGI vs LibreChat

LibreChat is an open source chat app in the style of ChatGPT, with user accounts, agents and saved history, and it runs with a MongoDB database and several more services. Big-AGI is one small server with no database at all. If you need sign-in and shared history, look at LibreChat. If you want the shortest path to many models in one window, Big-AGI gets you there.

## big-agi.com or self-hosting

The makers of Big-AGI also run it as a hosted app at big-agi.com. It has a free tier, where you also bring your own keys, and a paid Pro plan that syncs your chats across devices. That is the simplest choice if you move between a laptop, a tablet and a phone. See the [Big-AGI pricing page](https://big-agi.com/pricing).

Self-hosting gives you the open source edition on a server that you control, at a version that you choose, away from the public internet. Usually that means a server, Docker and a VPN or a login page in front of it. This template needs none of those: Fly.io's private network does that job.

## Hosting Big-AGI on Fly.io

The template runs Big-AGI from its official image on one VM that stays on, which Fly.io calls a Machine, with no public address and no disk of its own. You open it through `fly proxy`, which makes an encrypted tunnel from your computer to the app, and Big-AGI appears at a localhost address in your browser. Your chats and API keys stay in that browser, so there is no database to set up or back up. The deploy's first step gives you the exact command to copy.

## Why run Big-AGI on Fly.io

- **Private from the first minute.** Big-AGI has no sign-in page of its own. Here it needs none, because the app isn't on the internet and only members of your organization can open the tunnel.
- **Share it with your team without sharing keys.** Everyone in your Fly.io organization opens the same Big-AGI, with their own keys and chats in their own browser.
- **Reach your own models.** Big-AGI's server can connect to an Ollama or LiteLLM app on your organization's private network, with no public address for either.
- **Nothing to maintain.** One small Machine, no database and no certificates.

## After you deploy

1. Copy the `fly proxy` command from the deploy's first step into your terminal, and leave it running.
2. Open the localhost address and select Models.
3. Add a provider and paste its API key.
4. Ask a question, then select Beam to see how other models answer it.

The deploy notes below cover updates and what to do if the port is busy.

## Questions

### Is Big-AGI free?

Yes. The open source edition is free under the MIT license, and Big-AGI adds no markup to model usage. Your AI providers bill you for what you use, and Fly.io bills for the server.

### How much does it cost to self-host Big-AGI?

The software costs nothing, so the cost is one small Machine and your API usage. This page shows the monthly cost on Fly.io before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Big-AGI?

Open WebUI or LibreChat, if you want accounts and history on the server. NextChat, if you want a simple public chat page behind an access code. The hosted big-agi.com, if you want Big-AGI itself with sync.

### Are API keys cheaper than a ChatGPT subscription?

It depends on how much you chat. With your own keys you pay for each message, so light use often costs little, and heavy use of the largest models can cost more than a subscription. Big-AGI shows what each call costs, so you can see which side you are on.

### Can I use Big-AGI on my phone?

This template is made for a computer, because the private tunnel runs in a terminal. For phones, the hosted big-agi.com is the easier choice.

### Can I use Big-AGI with Ollama?

Yes. Big-AGI connects to Ollama, LM Studio and other servers with an OpenAI-style API. If your Ollama runs in the same Fly.io organization, use its private address.

### Are my API keys safe?

They are stored in your own browser, not on the server, and they travel through an encrypted tunnel when you chat. Nobody outside your Fly.io organization can reach the app.

## Deploy Big-AGI on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts your private Big-AGI. A minute later you open the tunnel, paste an API key and ask several models the same question.

## Links

- [Big-AGI website](https://big-agi.com)
- [Big-AGI source on GitHub](https://github.com/enricoros/big-AGI)
- [Big-AGI plans](https://big-agi.com/pricing)
- [How fly proxy works](https://docs.fly.io/flyctl/proxy)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
