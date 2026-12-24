Outline is a knowledge base and wiki for teams. People write documents together in real time, keep them in collections and find them with search. Teams use it for internal docs, specs, support answers and onboarding. Outline stores no passwords: people sign in with a passkey, a sign-in provider such as Slack or Google Workspace, or a link sent by email.

## What you can do with Outline

- Start docs from templates with placeholders such as the date and the author.
- Edit a document together live, comment on a passage, and `@` mention a teammate to notify them.
- Publish a document or a collection at a public share link, with an expiry date.
- Let Anthropic's Claude, OpenAI's ChatGPT or Cursor search, read and edit your docs through Outline's built-in MCP server at `/mcp`, which an admin can turn off.
- Import Word and Markdown files, or a Notion workspace once you connect a Notion app.

## Hosting Outline on Fly.io

Outline is a Node.js app that needs PostgreSQL, Redis and storage for uploads, on local disk or S3-compatible. It needs HTTPS, WebSockets for live editing, and 512 MB of memory, with 1 GB or more recommended. Its secret key encrypts tokens and integration settings, not your documents.

This template runs Outline on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. The launch creates a Managed Postgres database, a Redis database from Upstash and a private Tigris bucket for uploads. It connects Outline to all three, keeps the keys as secrets, and turns on Outline's scheduler for its background jobs.

## After you deploy

1. Open the app and create your workspace right away. The first person to fill in the form becomes the admin.
2. Add a passkey in your account settings. Without one, you can't get back in after you sign out.
3. To let others in, add a sign-in provider or set up email for sign-in links and invites. Then limit who can join under Settings > Security.
4. Before an update, run `fly mpg backup create <cluster id>` and wait until `fly mpg backup list <cluster id>` shows it finished, because Outline changes its database when it starts. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`.
5. On the plan the template starts with, Managed Postgres keeps its daily backup for one day, so export Markdown, HTML or JSON from the settings for a copy you keep. Save the secret key too, with `fly ssh console -C "printenv SECRET_KEY"`, and never change it.

## Why run Outline on Fly.io

- **Everything Outline needs comes with the launch.** It reaches its database and Redis over the private network from the first deploy.
- **Assistants can reach the MCP server.** Claude connects from Anthropic's cloud, so Outline must answer on the internet, and the app has an HTTPS address from the first deploy.
- **Nothing on the Machine to lose.** Documents live in Managed Postgres and uploads in Tigris, so a new Machine starts with everything in place.

## Questions

### Who can join once I add a sign-in provider?

Anyone who can sign in with it, unless you set Allowed domains or Require invites under Settings > Security. With GitLab.com, or a Google app that isn't limited to your organization, that includes strangers.

### Which sign-in providers work?

Google, with Google Workspace only, plus Microsoft, Slack, Discord, email links and any OpenID Connect provider, such as GitLab. SAML needs a paid license.

### Is self-hosted Outline free?

The Community Edition is, under the Business Source License 1.1. Use it for your team, but don't sell it to others as a document service. AI answers, guests and SAML need a paid license.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, change `URL` in `fly.toml`, deploy, and update the redirect URL at your sign-in provider. Set up a sign-in provider or email links before you switch, because a passkey from the old address doesn't work on the new one.

## Links

- [Outline website](https://www.getoutline.com)
- [Outline source on GitHub](https://github.com/outline/outline)
- [Outline hosting docs](https://docs.getoutline.com/s/hosting)
- [Outline user guide](https://docs.getoutline.com/s/guide)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
