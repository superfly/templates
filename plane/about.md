Plan sprints, track bugs and write the specs in one place, with no bill that grows each time someone joins. [Plane](https://plane.so) is an open source project management app and one of the most popular self-hosted alternatives to Jira, Linear and Asana. Teams pick it because boards, sprints and docs are in one app, the free edition has no limit on people or projects, and the backlog lives on a server they control.

Host Plane on Fly.io and skip the hard part. It needs a database, a job queue, a cache, file storage and HTTPS before the first person can sign in. This template sets up all of them, so you start with a project and not with a stack.

## What you can do with Plane

- **Run sprints without the ceremony.** Put two weeks of work in a cycle, and the burn-down chart shows by Wednesday whether Friday is realistic.
- **See the same work your way.** An engineer drags cards on a board, a manager opens the timeline, and support sorts a spreadsheet. It's one set of work items in five layouts.
- **Ship big things in pieces.** Group everything for "New checkout" in a module with its own lead, dates and progress, even when the work spans several sprints.
- **Write next to the work.** Draft the spec in a page, edit it together live, and keep it in the same project as the work.
- **Sort requests before they hit the backlog.** Bugs and ideas land in Intake, where someone accepts, declines or snoozes each one.
- **Show your roadmap.** Publish a project's board at a public link, so customers can follow along without an account.
- **Connect your own tools.** A REST API and webhooks let a deploy script close a work item, or n8n post new bugs to your chat.

## Plane compared with other tools

Most project tools charge for each person each month, so the contractor who checks one board costs as much as your lead engineer. Plane's Community edition has no such charge.

### Plane vs Jira

Jira bends to nearly any process, and its marketplace has an add-on for each need. That is also why it often needs an admin. Atlassian no longer sells Data Center, the version that you host yourself, to new customers. Pick Jira if you depend on complex approvals or marketplace apps. Pick Plane if you want boards, sprints and docs that a new teammate understands on day one, on your own server.

### Plane vs Linear

Linear is fast, polished and full of keyboard shortcuts, and its GitHub and Slack links are excellent. It is a hosted service only, and its free plan stops at a set number of issues. Pick Linear if your whole team writes software and nobody minds the hosted service. Pick Plane if marketing, support and clients share the tool, or if your data must stay with you.

### Plane vs OpenProject

OpenProject is another open source tool you can host, with a longer history. It is strong at classic planning: Gantt charts with dependencies, time tracking and budgets. Pick OpenProject if you run projects with fixed phases and cost reports. Pick Plane if you work in sprints and want a cleaner, quicker interface.

### Plane vs Trello

Trello is the simplest board there is, and a small team can start in a minute. It gets crowded once you need sprints, estimates or a view across projects. Pick Trello for one simple board. Pick Plane when the board has outgrown itself.

## Plane Cloud or self-hosting

Plane's own cloud service has a free plan for a small team and paid plans that are billed for each person. Paid plans add importers for Jira and Linear, GitHub and Slack sync, time tracking, dashboards and a wiki for the whole workspace. The Community edition that you host has work items, cycles, modules, views, pages, intake, estimates and analytics, with no limit on people. Plane's [pricing page](https://plane.so/pricing) compares the plans.

Pick the cloud if you need those extras or want no server at all. Pick self-hosting if you want every colleague, client and contractor in the tool at one flat price.

## Hosting Plane on Fly.io

This template runs Plane on one VM that stays on, which Fly.io calls a Machine. The website, the API, live editing and the background worker run in Plane's official image. The job queue, RabbitMQ, and a small cache run beside it, and nothing outside the Machine can reach them. The queue has a disk of its own, a Volume, so waiting jobs are kept through a restart. The launch also creates a Managed Postgres database for your projects and a Tigris bucket for attachments, generates the secret keys and gives the app an HTTPS address.

## Why run Plane on Fly.io

- **Five services, one launch.** Plane is known as a heavy app to host. Here you choose a name and a region, and the database, queue, cache and storage are already connected.
- **Invite everyone.** The price is for the server and the database, so the twentieth person costs the same as the second.
- **A database that keeps up.** Every click in Plane reads from Postgres. Managed Postgres has its own CPU and memory, apart from the app, and makes a backup every day.
- **Your roadmap stays private.** Postgres and the disk are encrypted at rest, the keys sit in an encrypted vault, and people join only when you invite them.
- **Room for every screenshot.** Attachments go to Tigris storage, so a bug report with a video never fills a disk.

## After you deploy

1. Open the admin page from the first step and create your admin account. Do this right away.
2. Sign in to Plane, name your workspace and create your first project. Turn on cycles, modules and intake there.
3. Invite your team in the workspace settings, and copy each invitation link into a chat or an email.
4. Add your mail server in the admin page, so invitations and notifications reach people by themselves.

The deploy notes below cover mail, limits, updates, backups and your own domain.

## Questions

### Is Plane free?

The Community edition is free and open source under the AGPL-3.0 license, with no limit on people, projects or work items. Plane also sells a Commercial edition and a cloud service with more features.

### How much does it cost to self-host Plane?

{cost} The price covers the app, its queue and cache, and the Postgres database, for as many people as you invite.

### Is Plane a good alternative to Jira?

For boards, sprints, backlogs, releases and team docs, yes, and people need far less training. It has fewer automations, no marketplace and simpler permissions. If your process depends on those, stay with Jira.

### Can I import my projects from Jira or Linear?

Not with the Community edition. Plane's importers are in its cloud and its Commercial edition. With the free edition, start fresh with current work, or create work items through the API with a small script.

### What are the alternatives to Plane?

Linear and Jira are the hosted tools most teams weigh it against. To host your own, OpenProject suits classic project plans, and Vikunja is a lighter app for tasks and lists. Fly.io has a template for Vikunja.

### Can clients or contractors use my Plane?

Yes. Invite them as guests, and they see only the projects you add them to. For people who only want to follow progress, publish a project and send the link.

### Does Plane work with AI assistants?

Yes. Plane has an open source MCP server, so an assistant such as Anthropic's Claude can find, create and update work items with an API key from your Plane.

### Is my data safe?

Your projects are in a Postgres database that only your apps can reach, encrypted at rest and backed up daily. Files are in a private bucket, and Plane makes a short-lived link for each one. Sign-up is by invitation only until you change that.

## Deploy Plane on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the app, its database, its queue, file storage and an HTTPS address. The first start takes a few minutes while Plane builds its database. Then you create the admin account, name your workspace and plan the first sprint.

## Links

- [Plane website](https://plane.so)
- [Plane source on GitHub](https://github.com/makeplane/plane)
- [Plane documentation](https://docs.plane.so)
- [Self-hosting guide](https://developers.plane.so/self-hosting/overview)
- [Plane pricing and editions](https://plane.so/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris storage on Fly.io](https://docs.fly.io/tigris)
