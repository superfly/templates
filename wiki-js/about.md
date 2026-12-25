Give your team one place where the answer is written down, without paying for every person who reads it. [Wiki.js](https://js.wiki) is a free, open source wiki that you host yourself: a self-hosted alternative to Confluence, and to Notion when what you need is documentation. Developers write in Markdown, everyone else uses a visual editor, and all of it lands in the same searchable wiki. Teams pick it for its detailed permissions, its choice of editors, and because sign-in through your company's own accounts is part of the free version.

This template runs Wiki.js on Fly.io with its own Postgres database and an HTTPS address, private from the first minute, so you can write the first page before the next meeting starts.

## What you can do with Wiki.js

- **Answer a question once.** Write down how to request a laptop, and send the link the next time somebody asks. Full-text search finds the page by any word in it.
- **Let everyone write their own way.** An engineer types Markdown with a live preview. The office manager uses the visual editor. Both pages look the same to a reader.
- **Decide who sees what.** Open the handbook to the whole company, keep the salary pages for HR, and let contractors read one project. Rules can follow groups and page paths.
- **Check changes before they go live.** Readers can propose an edit to a runbook, and a reviewer approves or declines it.
- **Draw it where you explain it.** Put a Mermaid or PlantUML diagram, a formula or highlighted code in the page itself, so the picture is updated with the text.
- **Keep a copy in Git.** Sync the pages with a repository, and your documentation has the same history and backups as your code.

## Wiki.js compared with other tools

Teams usually come to Wiki.js from a paid workspace, or choose between it and one of the other self-hosted wikis.

### Wiki.js vs Confluence

Confluence is Atlassian's team workspace, and its close tie to Jira is the best reason to use it. It is sold for each user, so a wiki that the whole company only reads still costs more with every hire. Wiki.js has no user count at all. Pick Confluence if your work runs on Jira tickets. Pick Wiki.js if you want documentation with fine-grained permissions on a server of your own.

### Wiki.js vs Notion

Notion mixes documents, databases and project tracking in one hosted workspace, and it is pleasant to write in. Wiki.js is built as a wiki, with paths, navigation, page history and rules for who can edit. Pick Notion if you want to run projects in it too. Pick Wiki.js if you want documentation that stays organized and can be exported.

### Wiki.js vs Outline

Outline is a team wiki that you can also host yourself, with a cleaner interface and fewer settings. It has no passwords, so a team needs passkeys, a sign-in provider or email links. Wiki.js has its own accounts with passwords, more editors and many more controls. Pick Outline if you want people writing together in minutes with little to configure. Pick Wiki.js if you need detailed permissions, reviews or Git. Fly.io has a template for each.

### Wiki.js vs BookStack

BookStack sorts everything into shelves, books, chapters and pages, which people who have never used a wiki understand at once. Wiki.js uses free paths and folders, and adds diagrams, Git sync and per-path rules. Pick BookStack for a simple handbook. Pick Wiki.js for technical documentation, or a wiki with many teams in it.

## Hosting Wiki.js on Fly.io

The template runs Wiki.js from its official image on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. Everything is in Postgres: the launch creates a database on Fly.io's Managed Postgres and connects Wiki.js to it over your private network. You type the admin's email, and the launch generates a password and shows it to you once, so there is no setup page that a stranger could reach first. The app has an HTTPS address right away.

## Why run Wiki.js on Fly.io

- **The whole wiki is in a managed database.** Pages, their history and accounts are in Managed Postgres, which is encrypted at rest and backed up every day, so the Machine can be replaced without losing a word.
- **Private before you invite anyone.** The admin account exists from the first start, and visitors who aren't signed in see only the sign-in page.
- **Live editing keeps its connection.** Wiki.js uses WebSockets when people edit together, and Fly.io passes them through with nothing to set up.
- **Put it near the readers.** Choose the region closest to your team, and the wiki and its database both run there.
- **Passwords stay out of files.** The database address and the admin password are encrypted in a vault and reach Wiki.js only when it starts.

## After you deploy

1. Save the admin password from the deploy's first step, then sign in with your email.
2. Create the homepage, and choose the editor you like.
3. Make a group for your team, set what it can read and write, and add the first people.
4. Connect your company's sign-in, such as Google or Microsoft Entra ID, if you use one.

The deploy notes below cover the proxy setting to turn on, updates, backups and your own domain.

## Questions

### Is Wiki.js free?

Yes. Wiki.js is open source under the AGPL-3.0, with no paid edition and no charge for each user. Single sign-on is part of it. On Fly.io you pay for the Machine and the database.

### How much does it cost to self-host Wiki.js?

{cost} That pays for the server and its Postgres database. The number of readers and writers doesn't change it, which is where a wiki for a large team saves the most.

### What are the alternatives to Wiki.js?

Confluence, if your team already works in Jira. Notion, if you want projects and documents together. Outline or BookStack, if you want a self-hosted wiki with less to configure.

### Is Wiki.js hard to set up?

Not with this template. It needs a recent Postgres and an admin account, and the launch prepares both. You sign in and start on the homepage.

### Can I make some pages public?

Yes. A new wiki is closed to visitors who aren't signed in. Change the rule for the Guests group to open the whole wiki, or only the pages under one path, such as your product documentation.

### Can I sign in with Google, Microsoft or LDAP?

Yes. Wiki.js supports Google, GitHub, Microsoft Entra ID, LDAP, SAML and OpenID Connect, next to its own accounts. An admin adds each one in the Administration Area.

### Can I move from Wiki.js 2 to this version?

Yes, with the makers' own export and import tool, not by pointing this version at the old database. Update the old wiki to the latest 2.x release, export a package from its Utilities page, and import that package on the Utilities page of the new wiki. The [upgrade guide](https://docs.js.wiki/setup/upgrade) lists what to set again by hand, such as mail, storage and sign-in settings.

### Is my data safe?

The pages are in Managed Postgres, encrypted at rest and backed up every day, and the wiki is closed to the public until you open it. For a copy that doesn't depend on any host, turn on Git sync.

## Deploy Wiki.js on Fly.io

Choose Deploy, type the admin's email, and pick a name and a region. Fly.io creates the server, the database and the HTTPS address. A few minutes later you sign in and write the page that everyone keeps asking for.

## Links

- [Wiki.js website](https://js.wiki)
- [Wiki.js documentation](https://docs.js.wiki)
- [Wiki.js on GitHub](https://github.com/requarks/wiki)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
