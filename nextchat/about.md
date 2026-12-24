Give your family or team a chat page like OpenAI's ChatGPT, on one API key, without a subscription for each person. NextChat, once known as ChatGPT Next Web, is a popular open source chat app for OpenAI's models, and a self-hosted ChatGPT alternative. It is light and quick, looks good on a phone, and asks for an access code, so strangers can't spend your credit. Each person's chats stay in their own browser.

This template puts NextChat on Fly.io with your OpenAI key, a generated access code and an HTTPS address, ready to share a few minutes after you choose Deploy.

## What you can do with NextChat

- **Share one key with people you trust.** Family, friends or a small team open the page, enter the code and chat. Nobody sees the key itself.
- **Pay for what you use.** Everyone's messages go on one OpenAI bill, and nobody needs a monthly plan.
- **Chat from any device.** NextChat works in the browser and installs on a phone's home screen like an app.
- **Start from a good prompt.** Save prompts and build "masks", ready-made roles such as a translator, a tutor or a copy editor.
- **Make things in the chat.** Artifacts show generated web pages next to the conversation, and Markdown, formulas and diagrams display properly.
- **Keep long chats affordable.** NextChat compresses older messages, so a long conversation uses fewer tokens.

## NextChat compared with other tools

### NextChat vs ChatGPT

OpenAI's own ChatGPT has more features, such as memory, agents and deep research. It has a free plan, and the paid plans are charged for each person. NextChat is a simple chat page on top of the same company's API: you pay by usage, and one deployment serves everyone who has the code. Pick ChatGPT if you use its extra tools every day. Pick NextChat if several people chat now and then and you want one small bill.

### NextChat vs Open WebUI

Open WebUI is a full chat server, with user accounts, document search and history kept on the server. NextChat has no accounts and no database, so there is less to manage and less to learn. Pick Open WebUI for a company that needs sign-in and shared knowledge. Pick NextChat for a page that works at once. Fly.io has a template for each.

### NextChat vs LobeChat

LobeChat, now part of LobeHub, has grown into a platform for agents, with knowledge bases, a marketplace and paid cloud plans. NextChat stays small on purpose. It is one container that starts fast and does one job. If you want agents and files, look at LobeChat. If you want a quick, clean chat page, NextChat is enough.

### NextChat vs Big-AGI

Big-AGI is for one person who compares many models side by side and tunes each request. NextChat is for sharing a simple chat with other people. The Big-AGI template on Fly.io is private to your organization, while NextChat has a public address with a code.

## NextChat's hosted app or self-hosting

The makers of NextChat also offer a hosted app at [nextchat.club](https://nextchat.club), with an iPhone app and models included, so there is no key to bring. It is the quickest way to try the look and feel.

Self-hosting uses your own OpenAI account, so you see each cent of usage, choose which models people can pick, and decide who gets the code. It needs a server with HTTPS that is there when someone opens the page, and this template sets that up.

## Hosting NextChat on Fly.io

NextChat is one small web server that passes messages to OpenAI and keeps no data itself. The template runs its official image on one VM with no disk of its own, which Fly.io calls a Machine. It stops when nobody uses it and starts again on the next visit. The launch asks for your OpenAI key, generates an access code, keeps both as Fly.io secrets, and gives the app an HTTPS address. There is no database and nothing else to configure.

## Why run NextChat on Fly.io

- **You don't pay for quiet hours.** The Machine stops when nobody is chatting and starts when someone opens the page.
- **Your OpenAI key stays on the server.** It is a Fly.io secret, encrypted in a vault, and people's browsers never receive it.
- **Close to the people who use it.** Pick the region nearest to your family or team, and the page loads quickly.
- **An address you can share.** HTTPS works from the first deploy, and you can add your own domain later.

## After you deploy

1. Save the access code from the deploy's first step.
2. Open NextChat, enter the code and send a message.
3. Share the address and the code with the people you trust.
4. On a phone, use "Add to Home Screen" to keep it as an app.

The deploy notes below cover updates, new models and changing the code.

## Questions

### Is NextChat free?

Yes. NextChat is open source under the MIT license, with no charge for each person. OpenAI bills for the messages, and Fly.io bills for the server while it runs.

### How much does it cost to host NextChat?

The software costs nothing, so the cost is one small Machine that stops when idle, plus your OpenAI usage. This page shows the most it costs in a month on Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to NextChat?

Open WebUI, if you need accounts and document search. LobeChat, if you want agents. Big-AGI, if you compare models all day. ChatGPT itself, if you want OpenAI's full set of tools.

### Is NextChat the same as ChatGPT Next Web?

Yes. The project was renamed, and some links and the Docker image still have the old name. It is an independent project, not an OpenAI product.

### Can I use Claude, Gemini or DeepSeek with NextChat?

Yes. NextChat also supports models from Anthropic, Google, DeepSeek and others. Add a key for them to the app, or let each person enter their own key in NextChat's settings.

### Who can use my API key?

Only people with the access code. Give each group its own code if you like, and remove a code to stop its access. Set a spending limit in your OpenAI account too, because everyone with a code shares the same bill.

### Where are my chats stored?

In the browser where you typed them. The server doesn't keep a copy, so a chat on your laptop doesn't appear on your phone unless you set up sync in NextChat's settings. Messages go to OpenAI to be answered.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and share the new address.

## Deploy NextChat on Fly.io

Choose Deploy, paste your OpenAI key and pick a region. Fly.io creates the Machine, the access code and the HTTPS address, and a few minutes later you can send the link to the people you want to share it with.

## Links

- [NextChat website](https://nextchat.club)
- [NextChat source on GitHub](https://github.com/ChatGPTNextWeb/NextChat)
- [Create an OpenAI API key](https://platform.openai.com/api-keys)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
