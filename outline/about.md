Outline is a knowledge base and wiki for teams. People write documents together in real time, keep them in collections and find them with search. Teams use it for internal docs, product specs, support answers, meeting notes and onboarding. Outline stores no passwords: people sign in with a passkey, a sign-in provider such as Slack or Google Workspace, or a link sent by email.

## What you can do with Outline

- Keep docs in collections, and start new ones from templates with placeholders and variables such as the date and the author.
- Edit a document together live, comment on a passage, and `@` mention a teammate to notify them.
- Publish a document or a whole collection to the web at a share link, with an expiry date.
- Let Claude, ChatGPT or Cursor search, read and edit your docs through Outline's built-in MCP server.
- Import pages from Notion, Word or Markdown files.

## Hosting Outline on Fly.io

Outline is a Node.js app that needs PostgreSQL, Redis and a place for uploaded files, on local disk or in S3-compatible storage. It needs HTTPS, and live editing needs WebSockets. A secret key encrypts data, and a lost key makes that data unreadable. It has no email-and-password sign-in. Background jobs clean up files, send reminders and empty the trash.

This template runs Outline on one Machine that stays on, with no Volume. The launch creates a Managed Postgres database, a Redis database from Upstash and a private Tigris bucket for uploads. It passes their addresses and keys to Outline as secrets, and generates the secret key once. It also turns on Outline's own scheduler for the background jobs.

## After you deploy

1. Open the app and create your workspace right away. The first person to fill in the form becomes the admin.
2. Add a passkey in your account settings. Without one, you can't get back in after you sign out.
3. To let others in, add a sign-in provider, such as Google Workspace, Microsoft, Slack or OpenID Connect, or set up email for sign-in links, invites and update emails.
4. To update, change the image tag in `fly.toml` and run `fly deploy`. Outline changes its database when it starts, and the change can't always be undone, so run `fly mpg backup create <cluster id>` first.
5. Managed Postgres backs up the database every day, and uploads stay in the bucket. For a copy you keep, export Markdown, HTML or JSON from the settings. Never change the secret key.

## Why run Outline on Fly.io

- **Everything Outline needs comes with the launch.** Postgres, Redis and the bucket exist before the first deploy, and Outline reaches Postgres and Redis over the private network.
- **Assistants can reach the MCP server.** Claude connects from Anthropic's cloud, so Outline must answer on the internet. The app has an HTTPS address from the first deploy.
- **The keys stay out of files.** The secret key and the database, Redis and bucket keys are Fly.io secrets, encrypted in a vault, not lines in an `.env` file.
- **Nothing on the Machine to lose.** Documents live in Managed Postgres, which has automatic backups, and uploads live in Tigris. A new Machine starts with everything in place.

## Questions

### Can people sign in with a password?

No. They use a passkey, a sign-in provider, or a link by email once you set up mail.

### Which sign-in providers work?

Google, with Google Workspace only, plus Microsoft, Slack, Discord, GitLab, OpenID Connect and email links. SAML needs a paid license.

### Is self-hosted Outline free?

The Community Edition is, under the Business Source License 1.1. Use it for your team, but don't sell it to others as a document service. AI answers, guests and SAML need a paid license.

### Can I connect Claude or ChatGPT?

Yes, through Outline's MCP server at your URL plus `/mcp`. An admin can turn it off for the workspace.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, change the URL in `fly.toml`, deploy, and update the redirect URL at your sign-in provider. A passkey works for one domain, so add a new one.

## Links

- [Outline website](https://www.getoutline.com)
- [Outline source on GitHub](https://github.com/outline/outline)
- [Outline hosting docs](https://docs.getoutline.com/s/hosting)
- [Outline user guide](https://docs.getoutline.com/s/guide)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
