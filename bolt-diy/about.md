Describe the web app you want and watch it appear, using the AI model you choose. bolt.diy is the free, open source version of Bolt.new, and a self-hosted alternative to Lovable and v0. You type what you need, it writes the code, and a live preview runs next to the chat in your browser. It works with more than 20 AI providers, so you pay your provider for what you use instead of buying credits from an app builder.

This template runs bolt.diy on Fly.io at a private address. Add an API key and start with your first prompt a few minutes after you choose Deploy.

## What you can do with bolt.diy

- **Turn an idea into a working page.** Ask for a landing page, a booking form or a small dashboard, and get code that runs, with a preview you can click.
- **Change it by asking.** "Make the header smaller and add a dark mode" is a complete instruction. bolt.diy edits the files, and you see the result.
- **Take over when you want to.** The editor, the terminal and a view of each change are right there, so you can fix a line yourself.
- **Try the same prompt on another model.** Use Anthropic's Claude for the hard part and a cheaper model for the small edits, in the same project.
- **Start from real code.** Clone a Git repository, change it in the chat and push it back.
- **Take your app with you.** Download the project as a ZIP, push it to Git, or publish it to Netlify, Vercel or GitHub Pages.

## bolt.diy compared with other tools

### bolt.diy vs Bolt.new

Bolt.new is the hosted product from StackBlitz, the company behind the original code. It includes the AI, hosting, databases and support in one subscription, and it gets new features first. bolt.diy is the community's open source version. You bring your own API key, choose any model and pay no subscription, on a server small enough to fit in Fly.io's Free plan. Pick Bolt.new if you want everything in one place with nothing to manage. Pick bolt.diy if you want your choice of model and a bill that follows your use.

### bolt.diy vs Lovable

Lovable is a hosted builder aimed at people who would rather not work with code, with sign-in, a database and publishing built into the flow. bolt.diy shows you the code, the terminal and the preview together, and suits people who are happy to look under the hood. Pick Lovable for the most guided path. Pick bolt.diy for control over the model and the code.

### bolt.diy vs v0

v0 from Vercel is strong at React interfaces and fits well if you already deploy there. bolt.diy isn't tied to one framework or host. Pick v0 for polished React components. Pick bolt.diy for whole projects in the stack you ask for.

## Hosting bolt.diy on Fly.io

bolt.diy has no sign-in of its own. On a public address, anyone who found it could use it, so it needs a private one. It also has to be built from source, and its preview works only when the server sends the right headers over HTTPS.

This template takes care of that. It builds bolt.diy on a Linux VM of its own that sleeps when nobody uses it and keeps its disk. Fly.io calls these Sprites. The Sprite has an HTTPS address that only your Fly.io organization can open, and there are no settings to fill in at launch. The apps you make run inside your browser, so the server stays small.

## Why run bolt.diy on Fly.io

- **A sign-in for an app that has none.** Fly.io checks who you are before a visitor reaches bolt.diy, so nobody else can use your copy.
- **HTTPS from the first minute.** The in-browser preview needs a secure address, and the Sprite has one, with no certificate to set up.
- **It sleeps when you stop.** The Sprite wakes when you open the page and sleeps again when nobody uses it. Asleep, it costs only its stored data.
- **Open it from any computer.** There is no Node.js to install and no terminal to leave running on your laptop.

## After you deploy

1. Open the app and sign in to Fly.io if it asks.
2. In Settings, choose your AI provider and paste its API key. OpenRouter, Anthropic, OpenAI and Google are ready to use.
3. Describe a small app in one or two sentences and press Enter.
4. When you like it, download the ZIP or push it to Git, so you have a copy outside the browser.

The deploy notes below cover updates, sharing with your team and what is stored where.

## Questions

### Is bolt.diy free?

Yes. The code is open source under the MIT license, and you pay only your AI provider and the server. The preview uses StackBlitz's WebContainers, which has [its own terms](https://webcontainers.io/enterprise) for commercial use, so read them if you plan to use bolt.diy in a business.

### How much does it cost to self-host bolt.diy?

The software costs nothing, so the cost is the server: a Sprite, billed for the time it's awake. Asleep, it costs only its stored data. This page shows the cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and a Sprite that sleeps between sessions can fit in it.

### What are the alternatives to bolt.diy?

Bolt.new, Lovable and v0, if you want a hosted builder with the AI included. A coding agent such as OpenCode, if you already have a codebase and want an agent to work in it.

### Which AI model works best with bolt.diy?

A strong coding model with a large context, such as a current Claude, GPT or Gemini model, does best on whole apps. Smaller models are fine for quick edits. You can switch at any prompt, so try one and compare.

### Can I use bolt.diy with a local model?

Yes, it supports Ollama and any server with an OpenAI-style API. The model server must be reachable from your bolt.diy Sprite, so a model on your laptop won't work without a tunnel. Most people start with a hosted provider.

### Where are my projects and API keys stored?

In your browser. bolt.diy keeps your chats, projects and keys there, not on the server, so another computer starts empty. Download or push the projects you care about.

### Can my team use it?

Yes. One command in the deploy notes opens the address to every member of your Fly.io organization. Each person adds their own API key and has their own projects, because both stay in their browser.

## Deploy bolt.diy on Fly.io

Choose Deploy, pick a name, and Fly.io creates the Sprite, builds bolt.diy and gives it a private HTTPS address. A few minutes later you paste an API key, describe an app and watch it run.

## Links

- [bolt.diy docs](https://stackblitz-labs.github.io/bolt.diy/)
- [bolt.diy source on GitHub](https://github.com/stackblitz-labs/bolt.diy)
- [WebContainers terms for commercial use](https://webcontainers.io/enterprise)
- [Sprites](https://docs.fly.io/sprites)
- [How Sprites sleep and wake](https://docs.fly.io/sprites/concepts/lifecycle)
- [Fly.io Free plan](https://docs.fly.io/about/free-plan)
