Catch the crashes in your apps without paying per event. Bugsink is an error tracker that you host yourself, and a lightweight alternative to Sentry that works with the Sentry SDK your app already uses: change one address, the DSN, and your errors start arriving. It groups them into issues with the stack trace and the request that failed, and alerts you on Slack, Discord, Microsoft Teams, Telegram or email when a new error appears or an old one comes back. Its source is public, and it is free to run for yourself and your company.

This template runs Bugsink on Fly.io with a disk for its database and an HTTPS address, ready for your first project a few minutes after you choose Deploy.

## What you can do with Bugsink

- **Keep the SDK you have.** Any Sentry SDK works, in Python, JavaScript, Ruby, Go, PHP, Java and more. You change only the DSN.
- **Hear about new errors and regressions.** Get a message when an error first appears, or when one you resolved comes back.
- **Read the real line of code.** Upload source maps with the Sentry CLI, and minified JavaScript errors point to your own source.
- **Triage fast.** Search issues, see how often each one happens, and resolve or mute it.
- **Let your agent debug.** A script or an AI agent can read issues and stack traces through Bugsink's API with a token.
- **Bring your team.** Invite people to a team and its projects, and resolve issues together.

## Bugsink compared with other tools

### Bugsink vs Sentry

Sentry is the error tracker most teams know, and it does much more than errors: performance tracing, session replay and logs. Its free plan is for one user with a monthly error quota, and its paid plans grow with your volume. Bugsink does error tracking only, with the same SDKs, and the cost is one server, small enough to fit in Fly.io's Free plan, however many errors you send. Pick Sentry if you want tracing and replay in the same product. Pick Bugsink if errors are what you need, at a flat cost.

### Bugsink vs GlitchTip

GlitchTip is another tracker that works with the Sentry SDKs, open source, with hosted plans priced by events a month. Bugsink keeps to error tracking and runs as one container with a SQLite database, so there is nothing else to set up or look after. Pick GlitchTip if you want an open source license or uptime checks in the same tool. Pick Bugsink for the smallest setup.

## Managed Bugsink or self-hosting

The makers of Bugsink also run it for you as a managed service, with your data in the EU, ready to use with no server to look after. It is the same product, so you can move between the two later. See the [Bugsink website](https://www.bugsink.com) for its plans.

Self-hosting keeps your errors, which often carry user IDs, email addresses and request data, on your own infrastructure, and the cost is the server. Running it yourself usually means a server, a disk for the database, HTTPS and a background worker. This template sets them up for you.

## Hosting Bugsink on Fly.io

Bugsink is a Python web server and a background worker in one container, with users, projects and events in a SQLite database that its docs call ready for production. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The launch generates the secret key and your admin account, and turns off public sign-up, so only people you invite can join. The app gets an HTTPS address from the first deploy, and that address is the DSN host for every app you connect.

## Why run Bugsink on Fly.io

- **A crash at 3 a.m. gets recorded.** The Machine stays on, so it receives errors at any hour.
- **Personal data stays protected.** Error reports can hold user IDs, emails and session tokens, and their Volume is encrypted at rest.
- **One address for every app.** Apps on any host, phone apps and browsers can all report to its HTTPS address.
- **Room to grow.** Give the Machine more memory or the Volume more space when your error volume grows.

## After you deploy

1. Sign in with the email and password from the deploy's first step.
2. Create a team and a project, and copy the DSN that Bugsink shows.
3. Put the DSN in your app's Sentry SDK and send a test error.

The deploy notes below cover alerts, email, rate limits, backups, updates and your own domain.

## Questions

### Is Bugsink free?

Yes, to run for yourself and your company. Its source is public under the PolyForm Shield license, which only forbids offering it as a service that competes with Bugsink. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Bugsink?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Bugsink?

Sentry, if you want tracing and replay too. Managed Bugsink, if you want the same tool hosted. GlitchTip, if you want another tracker that works with the Sentry SDKs.

### Does it work with my Sentry SDK?

Yes. Bugsink accepts events from the Sentry SDKs as they are. Point the SDK's DSN at your Bugsink project, and nothing else in your code changes.

### Does Bugsink do tracing, session replay or logs?

No, it tracks errors only. It tells the Sentry SDKs to stop sending traces, and skips replays and logs.

### Can I move from Sentry?

Yes. Create a project in Bugsink and swap the DSN in your app. New errors go to Bugsink from the next deploy, and your past events stay in Sentry.

### Is my data safe?

Your errors stay on your own Volume, encrypted at rest, and only people you invite can sign in. Bugsink sends its maker a short usage report, such as its version and user count, and one setting turns that off.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Bugsink's address in `fly.toml`. The deploy notes say how to keep both addresses while you update your apps.

## Deploy Bugsink on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you sign in, create a project and watch your first error arrive.

## Links

- [Bugsink website](https://www.bugsink.com)
- [Bugsink source on GitHub](https://github.com/bugsink/bugsink)
- [Bugsink docs](https://www.bugsink.com/docs/)
- [Bugsink settings](https://www.bugsink.com/docs/settings/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
