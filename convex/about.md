Give the app you're building, or the one your AI agent is building, a backend that is live from the first line. [Convex](https://www.convex.dev) is a reactive backend that you can run yourself: a database, server functions in TypeScript, scheduled jobs, search and file storage in one place. When data changes, every screen that shows it updates by itself, with no polling, no cache to clear and no WebSocket code to write.

This template runs your own Convex on Fly.io, with its dashboard, on a server that stays on. Your app connects to it with the same `convex` package and the same commands as on Convex Cloud.

## What you can do with Convex

- **Ship live features on day one.** Chat, shared boards, dashboards and multiplayer cursors are ordinary queries here. Convex sends each change to everyone who is looking.
- **Let an AI agent write the whole app.** The schema, the queries and the API are TypeScript files in your project, so tools such as Claude Code and Cursor can read them, change them and get type errors back when something is wrong.
- **Run work later.** Send a reminder in three days, retry a payment, or clean up every night, with a line of code and no queue to set up.
- **Take webhooks and serve an API.** HTTP actions give Stripe, GitHub or a phone app an address to call.
- **Search your data.** Full-text search and vector search are built in, so an assistant can find the right document without a second database.
- **Store files.** Uploads go straight to your server, and you get an address back for each one.

## Convex compared with other tools

### Convex vs Supabase

Supabase is Postgres with an API, sign-in and storage around it. You write SQL and access rules, and any Postgres tool works with it. In Convex you write TypeScript functions, and live updates and transactions come with every one of them. Pick Supabase if your team thinks in SQL. Pick Convex if you'd rather stay in one language, or if the app must feel live. Convex is also lighter to host yourself: two containers, not about a dozen.

### Convex vs Firebase

Firebase made live data popular, and its phone tools are excellent. It is a Google service, so there is no copy to run on your own server. Convex keeps a query live even when it reads several tables, you write it in TypeScript, and you can run the whole thing yourself.

### Convex vs PocketBase

PocketBase is one small program with a database, sign-in and an admin page. It is hard to beat for a tiny project, and it sends live updates for records too. Convex is made for apps with more logic: typed functions, jobs, queries over several tables that stay live, and tests in the same language as your frontend.

### Convex vs your own API on Postgres

You can build all of this with Postgres, an API server, a queue, a cache and a WebSocket service. Many teams do, and they own every part. Convex replaces those five with one server, and an agent has one pattern to learn. If you have a SQL database already and want an API and an admin app on top of it, look at Directus. Fly.io has a template for it too.

## Convex Cloud or self-hosting

[Convex Cloud](https://www.convex.dev/pricing) is the hosted service. It has a free plan, scales for you, and adds log streaming, daily backups and support on paid plans. It is the quickest way to start, and a good home for an app that grows fast.

Self-hosting gives you the features of the free plan with no meter on function calls, storage or developers. The data sits on your own server in the region you pick, and you can look at the code. You look after backups and updates. You can change your mind later, because one command exports everything and another imports it on the other side.

## Hosting Convex on Fly.io

The template starts one Machine with the official backend and the official dashboard on it, and a disk that grows as you need it. The backend gets an HTTPS address for your app, a second one for webhooks, and a third for the dashboard. The launch also generates the secret that signs your admin keys, so no two servers share one.

Your website can live anywhere: on Fly.io beside its backend, on Vercel or Netlify, or on your laptop while you build.

## Why run Convex on Fly.io

- **Live connections stay open.** The Machine doesn't go to sleep, so open screens keep their updates and scheduled jobs run on time.
- **Close to your users.** Pick the region they live in, and every click feels quicker.
- **One price.** A busy day of function calls costs the same as a quiet one. You pay for the server, the disk and the traffic out.
- **A new backend for each project.** Launch one for production, another for tests, and delete the second when you're done.
- **Room to grow.** Change one line to get more memory when the app takes off.

## After you deploy

1. Run the command that prints your admin key, and keep the key in a password manager. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Open the dashboard and paste it. Tables, functions, files, logs and variables are all there.
3. Put the server's address and the key in your app's `.env.local` file.
4. Run `npx convex dev`. Your functions are live, and they update each time you save.

The deploy notes below cover backups, updates, webhooks and your own domain.

## Questions

### Is Convex free?

Yes, to run yourself. You can read, change and use all of the backend's code, for commercial apps too. The license is the Functional Source License: don't sell it as a rival to Convex. Each version becomes Apache 2.0 after two years.

### How much does it cost to self-host Convex?

{cost} The price covers the Machine and its disk. There is no charge for each function call, developer or project. The disk grows with your data.

### Does self-hosted Convex work with Next.js, React and React Native?

Yes. The client libraries are the same as for Convex Cloud: React, Next.js, React Native, Vue, Svelte, plain JavaScript, Python and more. You only change the address.

### Can I move from Convex Cloud, or back?

Yes. `npx convex export` gives you a file with your tables and uploads, and `npx convex import` loads it into the other one. Your functions are in your project already, so you deploy them again.

### Is my backend safe on a public address?

The dashboard and the admin API need the admin key, and nobody can deploy code or read tables without it. Your public functions are open to the internet, as on Convex Cloud, so check who is signed in inside each one that matters. Convex works with sign-in services such as Clerk and Auth0, or with its own Convex Auth.

### Do I need Postgres?

No. Convex keeps its data in SQLite on the server's disk, which is what its guide recommends to begin with. It can use Postgres or MySQL for a bigger setup.

### Can I use my own domain?

Yes. Add the domain in Fly.io, point your DNS to it, and change three settings. The deploy notes have them.

### What are the alternatives to Convex?

Supabase and Appwrite, for a wide set of backend services. PocketBase, for the smallest one. Firebase, for a hosted one from Google. Hasura, for a live GraphQL API on a database you already have.

## Deploy Convex on Fly.io

Choose Deploy, pick a name and the region nearest your users, and copy the admin key. Then point your project at it, open two browser windows side by side, and watch them change together.

## Links

- [Convex website](https://www.convex.dev)
- [Convex source code](https://github.com/convex/convex-backend)
- [Convex documentation](https://docs.convex.dev)
- [Self-hosting guide](https://docs.convex.dev/self-hosting)
- [Convex pricing](https://www.convex.dev/pricing)
- [Custom domains on Fly.io](https://fly.io/docs/networking/custom-domain/)
