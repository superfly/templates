Your team already has the scripts. Give each one a form, a schedule, a webhook and a history, and stop running them from somebody's laptop. [Windmill](https://www.windmill.dev) is a workflow engine and internal tool builder that you can host yourself, and developers pick it as a code-first alternative to n8n, Retool and Airflow. You write a function in Python, TypeScript, Go, Bash or SQL. Windmill reads its parameters, installs what it imports, and turns it into something a colleague can run from a browser. The self-hosted Community Edition is free and doesn't count your runs.

This template runs Windmill on Fly.io with its own Postgres database and an HTTPS address, so your first script can be live a few minutes from now.

## What you can do with Windmill

- **Put a form on a script.** Write a function that refunds an order, and support gets a page with an order number field and a Run button. Nobody builds a front end, and nobody needs your terminal.
- **Retire the cron server.** Give the nightly report a schedule and see each run's log, result and duration in one list. When a run fails, you can read why.
- **Answer webhooks with real code.** Every script and flow gets its own URL and tokens. A Stripe payment can start a Python function that updates your database and posts in Slack.
- **Chain steps, and wait for a yes.** Build a flow where a TypeScript step fetches invoices, a SQL step finds the late ones, and a manager approves the list before the reminders go out.
- **Build the internal tool around it.** Combine your scripts with tables, buttons and charts in an app, in React or Svelte if you want full control.
- **Start from somebody else's work.** [Windmill Hub](https://hub.windmill.dev) has ready-made scripts and flows for common services. Copy one and change it.

## Windmill compared with other tools

Windmill overlaps with three kinds of tools: workflow automation, internal app builders and data orchestrators. The right pick depends on how much of the work is your own code.

### Windmill vs n8n

n8n starts from a canvas and a large catalog of ready-made nodes, with code as the step you add when a node falls short. Windmill starts from the code: each step is a script with its own dependencies that you can run, test and schedule alone. Pick n8n if most steps connect one online service to another, or if the people building them don't write code. Pick Windmill if most steps are scripts you would write anyway. Fly.io has a template for each.

### Windmill vs Retool

Retool is a polished builder for internal apps, with a workflow product beside it. It bills by the people who build and use the apps, and self-hosting comes with its Enterprise plan. Windmill puts the scripts first and gives each one a form without any building, then lets you design an app when a form isn't enough. Pick Retool if rich drag-and-drop screens are the main job. Pick Windmill if the logic behind the screens is the main job, or if you want to host it yourself for free.

### Windmill vs Airflow

Apache Airflow is the long-time standard for data pipelines, written in Python, with a big community and several companies that host it. It has more parts to run, and each pipeline is a graph that you define in code. Windmill runs Python next to TypeScript, Go, Bash and SQL, and you can test one step from a form before you deploy it. Pick Airflow if your data team already knows it or needs its many provider packages. Pick Windmill if you want scheduled jobs, webhooks and internal tools in one place.

### Windmill vs Temporal

Temporal makes long-running workflows reliable inside your own product's code, through its SDKs. You bring the workers and the screens. Windmill comes with an editor, forms, schedules and a run history. Pick Temporal for order processing inside your product. Pick Windmill for the automation around it.

## Windmill Cloud or self-hosting

Windmill Labs also hosts Windmill for you. On Windmill Cloud there are no servers or updates to think about, and the plans are on its [pricing page](https://www.windmill.dev/pricing).

Self-hosting the Community Edition costs nothing in licenses, has no limit on runs, and keeps your scripts and credentials on a server you control. It is made for smaller teams: it allows up to 50 users and three workspaces. Audit log details, SAML and autoscaling come with the paid Enterprise Edition.

Running Windmill yourself usually means a server, a Postgres database, HTTPS and a worker to look after. This template sets them up for you.

## Hosting Windmill on Fly.io

This template runs Windmill on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. Windmill's server, the worker that runs your scripts, and Postgres all sit in that Machine, from the makers' official images. The launch generates the database password, keeps it as a Fly.io secret, and gives Windmill its HTTPS address, so webhook URLs are right from the start. You choose the region. There is nothing else to configure.

## Why run Windmill on Fly.io

- **Schedules fire on time.** The Machine stays on, so the 3 a.m. job runs at 3 a.m. and a webhook gets its answer.
- **Your scripts run on their own VM.** Whatever a script does, it does inside a Machine that no other customer shares.
- **Credentials stay in your hands.** Windmill encrypts the API keys your scripts use, and its database is on a Volume encrypted at rest.
- **Close to your other apps.** Scripts can reach databases and services in your Fly.io organization over its private network, without a public port.
- **Room to grow.** Give the Machine more memory with one line in `fly.toml`, or add a second worker for more jobs at once.

## After you deploy

1. Open the app right away and go through the quick setup. Its last page replaces the default login with your own email and password. Until then, anyone who opens the site can sign in.
2. Create a workspace, write a small script and choose Test.
3. Deploy the script, then give it a schedule or copy its webhook URL.
4. Add your colleagues from the instance settings.

The deploy notes below cover updates, backups, a second worker and your own domain.

## Questions

### Is Windmill free?

The Community Edition is free to run as it is, for yourself or your company, however many jobs you run. Most of Windmill's code is open source under the AGPL, but the ready-made image also has proprietary parts. You need a commercial license from Windmill Labs to resell it, offer it as a managed service or build it into a product.

### How much does it cost to self-host Windmill?

{cost} Windmill charges nothing for the Community Edition, so the cost is the server: one Machine and its Volume, which hold Windmill, the worker and the database. There is no charge per run, per step or per user.

### What are the alternatives to Windmill?

n8n, if you prefer ready-made nodes to code. Retool or Appsmith, if you mostly need internal screens. Airflow, Prefect or Dagster, for data pipelines. Temporal, for workflows inside your own product.

### Which languages can I use?

Python, TypeScript, JavaScript, Go, Bash, PowerShell and SQL work right after the launch, and one flow can mix them. PHP, Ruby, Java, C#, Rust and R need Windmill's larger image, which the deploy notes name.

### How many jobs can run at the same time?

One, with the worker this template starts. Other jobs wait in line, and most scripts finish in a moment. If long jobs hold up short ones, add a second worker: the deploy notes show how.

### Who can sign in to my Windmill?

Only the people you add. There is no public sign-up. You decide who can write scripts and who can only run them. Anyone who writes scripts can run code on your server, so give that role to people you trust.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change the base URL in Windmill's instance settings, so webhooks and links use the new address.

### Is my data safe?

Your scripts, results and secrets are in a database that is off the public internet and asks for a password, on a Volume encrypted at rest. Fly.io takes a snapshot of it every day and keeps each one for five days. Keep a copy of your own as well: the deploy notes have the commands.

## Deploy Windmill on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address for you. A few minutes later you replace the default login, paste in the script you run most often, and give it a schedule.

## Links

- [Windmill website](https://www.windmill.dev)
- [Windmill source on GitHub](https://github.com/windmill-labs/windmill)
- [Windmill docs](https://www.windmill.dev/docs/intro)
- [Windmill plans and pricing](https://www.windmill.dev/pricing)
- [Windmill Hub](https://hub.windmill.dev)
- [Windmill compared with its alternatives](https://www.windmill.dev/docs/compared_to/peers)
