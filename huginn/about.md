Have the web watched for you, and hear about it only when something changes. [Huginn](https://github.com/huginn/huginn) is free, open source automation that you host yourself: a self-hosted alternative to IFTTT and Zapier. You build it from small agents. One reads a page, a feed, a mailbox or an API, the next one decides if the news matters, and the last one sends you a message or calls another service. There is no charge for each task and no limit on how many agents you keep. People choose it to track prices, follow sites that have no feed, and connect tools without handing every password to another company.

This template runs Huginn on Fly.io with its own Postgres database and an HTTPS address. It is awake day and night, so your agents run on time while your laptop is closed.

## What you can do with Huginn

- **Catch a price drop.** An agent reads a product page every hour and picks out the price. Another one messages you on Telegram or Pushover when it goes below what you want to pay.
- **Follow a site that has no feed.** Turn a school's news page or a list of open jobs into an RSS feed that your reader can subscribe to.
- **Get one email instead of forty.** Collect headlines, weather and releases through the day, and send them to yourself as a digest at seven in the morning.
- **Notice when something goes quiet, or spikes.** Agents can spot a gap or a peak in a stream of events, such as a sensor that stopped or a sudden rise in mentions of your product.
- **Connect two tools that don't know each other.** Receive a webhook from one service, reshape the data, and post it to another, such as Slack or Jira.
- **Let a model read it first.** Send long text to an OpenAI-compatible API to summarize, sort or translate it before it reaches you.

## Huginn compared with other tools

Huginn has been around for more than ten years, and it was built for watching things. Most of the tools below start from connecting apps.

### Huginn vs IFTTT

IFTTT links two services with a tap and shines with smart home devices and phones. Its free plan allows only a few applets, and an applet is mostly one trigger and an action. In Huginn, an agent can feed any number of others, so you can filter, combine and wait before anything is sent. Pick IFTTT if you want your lights to turn on at sunset. Pick Huginn if you want to decide exactly what counts as news.

### Huginn vs Zapier

Zapier connects thousands of business apps, and someone who doesn't write code can set it up. It charges by the number of tasks you run, so checking something every minute gets expensive. Huginn asks more of you at the start, because agents are set up with options in JSON, and then it runs as often as you like. Pick Zapier if you need ready connections to your sales and office apps. Pick Huginn if your work is reading the web, and there is a lot of it.

### Huginn vs n8n

n8n is a visual workflow builder: you draw the steps on a canvas and run them. It has hundreds of integrations. Huginn's agents live on their own, remember what they saw, and react to each other. Its MIT license is also more open than n8n's own license. Pick n8n for business processes that you want to see as a drawing. Pick Huginn for a set of small watchers that run for years. Fly.io has a template for each.

### Huginn vs changedetection.io

changedetection.io does one job: it tells you when a web page changes, and it is quick to set up. Pick changedetection.io if that is all you need. Pick Huginn if the change is only the first step, and you want to filter it, combine it or send it on. Fly.io has a template for that one too.

## Hosting Huginn on Fly.io

The template runs Huginn from its official image on one VM that stays on, which Fly.io calls a Machine. Three containers share it: one serves the website, one runs your agents, and a small web server in front makes sure that a slow visitor can't hold up everyone else. You pay for one server, and if a part stops, it starts again by itself in seconds. An update takes the website away for less than a minute, and your agents carry on after it. Your agents and everything they collect go to a Postgres database on Fly.io's Managed Postgres, which the launch creates and connects over your private network. The admin account is made for you with a generated password. The launch also replaces Huginn's public default invitation code with a secret one, so strangers can't sign up.

## Why run Huginn on Fly.io

- **Schedules that keep running.** The Machine doesn't sleep, so an agent set to check every five minutes does it at four in the morning too.
- **Webhooks have somewhere to land.** The app gets a public HTTPS address, so other services can send events straight to an agent.
- **Your collection survives the server.** Agents, events and settings are in Managed Postgres, backed up every day, so the Machine can be replaced at any time.
- **A better place for API keys.** Huginn often holds tokens for your other accounts. They are in a database that is encrypted at rest and has no public address, behind a sign-in that only you can hand out.
- **Room to grow.** Start small, and give the Machine more memory with one command when you have more agents.

## After you deploy

1. Save the admin password from the deploy's first step, then sign in as `admin`.
2. Open the example agents to see how one passes its events to the next, and delete the ones you don't need.
3. Make a Website Agent for a page you check too often, and give it a schedule.
4. Connect a way to reach you, such as Telegram, Slack, Pushover or email.

The deploy notes below cover email settings, time zones, updates, backups and your own domain.

## Questions

### Is Huginn free?

Yes. Huginn is open source under the MIT license, and there is no paid edition. You pay Fly.io for the Machine and the database, and any outside service that your agents use may have a price of its own.

### How much does it cost to self-host Huginn?

{cost} That is one server for the website and the agents, and the Postgres database. An agent that runs every minute costs the same as one that runs once a day, because nothing is billed for each task.

### What are the best open source alternatives to Zapier?

Huginn, if you mostly watch sites, feeds and mailboxes. Node-RED, if you work with devices and data streams. n8n is another popular choice that you can host yourself, though its license limits some commercial uses.

### Do I need to know how to code to use Huginn?

You don't need to write programs, but it helps to be comfortable with settings. Agents are configured with a form and a block of JSON, and picking text from a page uses CSS selectors. Each agent type has its instructions beside the form.

### Can Huginn scrape websites?

Yes. The Website Agent reads HTML, JSON, XML and plain text, and picks out the parts you name. Pages that need a full browser to load are harder and need an extra service. Follow each site's terms, and don't check more often than you need.

### Can other people use my Huginn?

Yes. Each person gets their own account and agents. Give the invitation code only to people you trust, because an agent can call any address that your server can reach.

### Is my data safe in Huginn?

It is on your own server, in a database that is encrypted at rest and closed to the internet. Sign-up needs your invitation code. Keep the admin password in a password manager, because that account can see all users.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Huginn's `DOMAIN` to match, so that its links use the new address.

## Deploy Huginn on Fly.io

Choose Deploy, type the admin's email, and pick a name and a region. Fly.io creates the server, the database and the HTTPS address. A few minutes later you sign in, and your first agent can start watching.

## Links

- [Huginn on GitHub](https://github.com/huginn/huginn)
- [Huginn wiki](https://github.com/huginn/huginn/wiki)
- [Agent configuration examples](https://github.com/huginn/huginn/wiki/Agent-configuration-examples)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
