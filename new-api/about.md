New API is a self-hosted gateway for AI models, built on the One API project. You add your provider accounts once, and people and apps call them through one address with keys that New API issues. Teams use it to share OpenAI, Anthropic, Google or DeepSeek accounts, with a quota for each person and a log of who used what.

## What you can do with New API

- Call one model in the OpenAI, Anthropic or Google Gemini request format, whichever your app uses.
- Give each API key a quota, an expiry date and a list of models it may use.
- Put several provider accounts behind one model name, with priorities and weights.
- See the model, tokens and cost of each call in the usage logs.

## Hosting New API on Fly.io

New API is one Go server with a web console. It keeps users, provider keys, quotas and logs in a database: SQLite by default, or MySQL or PostgreSQL. A session secret signs people's sign-ins, and changing it signs everybody out.

This template runs New API on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and log files. The launch creates the session secret. The version it runs is a release candidate.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and finish the setup wizard right away. Until you do, anyone who opens the address can become the administrator. Save the password: a reset needs email, which isn't set up. Choose Personal use if you don't plan to charge people.
2. Close sign-up: under System Settings > Authentication > Basic Authentication, turn off Registration Enabled and save.
3. Add `SESSION_COOKIE_SECURE = "true"` and `SESSION_COOKIE_TRUSTED_URL = "https://<app>.fly.dev"` to `[env]` in `fly.toml`, then run `fly deploy`. New API's docs ask for both on a public address.
4. Under Channels, create a channel with your provider's key and models, and test it.
5. Under API Keys, create a key. Clients use it with the base URL `https://<app>.fly.dev/v1`.
6. Before an update, read the release notes, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run New API on Fly.io

- **Provider keys sit on an encrypted disk.** New API saves them in its database as plain text, and the Volume under it is encrypted at rest. Guard any copy you download.
- **Quotas and logs outlast an update.** They stay on the Volume, and Fly.io keeps each daily snapshot of it for 5 days.

## Questions

### Who can spend money through my New API gateway?

Anyone who holds an API key it issued, up to that key's quota and the quota of the account that owns it. New accounts start with no quota, so a stranger who signs up can't make paid calls until you grant some.

### Why does New API say my quota is insufficient?

The account ran out, even if the key is set to Unlimited Quota. Each call also draws on the key owner's account, the administrator's included. Add more under Users, with Edit and then Adjust Quota.

### Why does sign-in fail with a 429 error?

New API allows 20 sign-ins and page loads in 20 minutes from each address, and here all visitors share one. To count each visitor separately, add `TRUSTED_PROXIES = "172.16.0.0/12,<address>,<address>"` to `[env]`, with every address that `fly ips list` shows, and run `fly deploy`. That also clears the count.

### Can I use my own domain with New API?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change Server Address under System Settings > Site & Branding, which password-reset links and sign-in providers use, and put the new address in `SESSION_COOKIE_TRUSTED_URL`.

### Is New API free?

Yes, under the AGPL 3.0 license. Your model providers bill the usage, and Fly.io bills the Machine and Volume.

## Links

- [New API website](https://www.newapi.ai)
- [New API source on GitHub](https://github.com/QuantumNous/new-api)
- [New API docs](https://docs.newapi.ai/en/docs)
- [Environment variables](https://docs.newapi.ai/en/docs/installation/config-maintenance/environment-variables)
- [Common questions](https://docs.newapi.ai/en/docs/support/faq)
