Know that your app broke before a customer writes to you, and see the exact line that did it. [GlitchTip](https://glitchtip.com) is an open source error tracker that you host yourself, and a self-hosted alternative to Sentry, Rollbar and Bugsnag. It reads the data that Sentry's own SDKs send, so an app that already reports to Sentry only needs a new address. There is no charge for each error or each teammate, and your stack traces stay in your own database.

This template runs GlitchTip on Fly.io with its own Postgres database, a disk for your data, an HTTPS address and sign-ups that close after your account, ready for your first error a minute or two after you choose Deploy.

## What you can do with GlitchTip

- **Fix the crash, not the symptom.** Open an error and read the stack trace, the release, the browser and what happened just before it.
- **See one issue, not a thousand alerts.** GlitchTip groups the same error into one issue and counts it, so you see what hurts the most people.
- **Read minified JavaScript.** Upload source maps when you deploy, and an error points at the line you wrote.
- **Find the slow page.** Send a sample of your requests and see which ones take the longest, down to the database query.
- **Watch your sites.** Add an address and GlitchTip checks it around the clock. A heartbeat monitor does the reverse and tells you when a nightly job stays silent.
- **Search your logs beside your errors.** Send logs from the same SDK or over OpenTelemetry, with nothing else to install.

## GlitchTip compared with other tools

### GlitchTip vs Sentry

Sentry does more: session replay, profiling, cron monitoring and an AI agent that looks for the cause. Its free plan is for one person, and the paid plans bill by how much you send, so a busy week or a noisy bug can use up the plan. GlitchTip keeps to errors, performance, logs and uptime, uses the same SDKs, and has no quota when you run it yourself. Pick Sentry if you want replays and the deepest tools. Pick GlitchTip if you want to know what broke, for a fixed cost.

### GlitchTip vs self-hosted Sentry

You can run Sentry on your own server too. It is a set of many services, among them Kafka, ClickHouse and Redis, and Sentry asks for at least 16 GB of memory. GlitchTip is one program with a Postgres database, and it runs on a small server. Pick self-hosted Sentry if you need its features on your own hardware and have someone to look after it. Pick GlitchTip if nobody on the team wants that job.

### GlitchTip vs Rollbar

Rollbar is a hosted error tracker with a free plan, good grouping and links between errors and deploys. Your data is on its servers, and the plan sets how many errors you can send. GlitchTip has the same core and adds uptime checks and logs. Pick Rollbar if you want a hosted service with nothing to run. Pick GlitchTip if you want your errors in your own database, or if you already use a Sentry SDK.

## Hosted GlitchTip or self-hosting

GlitchTip's makers run a hosted version, with a free plan for side projects and paid plans by the number of events. They look after the server, and the paid plans come with support. See [GlitchTip's pricing](https://glitchtip.com/pricing).

Self-hosting gives you the same features with no limit on events, projects or people. It normally means a server, a database, a job queue, storage for files, HTTPS and someone who notices when it stops. This template prepares all of that. If GlitchTip helps you, its makers ask for an optional monthly donation for each user, which pays for their work.

## Hosting GlitchTip on Fly.io

This template runs GlitchTip and its Postgres database side by side on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, called a Volume. Your account, your projects, your errors and your source maps are all on that Volume, which grows by itself as you need it. After a week, GlitchTip packs older errors and logs into small files there, and you can still open them. The launch creates the database, the Volume, the HTTPS address and the key that signs sessions, and connects them. There is no database to rent, no queue to set up and nothing to configure.

## Why run GlitchTip on Fly.io

- **Your error tracker isn't on the server that just crashed.** It has a Machine of its own, so it keeps listening while your app is down.
- **Strangers can't join.** Sign-ups close as soon as you have your account, so nobody else can look for your stack traces.
- **One small bill.** GlitchTip, its database and its files share one Machine and one Volume, so there is no second service to pay for.
- **Errors point to the visitor, not the proxy.** The template tells GlitchTip which proxies to trust, a setting that is easy to miss behind any proxy.
- **It holds up when everything breaks at once.** That is when an error tracker matters most, so this template is tuned for it: a burst of reports waits its turn, and GlitchTip stays up.

## After you deploy

1. Create your account right away. The first person to sign up gets in, and then sign-ups close.
2. Make an organization and a project, and copy the project's DSN, the address your app reports to.
3. Put the DSN in a Sentry SDK in your app, then throw a test error and watch it arrive.
4. Add an alert that goes to Slack or Discord, or to email once you add a mail server.

The deploy notes below cover updates, backups, inviting your team, email, source maps and your own domain.

## Questions

### Is GlitchTip free?

Yes. It is open source under the MIT license, with every feature included and no paid edition for people who host it themselves. Fly.io bills the server and its Volume.

### How much does it cost to self-host GlitchTip?

{cost} The price covers GlitchTip, its database and its storage, for as many projects and teammates as you like. It grows only when your errors need a larger Volume.

### What are the alternatives to GlitchTip?

Sentry, if you want replays, profiling and AI help and are happy to pay for what you send. Rollbar and Bugsnag are hosted error trackers with nothing to run. Bugsink does error tracking only, with the same SDKs, and Fly.io has a template for it too. If you only need to know when a site is down, Uptime Kuma is simpler, and it is also one of Fly.io's templates.

### Does GlitchTip work with Sentry's SDKs?

Yes, that is how it receives errors. Install the Sentry SDK for your language, such as Python, JavaScript, Ruby, PHP, Go or Java, and give it GlitchTip's DSN in place of Sentry's. Your code stays the same.

### How do I move from Sentry to GlitchTip?

Make a project in GlitchTip and replace the DSN in your app's settings. New errors arrive in GlitchTip from the next deploy. Old issues stay in Sentry, so keep your account there until you no longer need them.

### How long does GlitchTip keep errors?

For 90 days, and you can change it with one setting. GlitchTip deletes older data by itself.

### Can my team use it?

Yes, with no charge for each person. Open sign-ups, send each teammate an invitation link, and close sign-ups again when everyone has joined.

### Is my data safe?

It is on a Volume that is encrypted at rest, and Fly.io takes a snapshot of it every day. Error reports can hold personal details, so set your SDK to leave out what you don't need. GlitchTip can also remove passwords and card numbers before it saves them, once you turn that on.

## Deploy GlitchTip on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the Volume and the HTTPS address. A minute or two later you create your account, paste one line into your app and see its first error arrive.

## Links

- [GlitchTip website](https://glitchtip.com)
- [GlitchTip source on GitLab](https://gitlab.com/glitchtip/glitchtip-backend)
- [GlitchTip docs](https://glitchtip.com/documentation)
- [Hosted GlitchTip pricing](https://glitchtip.com/pricing)
- [Fly Machines](https://docs.fly.io/machines)
- [Fly Volumes](https://docs.fly.io/volumes)
