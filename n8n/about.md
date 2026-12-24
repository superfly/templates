n8n is a workflow automation tool. You build each workflow on a canvas, one node at a time: a trigger such as a schedule, a webhook or a chat message, then the apps, APIs and AI models it calls. When a step needs logic that the built-in nodes don't cover, you write it in a Code node. n8n built it for technical teams that want a visual builder and code in one place.

## What you can do with n8n

- Pull new orders from your store's API every morning, merge them with last week's numbers and post a summary in Slack.
- Start a workflow from a payment, a form or a GitHub event through its own webhook URL.
- Give a new hire access to Slack, Jira and Notion from one workflow.
- Build an AI agent that calls your tools, with a person approving a step before the agent takes it.
- Offer your workflows as tools to AI assistants and coding agents through the MCP Server Trigger node.

## Hosting n8n on Fly.io

n8n runs from its Docker image, the only way to self-host it from n8n 3.0. It keeps workflows, saved credentials and the record of each run in a database, SQLite unless you give it Postgres, and it encrypts the credentials with a key. Schedules and webhooks fire only while n8n is running, and it needs 1 GB of memory. With less, it runs out and restarts.

This template runs n8n on one VM that stays on, which Fly.io calls a Machine. It creates a Postgres database on Fly.io's Managed Postgres and connects n8n to it over your organization's private network. Files from workflows go into that database too, so the Machine needs no Volume. The launch generates the encryption key once, keeps it as a Fly.io secret, and sets n8n's editor and webhook URLs to the app's HTTPS address.

## After you deploy

1. Open the app and create the owner account right away. Until someone does, anyone who opens the URL can.
2. Save a copy of the encryption key somewhere safe. A restored database can't decrypt its credentials without it.
3. Invite your team from Settings, under People & access. Without email settings, n8n gives you invite links to send yourself, and nobody can reset a forgotten password.
4. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. n8n changes its database when the new version starts, and the old image doesn't undo that, so read the release notes first.
5. A full backup is the database plus the encryption key. Managed Postgres takes backups on its own, and `fly mpg backup create <cluster id>` takes one before an update.

## Why run n8n on Fly.io

- **Webhooks get an address that answers.** The Machine stays on behind an HTTPS address from the first deploy, and every webhook URL in n8n already uses it.
- **n8n and its data stay together.** The Machine and the database run in the region you pick and talk over your private network, not the public internet.
- **The key never sits in a file.** Fly.io keeps secrets encrypted in a vault and hands them to n8n as environment variables.

## Questions

### Does n8n need a database?

n8n uses SQLite unless you give it Postgres. This template uses Managed Postgres, so workflows and run history live outside the Machine and survive every deploy.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point your DNS at the app, and Fly.io issues the certificate. Then set n8n's editor and webhook URLs in `fly.toml` to the new address and deploy.

### Is self-hosted n8n free?

The Community edition is free under n8n's Sustainable Use License, for internal business or personal use. Paid features such as SSO need a license key from n8n. Fly.io bills for the Machine and the database.

### Can the Code node run Python?

Not in this template. Python needs n8n's separate task runner container, which this template doesn't include.

## Links

- [n8n website](https://n8n.io)
- [n8n source on GitHub](https://github.com/n8n-io/n8n)
- [n8n docs](https://docs.n8n.io)
- [Back up and restore n8n](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
