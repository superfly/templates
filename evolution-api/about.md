Answer customers, send order updates and run a chatbot on WhatsApp, from any code that can make an HTTP request. [Evolution API](https://evolutionfoundation.com.br) is an open source WhatsApp API that you host yourself. Your bot, CRM or workflow sends messages with one request and gets every reply on a webhook, and no provider adds a fee on top.

There are two ways to connect a number:

1. **Meta's official WhatsApp Cloud API.** This is the one to choose for a business number. You bring a token from your own Meta business account, and Evolution API sends and receives [through Meta's official service](https://github.com/evolution-foundation/evolution-api/tree/2.3.8#whatsapp-cloud-api).
2. **WhatsApp Web, with a QR code.** You link a phone in a minute, with no Meta account and no fee for each message. It isn't an official API: WhatsApp forbids bulk and automated messages this way and can ban the number. Use a spare number.

This template runs Evolution API on Fly.io with its own Postgres database, a Volume for session keys, an HTTPS address and an API key that is ready to use.

## What you can do with Evolution API

- **Put a chatbot where your customers already are.** Connect Typebot, Dify, Flowise or OpenAI, and answer opening hours and order questions at midnight.
- **Answer WhatsApp from a shared inbox.** Link it to Chatwoot, and your whole team replies from one screen instead of passing a phone around.
- **Start a workflow from a message.** Send each incoming message to n8n by webhook, look up the customer and reply with their delivery date.
- **Send order updates.** Your shop's backend sends "Your order is ready for pickup" the moment someone marks it ready.
- **Run several numbers from one server.** Give each shop or client its own instance, with its own webhook, and mix official and QR code numbers.
- **Post in groups.** With a number linked by QR code, create a group for each delivery route, add the drivers and send the day's map as an image or a PDF.

## Evolution API compared with other tools

Every tool here reaches WhatsApp either through Meta's official API or by linking a phone. Evolution API does both.

### Evolution API vs the WhatsApp Cloud API on its own

You can call Meta's Cloud API from your own code, with no server in between. Evolution API sits on top of it: one place for several numbers, webhooks for each one, a stored message history and ready connections to Chatwoot, Typebot and Dify. Meta's rules and fees stay the same, such as approved templates before you write to someone first. Pick the Cloud API on its own if you have one number and a developer to write the code. Pick Evolution API with the Cloud API if you want those connections ready-made.

### Evolution API vs Twilio

Twilio resells the official API with good docs, support and SMS and voice beside it. It adds its own fee to each message, on top of Meta's. Pick Twilio if you want a company to call when something breaks. Pick Evolution API if you'd rather connect your own Meta account and pay no provider fee.

### Evolution API vs WAHA

WAHA is another self-hosted WhatsApp API, made for numbers linked by QR code. It lets you choose between several WhatsApp engines and has clear API docs built in. Evolution API has more ready-made chatbot connections, such as Dify, Flowise and OpenAI, and speaks to Meta's official API as well. Pick WAHA for a plain API for your own code. Pick Evolution API if you want the official route too, or want to plug WhatsApp into tools you already use. By QR code, both carry the same risk for your number.

## Hosting Evolution API on Fly.io

This template runs Evolution API from its official Docker image on one VM that stays on, which Fly.io calls a Machine. The launch gives it an HTTPS address, which Meta's Cloud API needs for its webhook, and generates the API key and shows it to you once. It creates a Managed Postgres database for your instances, messages and settings.

For a business number, create an instance of the type WHATSAPP-BUSINESS with your Meta token, and give Meta the webhook address. If you link a phone by QR code instead, the template keeps that session's keys on a Volume. You choose the region, and there is nothing else to configure on Fly.io.

## Why run Evolution API on Fly.io

- **Messages arrive when they are sent.** Meta's webhooks and linked phones both need a server that never goes to sleep, and this Machine stays on.
- **Your sessions aren't on a throwaway disk.** Logins and messages are in Managed Postgres, and each session's keys are on a Volume. Both stay when the server restarts or gets a new version.
- **A private path to your bots.** Run n8n, Chatwoot or your own code in the same Fly.io organization, and it reaches the API without crossing the internet.
- **Your chats are encrypted on disk.** Managed Postgres encrypts messages at rest, the Volume does the same for session keys, and Fly.io keeps your API key encrypted in a vault.

## After you deploy

1. Copy the API key that the launch shows you.
2. Open the manager, paste the key and create an instance: Cloud API for a business number, or WhatsApp Web for a spare one.
3. Give Meta your webhook address, or scan the QR code under Linked devices in WhatsApp.
4. Set a webhook URL on the instance, and send your first message.

The deploy notes below cover the Cloud API setup, the first request, integrations, updates, backups and your own domain.

## Questions

### Is Evolution API free?

Yes, the software is free, for as many numbers as you connect. The license is Apache 2.0 with two conditions: keep the logo and copyright in its manager page, and tell the administrators of a product built on it that it uses Evolution API. Meta bills you for messages through its Cloud API, and an AI model has its own bill.

### How much does it cost to self-host Evolution API?

{cost} The price covers the server, its Volume and the database, however many messages you send. Meta bills its Cloud API by message, and a number linked by QR code has no message fee.

### Can WhatsApp ban my number?

With a QR code, yes. WhatsApp forbids bulk and automated messages from ordinary accounts and looks for them. Use a spare number, answer people who wrote to you first, and never send cold messages. For a number that your business can't lose, connect Meta's Cloud API and follow its messaging rules.

### Is Evolution API the official WhatsApp API?

No. It is an independent open source project, and Meta doesn't support it. It can send through Meta's official Cloud API, though, and that is the route to choose for a business. You need a Meta business account, a phone number for the API and an access token.

### Can I connect Evolution API to n8n?

Yes. Set your n8n webhook URL on the instance, and each message starts a workflow, which replies with a normal HTTP request. Fly.io has a template for n8n too.

### Can I use more than one WhatsApp number?

Yes. Each number is an instance with its own webhook and settings, and one server runs several. Give the Machine more memory as you add busy numbers.

### What are the alternatives to Evolution API?

Twilio, if you want the official API with a support team. Meta's Cloud API on its own, if you write your own code. WAHA, if you want a self-hosted API for linked phones, with a choice of engines.

### Does my phone have to stay on?

With the Cloud API, no phone is involved. With a QR code, Evolution API is a linked device, so it works while your phone is off. WhatsApp signs linked devices out when the phone hasn't been used for about two weeks, so open the app now and then.

## Deploy Evolution API on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, its Volume, the database, the HTTPS address and your API key. A few minutes later you can connect a number and send your first WhatsApp message from code.

## Links

- [Evolution API source on GitHub](https://github.com/evolution-foundation/evolution-api)
- [Evolution Foundation website](https://evolutionfoundation.com.br)
- [Evolution API docs](https://docs.evolutionfoundation.com.br/evolution-api)
- [How Evolution API connects to the Cloud API](https://github.com/evolution-foundation/evolution-api/tree/2.3.8#whatsapp-cloud-api)
- [WhatsApp on bulk and automated messaging](https://faq.whatsapp.com/5957850900902049)
- [Pricing on Meta's Cloud API](https://developers.facebook.com/docs/whatsapp/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
