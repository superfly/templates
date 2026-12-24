Hermes Agent is an AI agent from Nous Research that learns as it works. When it works out a task, it saves what it did as a skill and reuses it next time, and it remembers your preferences and projects across sessions. You talk to it from Telegram, Discord, Slack, WhatsApp and other chat apps, all through one gateway. It is free and open source under the MIT license.

## What you can do with Hermes Agent

- Ask it something from your phone in Telegram or Slack, with the same memory everywhere.
- Get a daily briefing, described in plain words, delivered to a chat.
- Install more skills from the Skills Hub.
- Chat with it in the browser, in the dashboard.
- Share one agent with your team through a chat app.

## Hosting Hermes Agent on Fly.io

Hermes runs a gateway that holds the connections to your chat apps, handles sessions and runs scheduled jobs. If the gateway stops, chats get no answer and scheduled jobs wait or are skipped. All of its state is in one folder: keys, settings, conversations, memories, skills and scheduled jobs. It needs a model provider, and its docs ask for at least 1 GB of memory, and 2 GB for its browser tools.

This template runs Hermes on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. Hermes' own supervisor restarts the gateway if it crashes, and Fly.io restarts the Machine if it exits. The app has no public address: the gateway only talks outward to the chat apps, and you reach the dashboard through a tunnel. The launch keeps your OpenRouter key and a generated dashboard password as secrets.

## After you deploy

1. Run `fly proxy 9119 -a <app>` and leave it running. Open `http://localhost:9119` and sign in as `admin` with the saved password. Hermes is ready a few minutes after the deploy ends.
2. The first model is Anthropic's Claude Opus through OpenRouter, a costly default. Pick a cheaper one on the Models page.
3. Connect a chat app on the Channels page, restart the gateway there, and use Test to check it. For Telegram, Create with QR makes the bot and lets only your account use it, so add each other person's Telegram ID to the allowed users there. With no allowlist, new people get a code that you approve on the Pairing page.
4. Change settings on the Config page. For another provider, add its key on the Keys page, or sign in to Nous Portal there, then pick its model on the Models page.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Newer versions need more memory, so change the version and its `@sha256` digest on the `image` line in `fly.toml`, set `memory` to `2gb` in the same edit, and run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest> --vm-memory 2048`.

## Why run Hermes Agent on Fly.io

- **The gateway stays on.** Chat connections stay open, and scheduled jobs run on time.
- **The dashboard never faces the internet.** `fly proxy` reaches it over a WireGuard tunnel on your organization's private network.
- **One Volume holds the whole agent.** It is encrypted at rest, and Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Why is there no public URL?

The dashboard can read and change your API keys, and Hermes says its password sign-in isn't for the public internet. Telegram, Discord, Slack and WhatsApp work without a public URL, but Hermes' webhooks and its OpenAI-compatible API can't be reached.

### Why doesn't my bot answer me?

Hermes answers only allowed users and people you approved. If it ignores you too, check that the model key works and has credit.

### What can it do on the Machine?

It runs shell commands and edits files there, and asks first before dangerous ones. Every person it answers can ask for that, so let in only people you trust.

## Links

- [Hermes Agent website](https://hermesagent.com)
- [Hermes Agent source on GitHub](https://github.com/NousResearch/hermes-agent)
- [Hermes Agent docs](https://hermesagent.com/docs)
- [Run Hermes in Docker](https://hermesagent.com/docs/user-guide/docker)
- [Hermes Agent on Fly.io](https://docs.fly.io/blueprints/hermes-agent-on-fly-io)
- [fly proxy](https://docs.fly.io/flyctl/cmd/fly_proxy)
