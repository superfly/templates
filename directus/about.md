Give editors a clean admin app and developers a ready API, from one database. Directus is a self-hosted headless CMS and back office, and an alternative to Contentful and Strapi. You describe your content in the browser, such as posts, products or events, and Directus makes the forms for the people who write it and a REST and GraphQL API for the sites and apps that show it. Your content stays in ordinary database tables, not in a format that locks you in.

This template runs Directus on Fly.io, always on, with an admin account, a disk for content and uploads, and an HTTPS address.

## What you can do with Directus

- **Feed a website built with any framework.** Next.js, Astro, Nuxt or a mobile app reads the same content from the API.
- **Let editors work without a developer.** They write, upload pictures and publish in an admin app that shows only the fields they need.
- **Serve the right image size.** Upload one large picture and ask for a smaller one through its URL.
- **Build a back office in a day.** Orders, members or stock get lists, filters and forms without a line of front-end code.
- **Automate the routine.** A flow can call a webhook when an item changes, or tell the team that a draft is ready.
- **Work on content with AI.** Turn on the MCP server, and Anthropic's Claude or OpenAI's ChatGPT can edit items with the rights you give it.

## Directus compared with other tools

### Directus vs Contentful

Contentful is a hosted headless CMS for companies, with a worldwide delivery network, localization and support. Its plans limit content, users and traffic. With Directus the content is in your own database, on a server small enough to fit in Fly.io's Free plan, and you can read it with SQL as well as the API. Pick Contentful for a large brand with a budget. Pick Directus if you want to own the content.

### Directus vs Strapi

Strapi is the other well-known self-hosted headless CMS. Its Community edition is MIT licensed, and developers shape it in JavaScript or TypeScript files. Directus is shaped in the browser, and it works well for data that isn't only web content. Pick Strapi if your team wants to extend the CMS in code and needs the MIT license. Pick Directus if you want to model data in the browser and get an admin app at once.

### Directus vs WordPress

WordPress builds the whole site, with themes and plugins for everything. Directus gives you only the content part, and you build the front end yourself. Pick WordPress for a site that one person runs without code. Pick Directus when developers build the front end.

### Directus vs NocoDB

NocoDB is an Airtable-style workspace for a team that wants tables and kanban boards. Directus is stronger when content goes out to a website, with images, relations and an API. Fly.io has a template for each.

## Directus Cloud or self-hosting

Directus Cloud is the hosted version, with backups, updates and support, in plans by seats and collections. It is a good choice if nobody on the team wants to look after a server. See the [Directus pricing page](https://directus.com/pricing).

Self-hosting costs only the server. Without a license key, Directus runs its free Core tier, which has limits on admin users, collections and flows. Individuals and small organizations can get a free key that removes them, the [Open Innovation Grant](https://directus.com/docs/licensing/open-innovation-grant). The work of self-hosting, a server with a database, storage and HTTPS, is what this template takes away.

## Hosting Directus on Fly.io

The template runs Directus from its official image on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the uploads. The launch creates your admin account, generates the secret that signs sessions, and tells Directus its HTTPS address, so links work from the first minute. There is no separate database to order and nothing else to configure.

## Why run Directus on Fly.io

- **Your site never waits for its content.** The Machine stays on, so the API answers when a visitor comes or a build starts.
- **Close to your front end.** Put Directus in the same region as your site on Fly.io, and pages that load content on the server stay quick.
- **Links that work from the start.** Directus already knows its public HTTPS address, so image links and sign-ins need no repair.
- **Content and images in one place.** Both are on a Volume that is encrypted at rest, with a snapshot every day that Fly.io keeps for 5 days.

## After you deploy

1. Sign in at `/admin` with the email and password from the deploy.
2. In Settings, Data Model, create your first collection, such as "posts".
3. Add an item, then open its API address in the browser.
4. Create a read-only token for your website.

The deploy notes below cover updates, backups, email and permissions.

## Questions

### Is Directus free?

You can host the Core tier for free, inside limits on admin users, collections and flows. A free license key without those limits is there for individuals and for small organizations under a revenue and staff limit. Larger companies that need more buy a license.

### Is Directus open source?

The source is public on GitHub, under the Monospace Sustainable Core License. You can use and change it, but not offer it to others in competition with its maker. Each version becomes GPL-3.0 after four years.

### How much does it cost to self-host Directus?

On the free tiers the cost is one small Machine and a Volume. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Directus?

Contentful, for a hosted CMS with support. Strapi, for a CMS that you extend in code. WordPress, for a complete site. NocoDB, for team tables and forms.

### Can I use Directus with Next.js or Astro?

Yes. Both can fetch from the REST or GraphQL API, and Directus has a JavaScript SDK. Give the site a token that can only read what is public.

### Can strangers read my content?

Not until you allow it. The public role starts with every permission off, so you choose what the world can see.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and set Directus's public address to the new one.

## Deploy Directus on Fly.io

Choose Deploy, enter your email, and pick a name and a region. Fly.io creates the Machine, the Volume, the admin account and the HTTPS address, and a few minutes later your first collection has an admin page and an API.

## Links

- [Directus website](https://directus.com/)
- [Directus source on GitHub](https://github.com/directus/directus)
- [Directus self-hosting docs](https://directus.com/docs/self-hosting/overview)
- [Directus pricing](https://directus.com/pricing)
- [Directus licensing](https://directus.com/docs/licensing/overview)
- [Fly.io's Free plan](https://docs.fly.io/about/free-plan)
