Open WebUI is a chat site for AI models that you run yourself. It has no models of its own: you connect OpenAI, OpenRouter, any OpenAI-compatible API or Ollama, and people sign in from a browser. One instance can serve one person or a whole team, with accounts, groups and shared knowledge.

## What you can do with Open WebUI

- Chat with any model you connect, and compare two models' answers side by side.
- Upload files or build a knowledge base, then ask questions and get answers that cite the source.
- Run a prompt on a schedule, such as a daily summary, or start one from a webhook that a CI job calls.
- Talk to a model in a hands-free voice call, or install Open WebUI on your phone from the browser.
- Give models tools from MCP servers, or let them search the web once an admin picks a search engine.

## Hosting Open WebUI on Fly.io

Open WebUI is one Python server. It keeps users, chats and settings in SQLite, and uploaded files and their search index in the same data folder. A secret key signs sessions and encrypts the tokens and API keys it saves. Automations run in a background worker, so they need the server to be running.

This template runs Open WebUI on a Machine that stays on, with a Volume for the data folder. The launch generates the secret key once and sets the public address to the app's HTTPS URL. It also creates the admin from the email and password you give, and connects OpenAI or OpenRouter with your key.

For one person, the template can instead install Open WebUI on its own Linux VM that sleeps between uses and keeps its disk. Fly.io calls these Sprites.

## After you deploy

1. Sign in with the admin email and save the password. Open WebUI then turns sign-up off.
2. The launch settings count on the first start only. To change the provider or the API key later, use the admin settings, under Connections.
3. To let others in, turn on new sign-ups in the admin settings. New accounts wait as pending until you approve them.
4. To update, change the image tag in `fly.toml` and run `fly deploy`. On a Sprite, run the setup script again with the new version. The database changes are one-way, so back up first.
5. A full backup is the data folder plus the secret key. Fly.io snapshots the Volume every day. For a copy of your own, stop the app first, so the database files match.

## Why run Open WebUI on Fly.io

- **Automations need a server that's on.** The Machine stays on, so a daily summary runs whether or not anyone has a tab open.
- **HTTPS and the right address from the first deploy.** Open WebUI has no HTTPS of its own, and browsers allow voice calls only over HTTPS. The template sets Open WebUI's address to the app's HTTPS URL.
- **A Sprite costs almost nothing between chats.** It sleeps when nobody uses it, costs only its stored data while asleep, and wakes on the next request with your chats still on its disk.

## Questions

### Do I need a GPU?

No. This template sends chats to OpenAI or OpenRouter, and the models run there.

### Can I use Anthropic, Ollama or another provider?

Yes. Add the URL in the admin settings, under Connections: `https://api.anthropic.com/v1` for Anthropic, any OpenAI-compatible URL, or an Ollama URL.

### Why is a large document slow to upload?

The default embedding model runs on the Machine's CPU, and a 1.5 MB text file took over 5 minutes in the template's test. Set the embedding engine to OpenAI under Settings > Documents, and Open WebUI loads no model of its own.

### Can I run more than one Machine?

Not as set up. More copies need PostgreSQL, Redis and shared file storage in place of SQLite on one Volume.

### Is Open WebUI free?

Yes, under the Open WebUI License: BSD-3 terms plus a branding clause. To change the branding, you need 50 users or fewer in 30 days, written permission or an enterprise license.

## Links

- [Open WebUI website](https://openwebui.com)
- [Open WebUI source on GitHub](https://github.com/open-webui/open-webui)
- [Open WebUI docs](https://docs.openwebui.com)
- [Back up Open WebUI](https://docs.openwebui.com/tutorials/maintenance/backups)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Sprites](https://docs.fly.io/sprites)
