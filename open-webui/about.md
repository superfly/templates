Open WebUI is a chat site for AI models that you run yourself. It has no models of its own: you connect OpenAI, OpenRouter, any OpenAI-compatible API or Ollama. It serves one person or a team, with accounts, groups and shared knowledge bases.

## What you can do with Open WebUI

- Chat with any model you connect, and compare two answers side by side.
- Ask questions of your files or a knowledge base, and get answers that cite the source.
- On the Machine, run a prompt on a schedule, such as a daily summary, or from a webhook.
- Install Open WebUI on your phone from the browser.
- Give models tools from MCP servers, or web search once an admin picks a search engine.

## Hosting Open WebUI on Fly.io

Open WebUI is one Python server. It keeps users, chats, settings, uploaded files and their search index in one data folder, with SQLite. A secret key signs sessions and encrypts saved sign-in tokens. The provider's API key is in the database as plain text, so keep backups private.

This template runs Open WebUI on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. The launch generates the secret key, sets the HTTPS address, creates the admin and connects your provider key.

For one person, the template can instead use a Linux VM that sleeps between uses and keeps its disk, which Fly.io calls a Sprite.

## After you deploy

1. Sign in with the admin email right away. If the sign-in fails, destroy the app: no admin was made, and anyone could sign up as one.
2. Open WebUI reads the launch settings only on its first start. Change the provider or key later under Connections in the admin settings.
3. To let others in, turn on sign-ups in the admin settings. New accounts wait until you approve them.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. The database changes are one-way.
5. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. On a Sprite, run the setup script again as `VERSION=<version> bash setup.sh`.
6. A full backup is the data folder plus the secret key. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.

## Why run Open WebUI on Fly.io

- **Automations need a server that's on.** A daily summary runs whether or not anyone has a tab open.
- **HTTPS from the first deploy.** Open WebUI has no HTTPS of its own, and the phone install needs it.
- **Chats and the provider key sit on an encrypted disk.** The Volume is encrypted at rest.
- **A Sprite costs almost nothing between chats.** Asleep, it costs only its stored data, and it wakes on the next request with your chats on its disk.

## Questions

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>` and point its DNS at the app. Then set `CORS_ALLOW_ORIGIN` in `fly.toml` to it and deploy, and change the WebUI URL in the admin settings.

### Can I use Anthropic, Ollama or another provider?

Yes. Under Connections in the admin settings, add `https://api.anthropic.com/v1` for Anthropic, or any OpenAI-compatible URL. For Ollama, turn on Ollama there first, then add its URL.

### Why is a large document slow to upload?

The default embedding model runs on the Machine's CPU, so a large file can take minutes. Set the embedding engine to OpenAI under Settings > Documents, then reindex your knowledge.

### I lost the admin password. How do I get back in?

The launch password does nothing after the first start. Open WebUI's sign-in guide shows how to write a new password hash into the database.

### Is Open WebUI free?

Yes, under the Open WebUI License: BSD-3 terms plus a branding clause. OpenAI or OpenRouter bills your usage, and Fly.io bills the Machine or Sprite.

## Links

- [Open WebUI website](https://openwebui.com)
- [Open WebUI source on GitHub](https://github.com/open-webui/open-webui)
- [Open WebUI docs](https://docs.openwebui.com)
- [Back up Open WebUI](https://docs.openwebui.com/tutorials/maintenance/backups)
- [Reset a lost admin password](https://docs.openwebui.com/troubleshooting/sign-in)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Sprites](https://docs.fly.io/sprites)
