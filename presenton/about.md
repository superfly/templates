Turn a prompt or a document into a finished slide deck, and keep the file, the design and the data. Presenton is an open source AI presentation maker and a self-hosted alternative to Gamma and Beautiful.ai. Describe the talk or upload a report, pick a template, and it writes the outline, lays out the slides and adds pictures and charts. Then you edit the deck in the browser and download a PowerPoint file that you can keep changing. You bring your own AI model, so there are no credits to run out of.

This template runs Presenton on Fly.io with an admin account, a disk for your decks and an HTTPS address, ready for your first presentation a few minutes after you choose Deploy.

## What you can do with Presenton

- **Go from an idea to a deck before the coffee is ready.** Type a topic and the number of slides, check the outline, and let Presenton build it.
- **Turn a long report into slides.** Upload a document, and the deck follows what it says.
- **Keep your company's look.** Upload your own PowerPoint file, and Presenton makes a reusable template from its layouts, colors and fonts.
- **Finish it by hand.** Move, resize and rewrite anything in the editor, or ask for the change in the chat.
- **Hand over a real PowerPoint file.** Export an editable PPTX for colleagues, or a PDF for everyone else.
- **Make decks from your own apps.** The API turns a weekly report into slides, and the built-in MCP server lets an AI assistant do the same.

## Presenton compared with other tools

### Presenton vs Gamma

Gamma is a well-known hosted AI slide maker. It is fast, it looks good, and it also makes documents and web pages. Its AI runs on credits. The free plan starts with a fixed amount, and paid plans add more every month and remove Gamma's branding. Presenton uses your own model key, so each deck costs what the model costs, and your files stay on your server. Pick Gamma for the most polished start with nothing to run. Pick Presenton for no credits, your own templates and your own data.

### Presenton vs Beautiful.ai

Beautiful.ai is a hosted presentation tool with "smart slides" that keep themselves tidy as you type, and strong brand controls for teams. It is sold as a subscription. Presenton is free to run, works with the model you choose, and has an API you can build on. Pick Beautiful.ai if design guard rails for a large team matter most. Pick Presenton if you want to own the tool.

### Presenton vs Canva

Canva does far more than slides: social posts, video, print and a huge library of stock images. If your team designs all of those, stay with Canva. Presenton does one job, a deck from a prompt or a document, and it can do it by itself from a script.

## Presenton Cloud or self-hosting

Presenton Cloud is the hosted version from the same makers. You sign up and start, with the model included, and plans are sold by the number of slides a month. See the [Presenton pricing page](https://presenton.ai/pricing).

Self-hosting gives you the open source edition with no limit on slides, the AI provider you prefer, and decks that stay on your own disk. Normally you would also need a server with enough memory to draw and export slides, storage, HTTPS and a login. This template sets those up for you.

## Hosting Presenton on Fly.io

Presenton is a web app, an API and a browser engine that draws the slides for export. This template runs them together from the official image on one VM, which Fly.io calls a Machine, with a disk of its own, a Volume, for your decks, uploads, templates and settings. The Machine has the memory that exports need. It stops when nobody uses it and starts again on the next visit. The launch creates the admin account with a generated password, so nobody else can claim it, and the app gets an HTTPS address.

## Why run Presenton on Fly.io

- **Pay for the days you make slides.** Few people make decks all day. The Machine stops in between, and your decks wait on the Volume.
- **Your decks are on your own disk.** Board papers and client proposals are stored on a Volume that is yours, encrypted at rest, and you choose the model provider that reads them. The template also turns off Presenton's usage tracking.
- **Your team has one address for decks.** Give each colleague an account with a private workspace, and share one set of model keys.
- **Ready for automation.** An app or a script calls the HTTPS address, the Machine starts, and a deck comes back.

## After you deploy

1. Save the admin password from the deploy's first step, and sign in as `admin`.
2. Choose your AI provider for text and for images, and paste the key.
3. Type a topic, pick a template and generate your first deck.
4. Add colleagues under Admin, Users.

The deploy notes below cover updates, backups and a lost password.

## Questions

### Is Presenton free?

The open source edition is free under the Apache 2.0 license, for commercial use too, with no watermark and no slide limit. Your AI provider bills for the text and images, and Fly.io bills for the server.

### How much does it cost to self-host Presenton?

The software costs nothing, so the cost is one Machine, which stops when idle, a small Volume, and your AI usage. This page shows the most the server costs in a month before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Presenton that runs a few hours a week can fit in it, because it stops when nobody uses it.

### What are the alternatives to Presenton?

Gamma and Beautiful.ai, if you want a hosted slide maker. Canva, if you design more than slides. Presenton Cloud, if you want Presenton itself without a server.

### Can Presenton make PowerPoint files?

Yes. It exports editable PPTX files, with real text boxes and charts, that open in Microsoft PowerPoint. It exports PDF as well.

### Which AI models does Presenton work with?

Models from OpenAI, Anthropic, Google and DeepSeek, gateways such as OpenRouter, Amazon Bedrock and Azure OpenAI, and any server with an OpenAI-style API. You can also sign in with a ChatGPT account from OpenAI instead of an API key. Pictures can come from an image model or from stock photos.

### Can I use my own PowerPoint template?

Yes. Upload a PPTX file that has your design, and Presenton turns its layouts into a template. New decks then use your colors, fonts and slide types.

### Can my team use it?

Yes. The admin adds each person from the admin panel, and each one gets a private workspace. Nobody can sign up without the admin.

## Deploy Presenton on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume, the admin account and the HTTPS address. A few minutes later you sign in, add a model key and make the deck that is due tomorrow.

## Links

- [Presenton website](https://presenton.ai)
- [Presenton source on GitHub](https://github.com/presenton/presenton)
- [Presenton docs](https://docs.presenton.ai)
- [Presenton Cloud plans](https://presenton.ai/pricing)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
