Hermes Agent is an AI agent from Nous Research that learns as it works. When it works out a task, it saves what it did as a skill and reuses it next time, and it remembers your preferences and projects across sessions. You talk to it from Telegram, Discord, Slack, WhatsApp, Signal and other chat apps, all through one gateway. It is free and open source under the MIT license, and you pay only your model provider.

## What you can do with Hermes Agent

- Ask it something from your phone in Telegram or Slack, and get an answer from the same agent, with the same memory.
- Get a daily report or briefing that you describe in plain words, delivered to a chat.
- Let it turn a task it worked out into a skill, and install more skills from the Skills Hub.
- Chat with it in the browser, in the dashboard's Chat tab.
- Share one agent with your team. New people get a pairing code, and you approve it.

## Hosting Hermes Agent on Fly.io

Hermes runs a gateway that holds the connections to your chat apps, handles sessions and runs scheduled jobs. If the gateway stops, chats get no answer and scheduled jobs are skipped. All of its state is in one folder: keys, settings, conversations, memories, skills and scheduled jobs. It needs at least one model provider.

This template runs Hermes on one Machine that restarts if the gateway ever exits, with a Volume for the data folder. The app has no public address. The gateway only talks outward to the chat apps, and you reach the dashboard through a tunnel from your computer. The launch asks for an OpenRouter key and generates the dashboard password and its session secret, as secrets.

## After you deploy

1. Run `fly proxy 9119` and leave it running. Open `http://localhost:9119` and sign in as `admin` with the saved password. Hermes takes about two minutes to start.
2. Connect a chat app on the Channels page, restart the gateway there, and use Test to check the connection. For Telegram, Create with QR makes the bot for you and lets only your Telegram account use it.
3. Approve new chat users on the Pairing page.
4. Change settings on the Config page, and add keys for other model providers on the API Keys page.
5. To update, take a snapshot with `fly volumes snapshots create`, then change the image tag in `fly.toml` and run `fly deploy`. When Hermes changes its settings for a new version, it saves a copy of the old settings and keys first.

## Why run Hermes Agent on Fly.io

- **The gateway stays on.** It holds the chat connections and checks for scheduled jobs every minute. The Machine's restart policy brings it back if it exits, and never leaves it stopped.
- **The dashboard never faces the internet.** The app has no public port. `fly proxy` opens a WireGuard tunnel from your computer to the dashboard on your organization's private network.
- **One Volume holds the whole agent.** Its skills, memory and conversations are in one folder on a Volume that Fly.io snapshots every day.
- **The launch keys are secrets.** Fly.io keeps the OpenRouter key and the dashboard password encrypted in a vault, and passes them to Hermes as environment variables.

## Questions

### Why is there no public URL?

The dashboard can read and change your API keys, and Hermes says its password sign-in isn't for the public internet. You open it through a tunnel from your computer. The same goes for Hermes' webhooks and its OpenAI-compatible API: nothing on the internet can reach them.

### Can I use a model other than OpenRouter?

Yes. Add an Anthropic, OpenAI, Google or other key on the API Keys page, or use Nous Portal.

### Can the Machine sleep when nobody writes?

Not here. The gateway keeps connections open to the chat apps and runs scheduled jobs. Telegram's webhook mode doesn't need an open connection, but it needs a public HTTPS address.

### Can several people use it?

Yes, through a chat app. Allowlists or pairing codes decide who it answers.

## Links

- [Hermes Agent website](https://hermesagent.com)
- [Hermes Agent source on GitHub](https://github.com/NousResearch/hermes-agent)
- [Hermes Agent docs](https://hermesagent.com/docs)
- [Run Hermes in Docker](https://hermesagent.com/docs/user-guide/docker)
- [Hermes Agent on Fly.io](https://docs.fly.io/blueprints/hermes-agent-on-fly-io)
- [fly proxy](https://docs.fly.io/flyctl/cmd/fly_proxy)
