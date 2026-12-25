Test your APIs in the browser, and share the requests with your whole team without paying for each person. [Hoppscotch](https://hoppscotch.com) is an open source API client, and a popular alternative to Postman. You type an address, press Send and read the response. When it works, you save it in a collection that the rest of the team can open. Developers choose it because it runs in a browser tab and has no charge per user when they host it themselves.

This template runs Hoppscotch on Fly.io with its own Postgres database, an HTTPS address and the keys it needs made for you. You can send your first request a few minutes after you choose Deploy.

## What you can do with Hoppscotch

- **Try an endpoint in seconds.** Pick a method, paste an address or a `curl` command, and see the status, headers and formatted body.
- **Keep one set of requests for the team.** Put the collections for each service in a team workspace, so a new developer finds working examples on the first day.
- **Switch between local, staging and production.** Save the address and tokens as environments, and send the same request to each one.
- **Check responses automatically.** Write small tests in JavaScript, such as "the status is 200 and the list isn't empty", and run a whole collection at once.
- **Work with more than REST.** Browse a GraphQL schema, or watch messages on WebSocket, Server-Sent Events, Socket.IO and MQTT.
- **Run the same tests in CI.** Hoppscotch's command line tool runs a collection in your pipeline and fails the build when a check fails.

## Hoppscotch compared with other tools

API clients differ most in where your requests live and in what a team pays for them.

### Hoppscotch vs Postman

Postman is the big name, with API design, monitoring, documentation and a large public library in one product. Your work syncs to Postman's cloud, and its team plans charge for each user. Hoppscotch covers what most developers open every day, which is to send, save, test and share requests, on a server that belongs to you. It can import your Postman collections. Pick Postman if you need its design and monitoring tools. Pick Hoppscotch if you want a lighter client, with no price per person.

### Hoppscotch vs Insomnia

Insomnia, from Kong, is a desktop app with strong support for GraphQL and gRPC, and a choice of local, Git or cloud storage. Hoppscotch opens in a browser, so a teammate needs only a link. Pick Insomnia if you want a desktop app or test gRPC services. Pick Hoppscotch if you want something that a whole team can open with nothing to install.

### Hoppscotch vs Bruno

Bruno is an open source desktop app that keeps requests as plain files in your Git repository, with no server at all. Changes go through pull requests, like code. Hoppscotch keeps them in a shared workspace that updates while people work. Pick Bruno if your requests belong beside your code. Pick Hoppscotch if testers, support staff or partners need them too.

## Hoppscotch Cloud or self-hosting

The makers run a hosted version at hoppscotch.io. It is free for personal work, and its paid plans charge for each user and add team workspaces and support. See the [pricing page](https://hoppscotch.com/pricing).

The self-hosted Community Edition has team workspaces and an admin dashboard, with no limit on users. Single sign-on with SAML or OpenID Connect, audit logs and finer access rules are in the paid Enterprise Edition. Self-hosting leaves you a server, a database, a migration at each update and the sign-in settings. This template does the first three for you, and Hoppscotch's own setup page asks for the last.

## Hosting Hoppscotch on Fly.io

This template runs Hoppscotch's official image on one VM that stays on, which Fly.io calls a Machine. Accounts, workspaces and collections go in a Managed Postgres database that Fly.io runs and backs up. The app, the admin dashboard and the API share one HTTPS address, and each deploy updates the database before the new version starts.

Hoppscotch has no passwords. People sign in with a link sent by email, or with GitHub, Google or Microsoft, so you need the details of an email service or an OAuth app. The setup page asks for them the first time you open it.

## Why run Hoppscotch on Fly.io

- **Your tokens and request history stay on your side.** Saved requests often hold keys and customer data. Here they are in your own database, which is encrypted at rest, and the app's keys are encrypted in a vault.
- **One price for the whole team.** Add the contractor, the tester and the support team. The bill follows the server, not the number of people.
- **A database that someone else looks after.** Managed Postgres has automatic backups and moves to a standby if its server fails.
- **Close to your team.** Pick the region where most of you work, and shared workspaces update without a long trip.
- **Updates without a manual step.** Change the version and deploy. The template runs Hoppscotch's own database migration first.

## After you deploy

1. Open the setup page at once and add your email service or OAuth app.
2. Sign in. The first person who signs in becomes the admin.
3. Invite your team from the admin dashboard.
4. Import your Postman, Insomnia or OpenAPI files into a workspace.
5. Add Hoppscotch's browser extension or its Agent app, so you can call APIs that a browser tab can't reach.

The deploy notes below cover sign-in settings, updates and backups.

## Questions

### Is Hoppscotch free?

Yes. The Community Edition is open source under the MIT license, with no limit on users, workspaces or requests. You pay for the server and the database. The Enterprise Edition needs a paid license.

### How much does it cost to self-host Hoppscotch?

{cost} The software costs nothing, so the cost is one Machine and a small Managed Postgres database, and it doesn't change when you add people.

### What are the open source alternatives to Postman?

Hoppscotch, for a client in the browser that a team shares. Bruno, for requests saved as files in Git. Insomnia's core is open source too, and it is a desktop app.

### Can I import my Postman collections?

Yes. Export them from Postman as a file and import that file. Hoppscotch also reads Insomnia exports, OpenAPI files, HAR files and `curl` commands.

### Do I need an account to use Hoppscotch?

No. Anyone who opens the address can send requests, and their work stays in their own browser. An account saves it on the server, syncs it between devices and opens the team's workspaces.

### Why do some requests fail with a CORS error?

Browsers block a web page from reading many other sites. Hoppscotch's browser extension and its small Agent app send the request from your computer instead, which also lets you reach `localhost`. There is a desktop app too.

### Can I sign in without an email service?

Yes, with an OAuth app from GitHub, Google or Microsoft. All three are free to make, and the setup page shows the callback address to use. There is no sign-in with a password.

### Is it safe to put API keys in Hoppscotch?

Traffic uses HTTPS, and the database is private and encrypted at rest. With email sign-in on, anyone who has the address can make an account, but people see a shared workspace only after you invite them. Mark tokens as secret in an environment, and Hoppscotch keeps their values in your browser only.

## Deploy Hoppscotch on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the keys and the HTTPS address. A few minutes later you set up sign-in, invite the team and send the first request from an API client that belongs to you.

## Links

- [Hoppscotch website](https://hoppscotch.com)
- [Hoppscotch docs](https://docs.hoppscotch.io)
- [Hoppscotch source on GitHub](https://github.com/hoppscotch/hoppscotch)
- [Hoppscotch pricing](https://hoppscotch.com/pricing)
- [Browser extension, Agent and proxy](https://docs.hoppscotch.io/documentation/features/interceptor)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
