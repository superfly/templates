Every team has a spreadsheet that should have been an app by now. [Budibase](https://budibase.com) is a free, open source, low-code builder that gets you there: connect a database or start with a table, drag a form and a list onto a screen, and publish a tool your team can sign in to. If Retool's price per person puts you off, this is the one to host yourself.

It builds more than screens. Automations run on a schedule or when a row changes, and AI agents can answer requests and act on your data with the model you choose. This template sets up Budibase on Fly.io with its databases, its file storage and your admin account ready.

## What you can do with Budibase

- **Replace a shared spreadsheet.** Import a CSV, get a table with forms and search, and stop worrying about who sorted column B.
- **Put an admin panel on your database.** Point Budibase at Postgres, MySQL, SQL Server, MongoDB or a REST API, and it can make the list, edit and create screens for you.
- **Collect requests and approvals.** Build a form for time off, purchases or IT help, send it to the right person, and keep a record of the answer.
- **Automate the follow-up.** When a row changes, a form comes in or the clock strikes nine, send an email, post to Slack or Discord, or call another service.
- **Give a customer or supplier a portal.** Each app has its own address and roles, so people see only the screens and rows you allow.
- **Add an AI agent.** Bring an API key from OpenAI, Anthropic, Google or another provider, and let an agent look things up and do the routine steps.

## Budibase compared with other tools

### Budibase vs Retool

Retool is the best-known tool of this kind, with a deep set of components and a lot of room for people who write JavaScript and SQL. It bills per person each month, with separate rates for builders and for the people who use the apps, and it keeps self-hosting for its Enterprise plan. Budibase is open source, and its free self-hosted plan has no limit on people or apps. Pick Retool if developers build the tools and the budget is there. Pick Budibase if you want the whole company on it without counting seats.

### Budibase vs Appsmith

Appsmith is open source too, and it suits developers: you wire widgets to queries with JavaScript. Budibase does more by itself. It has its own database, so you can start with no data source, and it can make screens from a table. Pick Appsmith if you like to write the logic. Pick Budibase if you'd rather click it together and write code only where it helps.

### Budibase vs ToolJet

ToolJet is another open source builder, with a visual canvas, its own database and AI help for building apps. The two are close. Budibase leans toward forms, approvals and automations that non-developers can keep running, and ToolJet leans toward free-form dashboards. Pick ToolJet if you want to lay out dashboards freely. Pick Budibase if forms, approvals and automations are most of the work. Both are free to host yourself.

### Budibase vs NocoDB

NocoDB turns a database into a spreadsheet that people can share, like Airtable. That's perfect when a grid is all you need. Budibase is for the step after that, when people need screens, roles and a button that does something. Fly.io has a template for each.

## Budibase Cloud or self-hosting

Budibase Cloud is the quickest start, and the Budibase team runs the updates. Self-hosting puts the apps and the data on your own server, and the free plan covers as many people and apps as the server can carry. You look after updates yourself, which here means changing one line and deploying again.

The free self-hosted plan has one workspace. Custom branding, user groups, audit logs and a few other company features need a paid license key, which you can add to the same server later.

## Hosting Budibase on Fly.io

Budibase is several programs working together: the builder, a database, a cache, file storage and the part that talks to AI models. The project packs them into one image, and this template runs that image on one VM, which Fly.io calls a Machine. There's nothing to wire together.

Your apps, rows, files and accounts live on one disk, a Fly Volume, so they stay when Budibase restarts or updates. The Machine stays on, because your team needs its tools at any hour and automations run on their own schedule.

## Why run Budibase on Fly.io

- **Nobody can claim it before you.** Many self-hosted apps give the admin account to the first visitor. This template makes yours during the launch, with a strong generated password.
- **Internal parts stay internal.** Each database and service gets its own generated password, and only the Budibase web address is public.
- **Data and passwords are encrypted.** Volumes are encrypted at rest, and Fly.io keeps your secrets encrypted in a vault.
- **A snapshot every day.** Fly.io copies the disk daily, so a bad afternoon doesn't cost you the app.
- **Near your team and your data.** Pick the region nearest you in North America, Europe or Asia. If your Postgres database is on Fly.io too, put them in the same region. The deploy notes have the setting that connects them privately.
- **A real address.** Budibase gets a `fly.dev` name with HTTPS, and you can add your own domain.

## After you deploy

1. Save the admin password from the launch page and sign in.
2. Import a CSV or connect a database.
3. Let Budibase make screens from a table, then change what you don't like.
4. Publish the app, invite a colleague, and send them the link.

The deploy notes below cover email, updates and backups.

## Questions

### Is Budibase free?

Yes. Budibase is open source under the GPL v3 license, and the free self-hosted plan has unlimited people and apps. The apps you build are yours to license as you like. Some company features, such as custom branding, user groups and audit logs, are part of paid plans.

### How much does it cost to self-host Budibase?

{cost} The price covers the Machine and the disk for your apps and data. It doesn't grow with each person you add. The disk grows by itself when your data fills it, and only that part of the price goes up. If you use AI, your model provider bills you separately.

### What are the alternatives to Budibase?

Retool is the best-known hosted one. Appsmith and ToolJet are the closest open source tools. If you mostly need a shared grid, look at NocoDB, and if you need a backend with an API for a website, look at Directus. Fly.io has a template for NocoDB and for Directus.

### Do I need to know how to code?

No. You can build a working app from tables, forms and ready-made blocks. If you know some JavaScript or SQL, you can use them in queries, formulas and automations.

### Which databases does Budibase work with?

It has its own built-in database, and it connects to Postgres, MySQL, MariaDB, SQL Server, Oracle, MongoDB, Snowflake, Google Sheets, Airtable, REST APIs and more. You can mix several sources in one app.

### Can people outside my company use the apps?

Yes. You can make an app public, or invite people by email and give them a role. A public form for customers and a private panel for your staff can use the same table.

### Which AI models can I use?

OpenAI, Anthropic, Google, Mistral, Groq and OpenRouter work with your own API key, and so does any service with an OpenAI-compatible API. Apps and automations work without a model.

### How many people can one server handle?

This template's size suits a team that uses a handful of apps through the day. If pages slow down as you grow, give the Machine more CPU and memory with one command.

## Deploy Budibase on Fly.io

Enter your email and deploy. A few minutes later you have a builder at its own address, with your account in charge. Bring the spreadsheet everybody complains about, and turn it into an app this afternoon.

## Links

- [Budibase website](https://budibase.com)
- [Budibase documentation](https://docs.budibase.com/docs)
- [Budibase on GitHub](https://github.com/Budibase/budibase)
- [Data sources](https://docs.budibase.com/docs/data-sources)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
