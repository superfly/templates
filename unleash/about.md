Ship the code today and turn the feature on when you're ready. [Unleash](https://www.getunleash.io) is an open source feature flag server that you host yourself, a self-hosted alternative to LaunchDarkly. You wrap a new feature in a flag, deploy it switched off, then open it to your own team, to one customer or to a tenth of your users from a web page. If it misbehaves, you switch it off again, with no rollback and no redeploy. Teams pick it because the open source edition has no charge per seat, per user or per flag check, and because your users' data can stay inside your own apps.

This template gives you Unleash on Fly.io with its Postgres database and an HTTPS address that your apps can reach, ready for your first flag a few minutes from now.

## What you can do with Unleash

- **Release on Tuesday morning, not Friday night.** Merge and deploy the new checkout behind a flag all week, then turn it on when everyone is at their desk.
- **Let a few people go first.** Open a feature to 5% of users, watch your error rate, then move it to 25% and on to everyone. Each user keeps the same answer every time.
- **Keep a kill switch.** When a payment provider goes down at night, whoever is on call turns that option off in the browser.
- **Give one customer early access.** A rule on user ID, region, app version or any field of your own decides who sees what.
- **Try two versions.** Variants split users between a green button and a blue one, and your own analytics tells you which one won.
- **Ask why before users do.** Type in a user and an environment, and the playground shows which flags they get and the rule behind each answer.
- **Clean up after yourself.** Unleash marks flags that have outlived their purpose, so old ones don't pile up in the code.

## Unleash compared with other tools

### Unleash vs LaunchDarkly

LaunchDarkly is the name most teams know. It's a hosted service with streaming updates, guarded releases that roll back on their own, and a bill that follows your connected services and monthly users. There is no version to host yourself. Unleash covers the daily work of flags, gradual rollouts, targeting and variants, on a server you control. Pick LaunchDarkly if you want releases watched for you across many teams and have the budget for it. Pick Unleash if you want flags without a bill that grows with your traffic.

### Unleash vs Flagsmith

Flagsmith is open source too, and treats remote configuration as an equal part of the job. A flag can hold a value, such as a price or a banner text, that you override for one user or segment. Unleash is built around rollout rules, with each flag carrying one or more strategies for each environment. Pick Flagsmith if you mostly want to change values without a deploy. Pick Unleash if you mostly want to control who gets a feature, and when.

### Unleash vs GrowthBook

GrowthBook starts from the experiment. It reads results from your data warehouse and does the statistics, with flags as the way to run the test. Unleash splits the traffic but leaves the analysis to the tools you already have. Pick GrowthBook if your question is "which version earns more?". Pick Unleash if your question is "is this safe to ship?".

## Unleash Cloud or self-hosting

The company behind Unleash sells Unleash Enterprise, on its own cloud or on your servers, priced per seat ([pricing](https://www.getunleash.io/pricing)). It adds unlimited projects and environments, single sign-on, approval before a change, custom roles, and release plans that advance and stop by themselves. For a large company with auditors, those are worth paying for.

The open source edition is free to host. It gives you one project, two environments called development and production, basic roles, every SDK, the API, webhooks and Slack notices. Its makers aim it at smaller setups. For one product team that wants flags this week, it is plenty. Running it yourself means a server, PostgreSQL, HTTPS and a safe admin login, and this template sets those up.

## Hosting Unleash on Fly.io

The template runs Unleash from its official Docker image on one VM that stays on, which Fly.io calls a Machine, and keeps your flags in a Postgres database on Fly.io's Managed Postgres. The two talk over your organization's private network. Unleash prepares the database when it first starts, so there is nothing to migrate or import.

A fresh Unleash comes with a well-known default password, and people forget to change it. This one never has it. The launch generates a password for your admin account, shows it to you once, and sets it before the server first answers.

## Why run Unleash on Fly.io

- **Close to the apps that ask.** Put Unleash in the same region as your services. Apps in the same Fly.io organization can also reach it over the private network, without going out to the internet.
- **Your flags outlive the server.** They're in Managed Postgres, encrypted at rest and backed up every day, so replacing the Machine loses nothing.
- **Always there when an app starts.** The Machine stays on, because a service that boots needs its flags right away. Running SDKs keep a copy in memory and carry on if Unleash is briefly down.
- **Keys kept out of files.** The admin password and the database address are Fly.io secrets, encrypted in a vault and handed to Unleash when it starts.

## After you deploy

1. Save the password that the launch shows you, and sign in as `admin`.
2. Create a flag, give it a gradual rollout, and turn it on in development.
3. Make an API token, install the SDK for your language, and wrap one small feature.
4. Invite your team. Unleash gives you a link to send to each person.

The deploy notes below cover email, updates, backups and a lost password.

## Questions

### Is Unleash free?

The open source edition is free to run, for work or for yourself, with no charge per seat or per request. Unleash Enterprise is a paid product with single sign-on, approvals and unlimited projects. On Fly.io you pay for the Machine and the database.

### How much does it cost to self-host Unleash?

{cost} The price covers one small Machine and a Managed Postgres database. Flag checks add nothing, because the server SDKs download the rules and decide inside your app.

### What are the alternatives to Unleash?

LaunchDarkly, for a hosted service with the most automation. Flagsmith, for open source flags that double as remote configuration. GrowthBook, for experiments on top of your data warehouse.

### Which languages does Unleash support?

There are official SDKs for Node.js, Python, Go, Java, Ruby, PHP, .NET and Rust, and for the browser, React, iOS, Android and Flutter. Unleash also works with OpenFeature, the open standard for flags, and any language can call its HTTP API.

### What happens to my app if Unleash is down?

It keeps running on the last flags it fetched. Each SDK holds the rules in memory, so your app doesn't wait on Unleash for every check. A change you make reaches your apps once Unleash is back.

### Does Unleash see my users' data?

With the server SDKs, no. They download the rules and decide inside your own app, so user IDs and emails never leave it. The browser and mobile SDKs do send the fields you target on, and here they go to your own server.

### Can I move from LaunchDarkly to Unleash?

Yes, a flag at a time. Create the same flag in Unleash, point the code at the new SDK, and remove the old check once both agree. If your code uses OpenFeature, you change the provider and leave the checks alone.

## Deploy Unleash on Fly.io

Choose Deploy, pick a name and the region nearest your apps, and Fly.io creates the Machine, the database and the HTTPS address. Sign in with the password you're given, make your first flag, and put your next risky change behind it.

## Links

- [Unleash website](https://www.getunleash.io)
- [Unleash source on GitHub](https://github.com/Unleash/unleash)
- [Unleash quickstart](https://docs.getunleash.io/get-started/quickstart)
- [Unleash SDKs](https://docs.getunleash.io/sdks)
- [Open source and Enterprise compared](https://docs.getunleash.io/support/oss-comparison)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
