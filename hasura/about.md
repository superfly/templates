Point it at a Postgres database, and a GraphQL API is ready before you write a resolver. [Hasura](https://hasura.io) reads your tables and their relations, and serves queries, changes and live updates on them, with rules for who may see which row and which column. It is open source, it is one of the most popular GraphQL projects on GitHub, and it takes weeks of backend plumbing off a new product.

This template runs Hasura GraphQL Engine on Fly.io with its own Managed Postgres database, a generated admin secret and an HTTPS address, so your first query can run a few minutes after you choose Deploy.

## What you can do with Hasura

- **Build an app without a CRUD backend.** Create a table in the console, and your web or phone app can list, filter, sort, add and change its rows.
- **Show changes as they happen.** Subscribe to a query, and an order board, a chat or a dashboard updates by itself.
- **Give each user only their rows.** Write the rule once, such as "the owner's ID is the user's ID", and every query follows it.
- **Join tables in one request.** Ask for customers with their orders and the products in them, in the shape your screen needs.
- **Turn a saved query into a REST address.** Partners and scripts that don't speak GraphQL get plain JSON.
- **Call your code when data changes.** A new row can trigger a webhook that sends an email or starts a job, and a schedule can do the same each night.

## Hasura compared with other tools

### Hasura vs Supabase

Supabase is a whole backend: Postgres with sign-in, file storage, functions and an API made from your tables, with permissions written as Postgres policies. Hasura is the API layer only, and goes further there, with a console for permissions, event triggers and remote GraphQL services joined into one API. Pick Supabase if you want sign-in and storage from the same place. Pick Hasura if GraphQL is the point and you already have a way to sign people in.

### Hasura vs PostGraphile

PostGraphile also makes a GraphQL API from Postgres. It is a Node.js library, its rules live in the database as Postgres policies, and you extend it with plugins in code. Hasura is a finished server with a console in the browser. Pick PostGraphile if your team likes to keep the logic in SQL and JavaScript. Pick Hasura if you want to set up tables, roles and triggers with a mouse.

### Hasura vs Apollo Server

With Apollo Server you write the schema and the resolvers yourself, so the API can do anything, and each new field is work. Hasura makes the common part from the tables. Many teams use both: Hasura joins your own GraphQL service to the same API as a remote schema. Pick Apollo Server if most of your API is custom logic. Pick Hasura if most of it reads and writes data.

### Hasura vs Directus

Directus is a headless CMS: it gives editors an admin app with forms, and developers an API. Hasura has no app for editors. Pick Directus if people will type the content. Pick Hasura if your own software will. Fly.io has a template for each.

## Hasura DDN or self-hosting

Hasura DDN is the company's hosted product. It is built on the newer version 3, runs worldwide and is priced by the models in your API. It suits a large company that joins many databases. See the [Hasura pricing page](https://hasura.io/pricing).

Self-hosting runs version 2, the one most tutorials and existing projects use, with no price for each model or request. The work of self-hosting, a server with a database, a secret and HTTPS, is what this template takes away.

## Hosting Hasura on Fly.io

The template runs Hasura's official open source image on one VM that stays on, which Fly.io calls a Machine. The launch creates a database on Fly.io's Managed Postgres, connects Hasura to it over your private network, and generates the admin secret that locks the console and the API. It shows you the secret once. Error details for developers and usage reports are turned off.

## Why run Hasura on Fly.io

- **Locked from the first second.** Hasura on its own starts with no secret at all. Here nobody can read a row or open the console without it.
- **The database isn't on the internet.** Hasura reaches Postgres over a private network, and only the API has a public address.
- **Live queries stay connected.** The Machine stays on, and Fly.io passes WebSockets through with nothing to set up.
- **Close to your users and your app.** Pick a region near them, and Hasura and its database run there together.
- **Backed up every day.** Your tables and your API's setup are in the same managed database, so one backup holds both.

## After you deploy

1. Save the admin secret that the launch shows you.
2. Open the console and create a table under Data.
3. Run your first query under API.
4. Add a role with permissions for your app's users.
5. Connect your sign-in with a JWT, so the admin secret never leaves the server.

The deploy notes below cover permissions, database connections, updates and backups.

## Questions

### Is Hasura free and open source?

Yes. The core of Hasura GraphQL Engine v2 is under the Apache License 2.0, and this template uses the image with only the open source parts. Caching, rate limits and some monitoring are in the paid Enterprise Edition.

### How much does it cost to self-host Hasura?

{cost} The price covers the Machine and the Postgres database. There is no charge for each request, table or developer.

### Can I use Hasura with a database I already have?

Yes. Add it in the console under Data with its connection address, and choose the tables to track. Hasura doesn't change them. The database must accept connections from your Fly.io app.

### Is Hasura v2 still maintained?

Yes. Hasura publishes fixes and security updates for version 2 many times a year, the free edition included. The [release list](https://github.com/hasura/graphql-engine/releases) shows the latest one.

### How do I sign users in?

Use the sign-in service you like, such as Auth0, Clerk or your own code, and let it issue a JWT with the user's ID and role. Hasura checks the token and applies that role's rules to every request.

### Does Hasura work with React, Next.js and Flutter?

Yes, and with anything else that can send a web request. Use a GraphQL client such as Apollo Client or urql, or call the REST addresses.

### Can I write my own business logic?

Yes. Write it in any language as a small web service, and add it to the same API as an Action. For work after a change, use an event trigger.

### What are the alternatives to Hasura?

Supabase, if you want sign-in and file storage from the same place. PostGraphile, for rules and logic in SQL. Apollo Server, if most of your API is custom code. Directus, if people will type the content.

## Deploy Hasura on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts Hasura with its database, its admin secret and an HTTPS address. Open the console, make a table, and query it.

## Links

- [Hasura website](https://hasura.io)
- [Hasura v2 documentation](https://hasura.io/docs/2.0/index/)
- [Hasura on GitHub](https://github.com/hasura/graphql-engine)
- [Managed Postgres on Fly.io](https://docs.fly.io/mpg/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
