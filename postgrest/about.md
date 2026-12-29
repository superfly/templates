Write a table, and you have an API. [PostgREST](https://postgrest.org) reads your Postgres database and serves it as a REST API: each table and view gets an address, with filters, sorting, paging and JSON that nests related rows, and there is no backend code to write or keep up to date. It is free, open source, and the same server that Supabase puts in front of its customers' databases. People pick it as a lighter alternative to Hasura, as a self-hosted alternative to the Supabase API, or because they are tired of writing the same four endpoints for every table.

This template gives you PostgREST and its own Postgres on Fly.io, with the roles, the passwords and the signing key already made, so your first endpoint is one `create table` away.

## What you can do with PostgREST

- **Ship a frontend without a backend.** Your React, Vue or mobile app reads and writes over HTTPS, straight from the browser. Adding a feature means adding a column.
- **Ask for exactly what the page needs.** Choose columns, filter, sort and pull in related tables in one request, all in the address. No new endpoint for each new screen.
- **Put business logic in one place.** Write a function in SQL and call it over HTTP. A transfer between two accounts either happens in full or not at all.
- **Let each user see only their own rows.** Turn on row-level security for a table and write the rule once. Postgres then checks every request, so a mistake in the frontend can't show someone else's data.
- **Give scripts and AI agents a database they can't break.** Grant one role read access to three tables, sign a token for it, and that is all the agent can touch.
- **Publish open data.** Put a data set online that anyone can query, with an API description in the OpenAPI format that is always up to date.

## PostgREST compared with other tools

### PostgREST vs Hasura

Hasura builds a GraphQL API on your database, with a web console, live subscriptions and its own system for permissions. PostgREST speaks plain REST, has no console, and leaves permissions to Postgres. Pick Hasura if your frontend uses GraphQL or needs live updates. Pick PostgREST if you want something small that works with `curl` and keeps its rules in the database. Fly.io has a template for each.

### PostgREST vs Supabase

Supabase is a full platform around Postgres, with sign-in, file storage, live updates and a dashboard, and its data API is PostgREST. Pick Supabase if you want all of that from one place. Pick PostgREST alone if you have your own sign-in, or you only need the API, and you want fewer parts to run.

### PostgREST vs Directus

Directus gives a database a polished admin app, where people without SQL edit content, and adds an API to it. PostgREST is only the API. Pick Directus when an editor or a client needs a screen to work in. Pick PostgREST when the reader is always a program. Directus is a Fly.io template too.

### PostgREST vs writing your own API

An API in Express, Django or Rails can do anything: send mail, call other services, follow rules that don't fit in SQL. It also needs code, tests and care for every table. Many teams use both, with PostgREST for the plain reading and writing and a small service for the rest.

## Hosting PostgREST on Fly.io

PostgREST is one small program, and most of the work happens in Postgres. This template runs both on one VM that stays on, which Fly.io calls a Machine, so a query never crosses a network. The database is on a disk of its own, a Volume. The launch makes the passwords and the key that signs tokens and keeps them as Fly.io secrets.

The first start sets up the roles that PostgREST's own tutorial has you make by hand: one for visitors, one for signed-in users, and one for PostgREST itself. Nothing is public until you grant it.

## Why run PostgREST on Fly.io

- **The API sits next to its data.** PostgREST and Postgres share a Machine, so answers don't wait on a trip to a database somewhere else.
- **It starts closed.** A new table or function is closed to the internet until you open it with one line of SQL.
- **Changes show up at once.** Add a column and the API has it, with no restart and no deploy. The template sets up the trigger that does this.
- **Your other apps can use the same database.** They reach it by name over your organization's private network, with a password, and the internet can't.
- **HTTPS from the first minute.** The app gets an address and a certificate, and you can add your own domain with one command.

## After you deploy

1. Open the database with the command that the deploy shows you. It needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Paste the example table, then open `/todos` in your browser. That is a live API.
3. Read the signing key and keep it on a server. Sign tokens there for the people who may change data.
4. Replace the example with your own tables.

The deploy notes below cover tokens, database tools, updates, backups and your own domain.

## Questions

### Is PostgREST free?

Yes. PostgREST is open source under the MIT license, and Postgres is free too. On Fly.io you pay for the Machine and the disk.

### How much does it cost to self-host PostgREST?

{cost} The price doesn't change with the number of tables, users or requests. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to PostgREST?

Hasura, if you want GraphQL or live updates. Supabase, if you want sign-in and file storage with the same API. Directus, if people need a screen to edit the data. PostGraphile, if you want GraphQL with the rules kept in the database.

### Is it safe to put a database API on the internet?

Yes, when the grants are right, because Postgres itself says no to everything else. A visitor starts with no rights at all here. Open one table at a time, and turn on row-level security for every table that holds people's data.

### Does PostgREST work with Supabase client libraries?

Yes, for data. Supabase's `postgrest-js` library is made for PostgREST servers and works with any of them. Sign-in, storage and live updates are separate Supabase services, which this template doesn't run.

### How do users sign in?

A small piece of code on your server does that part. After it knows who someone is, it signs a short-lived JSON Web Token with the key, and the browser sends it with each request. The key never goes into the web page, because anyone who has it can sign in as anyone. Sign-in services that make JSON Web Tokens can work as well, once you give PostgREST their public key.

### Can I use a database I already have?

You can copy it in. Dump it with `pg_dump`, restore it here, and put the tables or views you want to publish in the `api` schema. Your other tables stay private in their own schema.

### Can PostgREST handle a lot of traffic?

For most projects, the database is the limit, not PostgREST. Start with this size, add the indexes your filters need, and give the Machine more memory when the data outgrows it.

## Deploy PostgREST on Fly.io

Choose Deploy, pick a name and a region close to your users, and Fly.io starts PostgREST with its database and an HTTPS address. Open the database, make a table, and your API is live.

## Links

- [PostgREST website](https://postgrest.org)
- [PostgREST tutorial](https://docs.postgrest.org/en/v18/tutorials/tut0.html)
- [PostgREST on GitHub](https://github.com/PostgREST/postgrest)
- [Row-level security in Postgres](https://www.postgresql.org/docs/18/ddl-rowsecurity.html)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
