Stop editing the database by hand to fix one customer's order. [Appsmith](https://www.appsmith.com) is an open source builder for internal tools that you host yourself, a self-hosted alternative to Retool. You connect a database or an API, drag a table, a form and a few buttons onto a page, and write a little JavaScript where you need it. An hour later, support has a screen for refunds and nobody asks you to run a query. Teams choose it because it speaks to the data they already have, because it doesn't charge for each person who opens a tool, and because passwords to production stay on a server of their own.

This template puts Appsmith on Fly.io with its database, its storage and an HTTPS address, next to the apps and databases you run there. Deploy it, create your account, and connect your first database today.

## What you can do with Appsmith

- **Give support an admin panel.** Search a customer, see their orders and refund one, with a confirm button in front of the part that can't be undone.
- **Replace the shared spreadsheet.** Put a proper form on top of the stock list, so a typo in cell F212 can't break the week.
- **See the business on one page.** Draw charts from PostgreSQL, a REST API and Google Sheets side by side, with a date picker that drives all three.
- **Put an approval step in the way.** Requests come in through a form, a manager presses Approve, and the query runs then and not before.
- **Write code when dragging isn't enough.** Every field takes JavaScript, and you can add JavaScript libraries for dates, money or CSV files.
- **Share a tool with one link.** Let people edit, or only use it, and make an app public when anyone should see it.

## Appsmith compared with other tools

### Appsmith vs Retool

Retool is the product that made this kind of tool popular. It's polished, it has workflows and an AI builder, and it charges for each builder and for each person who uses what they build. Appsmith covers the same daily work, tables, forms, queries and scripts, with fewer ready-made extras. Pick Retool if you want the most complete hosted product and the seats are in the budget. Pick Appsmith if a tool for the whole warehouse shouldn't cost a seat for everyone in the warehouse.

### Appsmith vs Budibase

Budibase is open source as well, and comes with its own tables and automations, so you can start with no database at all. It builds a working form from a table in a few clicks. Appsmith expects you to bring the data and gives you more control over the page and the code behind it. Pick Budibase for request forms and simple records. Pick Appsmith if a developer will build the tool and wants to write queries and JavaScript.

### Appsmith vs NocoDB

NocoDB turns a database into a spreadsheet that people can sort, filter and edit. That is often all you need, and it takes less memory. It can put simple pages on top of those tables too. Appsmith goes further when a screen needs its own logic: what each button does, in which order, in JavaScript. Pick NocoDB if your team wants to work in the table. Pick Appsmith if you want to hide the table and show people the three things they need. Fly.io has a template for NocoDB too.

## Appsmith Cloud or self-hosting

The company behind Appsmith runs a hosted version. Its free plan has a limit on users, and the paid plans charge for each one and add audit logs, custom roles and workflows ([pricing](https://www.appsmith.com/pricing)). Take it if your data is already reachable from the internet and you'd rather not run a server.

Self-hosting makes sense when the tools touch production. The connection stays on your network, you don't open your database to another company, and the Community edition has no limit on users or apps. The price of that is a server with a fair amount of memory, because Appsmith brings its own databases along. This template sizes the server for a small team and sets it up.

## Hosting Appsmith on Fly.io

Appsmith's official Docker image holds everything it needs: the editor, the server, and the databases that keep your apps and settings. The template runs it on one VM that stays on, which Fly.io calls a Machine, with one Volume for all of its data.

You type your email before the launch. Appsmith then lets only that address create an account, so a stranger who finds the URL can't get in first. After that, you decide who joins, with an invite or a one-time link.

## Why run Appsmith on Fly.io

- **Next to your database.** Appsmith can reach Managed Postgres and other apps in your Fly.io organization over the private network, so an admin panel for production needs no public database port.
- **One Volume holds it all.** Your apps, users and saved connections live on it. It's encrypted at rest, and Fly.io takes a snapshot of it every day.
- **Connection passwords stay on your side.** Appsmith encrypts the credentials you save, runs the queries on the server and never sends the password to the browser.
- **An address people can remember.** HTTPS comes with the launch, and your own domain is one command away.
- **No price per seat.** You pay for the Machine and its Volume. If the team outgrows them, add memory instead of buying seats.

## After you deploy

1. Open the sign-up page and create your account with the email you gave.
2. Add a datasource, such as your PostgreSQL database.
3. Generate a page from a table, then change it until it fits.
4. Press Deploy in the editor, then invite the people who asked for it.

The deploy notes below cover invites, email, memory, backups and updates.

## Questions

### Is Appsmith free?

The Community edition is open source under the Apache 2.0 license, for work too, with no charge for each person. The paid editions add things like audit logs, custom roles and SAML sign-in. On Fly.io you pay for the server it runs on.

### How much does it cost to self-host Appsmith?

{cost} The price covers one Machine and a Volume. Appsmith needs more memory than most tools here, because its databases run inside it, but there is no charge for each person or app.

### What are the alternatives to Appsmith?

Retool, for the most complete hosted product. Budibase, for forms with a database built in. NocoDB, for a spreadsheet view of your data. ToolJet is another open source builder with a similar editor.

### Which databases does Appsmith connect to?

PostgreSQL, MySQL, MongoDB, Microsoft SQL Server, Oracle, Redis, Snowflake, Redshift, DynamoDB, Elasticsearch, Google Sheets, Amazon S3, and any REST or GraphQL API. You can use several in one app, for example orders from PostgreSQL and tickets from an API.

### Do I need to know how to code?

You need to be comfortable with a query. Appsmith builds the page and the first version from a table, and SQL and small pieces of JavaScript do the rest. If nobody on the team writes SQL, start with NocoDB.

### Can I keep Appsmith apps in Git?

Yes. Connect an app to a repository on GitHub, GitLab or any Git server, then use branches and commits as you do for code. The Community edition has a limit on private repositories.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change one setting so that invites use the new address. The deploy notes have the steps. A name like tools.example.com is easy to put in a chat message.

## Deploy Appsmith on Fly.io

Choose Deploy, type your email and pick the region where your database lives. Fly.io creates the Machine, the Volume and the HTTPS address. Then build the screen that saves you the next "can you just run a query for me?".

## Links

- [Appsmith website](https://www.appsmith.com)
- [Appsmith source on GitHub](https://github.com/appsmithorg/appsmith)
- [Appsmith documentation](https://docs.appsmith.com)
- [Appsmith's example apps](https://www.appsmith.com/templates)
- [Appsmith plans and pricing](https://www.appsmith.com/pricing)
- [Volumes on Fly.io](https://docs.fly.io/volumes)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
