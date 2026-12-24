Write your story with the characters, the world and the AI model that you choose. SillyTavern is a free, open source chat app for AI characters and role-play, and a popular step up from Character.AI for people who want more control. It gives you character cards, lorebooks, group chats, voices and pictures, and it connects to models from OpenAI, Anthropic, Mistral, OpenRouter, NovelAI and many more. No service decides which characters exist or how long a chat can be. The app is yours.

This template runs SillyTavern on Fly.io behind a password, with a disk for your characters and chats, so you can open it from your phone, tablet and computer.

## What you can do with SillyTavern

- **Bring your characters to life.** Write one from scratch or import a character card, with its own personality, greeting and example lines.
- **Build a world that stays consistent.** A lorebook holds your places, people and rules, and adds the right entry when the story mentions it.
- **Put several characters in one scene.** Group chats let them talk to each other as well as to you.
- **See and hear the story.** Add voices with text to speech, show expressions, and have an image model draw the scene.
- **Try another ending.** Swipe for a different reply, edit any message, or branch a chat and keep both versions.
- **Make it your own.** Install extensions for web search, dice, translation or music, and change the look of the whole app.

## SillyTavern compared with other tools

### SillyTavern vs Character.AI

Character.AI is the easy way in. It is a polished app with a huge library of characters, ready in seconds, on its own model and by its own rules. SillyTavern gives you the controls. You choose the model, edit the prompt, keep every chat as a file and change anything you don't like. It takes an evening to learn. Pick Character.AI to start chatting now. Pick SillyTavern when you want longer memory tools, your own model and characters that you own.

### SillyTavern vs RisuAI

RisuAI is another open source role-play app, with a simple interface, a site where people share characters, and apps for the desktop. SillyTavern has more settings, more extensions and a larger community, so most guides and presets are written for it. Pick RisuAI if you like things simple. Pick SillyTavern if you like to tune.

### SillyTavern vs Open WebUI

Open WebUI is a general AI assistant for questions, documents and work, with accounts for a team. You can give it a persona, but it has no lorebooks, character cards or visual novel mode. Pick Open WebUI for work. Pick SillyTavern for stories. Fly.io has a template for each.

## Hosting SillyTavern on Fly.io

SillyTavern is made to run on your own computer, which means it is there only when that computer is. Its makers don't offer a hosted version. This template runs the official image on one VM of your own, which Fly.io calls a Machine, with a disk of its own, a Volume, for characters, chats, lorebooks and settings. The Machine stops when nobody uses it and starts again on your next visit. The launch creates a username and password that guard the whole app, keeps the password as a Fly.io secret, and gives you an HTTPS address that works on any device.

## Why run SillyTavern on Fly.io

- **Your story follows you.** Start a chat at your desk and continue it on your phone, because the characters and chats are on your server, not in one browser.
- **Pay less when you aren't playing.** The Machine stops between sessions, and your characters wait on the Volume.
- **Locked from the first start.** Nobody sees anything before the password, and an address that guesses wrong too often is blocked for a minute.
- **No open port at home.** You don't have to change your router or leave a computer on to play from outside the house.
- **A copy of your chats every day.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## After you deploy

1. Save the password from the deploy's first step.
2. Open SillyTavern and enter the username and password.
3. In API Connections, choose your model provider and paste its key.
4. Say hello to Seraphina, the character that comes with the app, or import your own.

The deploy notes below cover updates, backups and extensions.

## Questions

### Is SillyTavern free?

Yes. It is open source under the AGPL-3.0 license, and its makers say it always will be. You pay your model provider for the replies, unless you use a free model, and Fly.io for the server.

### How much does it cost to host SillyTavern?

The app costs nothing, so the cost is one Machine, which stops when you don't play, and a small Volume. This page shows the most it costs in a month. The model is separate, and its price depends on the one you pick and how long your chats are. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a SillyTavern that runs a few hours a day can fit in it, because it stops when nobody uses it.

### What are the alternatives to SillyTavern?

Character.AI, if you want a ready-made app with nothing to set up. RisuAI, if you want a simpler open source one. Open WebUI, if you want a general assistant instead of role-play.

### Which AI model should I use with SillyTavern?

A gateway such as OpenRouter is a good start, because one key opens hundreds of models and you can try several in the same story. Models from Anthropic, OpenAI, Google, DeepSeek and Mistral work too, each with its own content rules.

### Can I use a local model with it?

Yes, if the server can reach it. KoboldCpp, text-generation-webui, TabbyAPI and Ollama all work with SillyTavern. A model on your own computer needs an address that is reachable over the internet. A model in the same Fly.io organization works too, after you add one setting from the deploy notes.

### Does SillyTavern work on a phone?

Yes. Open your app's address in the phone's browser and sign in. The layout adapts to a small screen, and you can add the page to your home screen.

### Can I move my characters and chats from my computer?

Yes. Import your character cards, lorebooks and chat files in the app. Extensions and API keys you add again.

### Are my chats private?

They are files on your own Volume, encrypted at rest and behind your password. The messages do go to the model provider you choose. This setup is for one person, so don't share the password. Anyone who has it can read every chat.

## Deploy SillyTavern on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you sign in, connect a model and start the first chapter.

## Links

- [SillyTavern website](https://sillytavern.app)
- [SillyTavern source on GitHub](https://github.com/SillyTavern/SillyTavern)
- [SillyTavern docs](https://docs.sillytavern.app)
- [Characters in SillyTavern](https://docs.sillytavern.app/usage/characters/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
