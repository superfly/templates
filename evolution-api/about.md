Answer customers, send order updates and run a chatbot on WhatsApp, from any code that can make an HTTP request. [Evolution API](https://evolutionfoundation.com.br) is an open source WhatsApp API that you host yourself, and a popular alternative to paying Twilio or another provider for each message. You link a WhatsApp number by scanning a QR code, the same way you'd open WhatsApp Web. From then on, your bot, CRM or workflow sends messages with one request and gets every reply on a webhook. There is no charge per message and no charge per number.

This template runs Evolution API on Fly.io with its own Postgres database, a Volume for session keys, an HTTPS address and an API key that is ready to use.

One thing to know first: it links through WhatsApp Web, not Meta's official API, and WhatsApp can ban a number for bulk or automated messages, so start with a spare one.

## What you can do with Evolution API

- **Put a chatbot where your customers already are.** Connect Typebot, Dify, Flowise or OpenAI, and answer opening hours and order questions at midnight.
- **Answer WhatsApp from a shared inbox.** Link it to Chatwoot, and your whole team replies from one screen instead of passing a phone around.
- **Start a workflow from a message.** Send each incoming message to n8n by webhook, look up the customer and reply with their delivery date.
- **Send order updates.** Your shop's backend sends "Your order is ready for pickup" the moment someone marks it ready.
- **Run several numbers from one server.** Give each shop or client its own instance, with its own webhook and settings.
- **Manage groups and send files.** Create a group for each delivery route, add the drivers, and post the day's map as an image or a PDF.

## Evolution API compared with other tools

There are two ways to reach WhatsApp from code: Meta's official API, directly or through a provider, and tools that link a number the way WhatsApp Web does.

### Evolution API vs WhatsApp Cloud API

The Cloud API is Meta's official service. It is made for businesses that send at scale, and Meta doesn't ban a number just for using it. You need a Meta business account, templates that Meta approves before you can write to someone first, and you pay for messages by type and country. Evolution API starts with a QR code and has no message fee. Pick the Cloud API for marketing, for large volumes, or for a number your business can't lose. Pick Evolution API for internal tools, prototypes and low-volume replies. It can also send through the Cloud API with your own Meta token, so you can move a number later and keep the same server.

### Evolution API vs Twilio

Twilio resells the official API with good docs, support and SMS and voice beside it. It adds its own fee to each message, on top of Meta's. Pick Twilio if you want a company to call when something breaks. Pick Evolution API if you'd rather run one small server than pay for every message.

### Evolution API vs WAHA

WAHA is another self-hosted WhatsApp API that links a number by QR code. It lets you choose between several WhatsApp engines and has clear API docs built in. Evolution API has more ready-made chatbot connections, such as Dify, Flowise and OpenAI, and speaks to Meta's official API as well. Pick WAHA for a plain API for your own code. Pick Evolution API if you want to plug WhatsApp into tools you already use. Both carry the same risk for your number.

## Hosting Evolution API on Fly.io

This template runs Evolution API from its official Docker image on one VM that stays on, which Fly.io calls a Machine. It creates a Managed Postgres database for your instances, messages and settings and a Volume for the keys of each WhatsApp session, connects them over your organization's private network, and gives the app an HTTPS address for its API, its webhooks and its manager page. The launch generates the API key and shows it to you once. You choose the region, and there is nothing else to configure.

## Why run Evolution API on Fly.io

- **Messages arrive when they are sent.** A linked WhatsApp session needs a server that never goes to sleep, and this Machine stays on.
- **Your sessions aren't on a throwaway disk.** Logins and messages are in Managed Postgres, and each session's keys are on a Volume. Both stay when the server restarts or gets a new version.
- **A private path to your bots.** Run n8n, Chatwoot or your own code in the same Fly.io organization, and it reaches the API without crossing the internet.
- **Your chats are encrypted on disk.** Managed Postgres encrypts messages at rest, the Volume does the same for session keys, and Fly.io keeps your API key encrypted in a vault.

## After you deploy

1. Copy the API key that the launch shows you.
2. Open the manager, paste the key and create an instance.
3. Scan the QR code with WhatsApp on your phone, under Linked devices.
4. Set a webhook URL on the instance, and send your first message.

The deploy notes below cover the first request, integrations, updates, backups and your own domain.

## Questions

### Is Evolution API free?

Yes, there is no charge for the software, for messages or for numbers. The license is Apache 2.0 with two conditions: keep the logo and copyright in its manager page, and tell the administrators of a product built on it that it uses Evolution API. If you connect Meta's Cloud API or an AI model, those companies bill you for their part.

### How much does it cost to self-host Evolution API?

{cost} The price covers the server, its Volume and the database, however many messages you send. WhatsApp doesn't bill a number that is linked by QR code.

### Can WhatsApp ban my number?

Yes. WhatsApp forbids bulk and automated messaging from ordinary accounts and looks for it. Use a spare number, answer people who wrote to you first, and never send cold messages. For a number you can't lose, use Meta's Cloud API.

### Is Evolution API the official WhatsApp API?

No. It is an independent open source project, and Meta doesn't support it. It can connect to Meta's official Cloud API as one of its two channel types, if you have a Meta business account and a token.

### Can I connect Evolution API to n8n?

Yes. Set your n8n webhook URL on the instance, and each message starts a workflow, which replies with a normal HTTP request. Fly.io has a template for n8n too.

### Can I use more than one WhatsApp number?

Yes. Each number is an instance with its own QR code, webhook and settings, and one server runs several. Give the Machine more memory as you add busy numbers.

### What are the alternatives to Evolution API?

Meta's Cloud API and Twilio, if you want the official route. WAHA, if you want a self-hosted API with a choice of engines. They differ mostly in who carries the risk for the number and who charges for messages.

### Does my phone have to stay on?

Not all the time. Evolution API is a linked device, so it works while your phone is off. WhatsApp signs linked devices out when the phone hasn't been used for about two weeks, so open the app now and then.

## Deploy Evolution API on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, its Volume, the database, the HTTPS address and your API key. A few minutes later you scan a QR code and send your first WhatsApp message from code.

## Links

- [Evolution API source on GitHub](https://github.com/evolution-foundation/evolution-api)
- [Evolution Foundation website](https://evolutionfoundation.com.br)
- [Evolution API docs](https://docs.evolutionfoundation.com.br/evolution-api)
- [WhatsApp on bulk and automated messaging](https://faq.whatsapp.com/5957850900902049)
- [Pricing on Meta's Cloud API](https://developers.facebook.com/docs/whatsapp/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
