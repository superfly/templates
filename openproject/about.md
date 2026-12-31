A project plan is only useful when the whole team works in it. [OpenProject](https://www.openproject.org) puts Gantt charts, boards, tasks, wikis, meetings and time tracking in one place, on a server that you control. It is free, open source, and one of the best-known self-hosted alternatives to Microsoft Project and Jira.

The timing is good. Microsoft closed [Project Online](https://learn.microsoft.com/planner/prepare-for-project-online-retirement) in September 2026, and Atlassian [stopped selling self-hosted Jira](https://www.atlassian.com/licensing/data-center-end-of-life) to new customers that March. This template runs OpenProject on Fly.io with its own Postgres database, a generated admin password and an HTTPS address, so you can plan your next project there today.

## What you can do with OpenProject

- **Plan on a Gantt chart.** Drag tasks on a timeline, link them, and see what moves when one of them is late.
- **Run sprints and Kanban boards.** Keep a backlog, plan a sprint, and move cards from "New" to "Done".
- **Follow every task to the end.** Each work package has an owner, dates, files, comments and a full history.
- **Track time and budgets.** Log hours on a task, set hourly rates, and compare the cost with the plan.
- **Prepare meetings that lead to work.** Share an agenda, write the minutes, and link each point to its task.
- **Keep the knowledge next to the project.** Use a wiki, documents and a forum for each project, with rights for each role.

## OpenProject compared with other tools

### OpenProject vs Microsoft Project

Microsoft Project is the classic for planners, with deep scheduling and resource leveling. Its desktop app runs on Windows, and the rest of the team sees the plan only when somebody shares it. Its online version has closed. OpenProject runs in any browser, and everyone updates their own tasks. Pick Microsoft Project if one expert planner builds complex schedules. Pick OpenProject if the team should live in the plan.

### OpenProject vs Jira

Jira is the standard for software teams, with a huge marketplace of add-ons. It is priced per user, and new customers can only get it in Atlassian's cloud. OpenProject covers sprints and bugs too, and adds Gantt charts, budgets and meetings for classic projects. Pick Jira if your developers depend on its add-ons. Pick OpenProject if you want your own server, or if not every team writes software.

### OpenProject vs Asana and monday.com

Asana and monday.com are colorful, easy and hosted for you. Most people understand them in an hour. Their prices grow with each person, and your plans stay on their servers. OpenProject takes longer to learn and does more for long projects with budgets. Pick Asana or monday.com for light team work. Pick OpenProject for projects with phases, deadlines and money.

### OpenProject vs Vikunja

Vikunja is a small, quick to-do app with lists, boards and a simple Gantt view. It needs very little server. OpenProject is a full project management suite for teams with roles, budgets and reports. Pick Vikunja for yourself or a small group. Pick OpenProject for a company. Fly.io has a template for each.

## OpenProject Cloud or self-hosting

The company behind OpenProject also hosts it, with support, backups and updates done for you. Those plans are priced per user and have a minimum number of users. They also hold extras such as single sign-on, custom themes and a team planner. See the [OpenProject pricing page](https://www.openproject.org/pricing/).

The Community edition is the free one, with no limit on users, and it is what this template runs. You keep the projects, the files and the backups. You can add a license for the paid extras later, on the same server.

## Hosting OpenProject on Fly.io

The template runs OpenProject's official image on one VM that stays on, which Fly.io calls a Machine. The web app, the background jobs, the live editing of documents and a Postgres database all run there. Projects, accounts and uploaded files are on one disk of their own, a Volume. The launch prepares the database and generates the passwords.

## Why run OpenProject on Fly.io

- **No admin/admin.** OpenProject's own quick start begins with that password. Here it is generated, and OpenProject asks you to change it at the first sign-in.
- **A database with its own password.** The quick start runs Postgres inside the app with a fixed login. Here it runs beside the app, from OpenProject's own Postgres image, and you can update each one alone.
- **A snapshot every day.** Fly.io copies the disk with your projects and files each day and keeps the copies for a few days.
- **Close to your team.** Pick one of many regions, and keep your project data in the part of the world you choose.
- **HTTPS with no work.** The address, the certificate and your own domain are handled for you.
- **One price for everyone.** Invite the whole company, the customers and the suppliers. The bill follows the server, not the number of people.

## After you deploy

1. Copy the admin password that the launch shows.
2. Sign in as `admin` and choose a new password.
3. Look around in the demo project, then make your own.
4. Connect a mail server, so that people get invitations and reminders.
5. Invite the team and give each person a role.

The deploy notes below cover email, updates, backups and the size of the server.

## Questions

### Is OpenProject free?

Yes. The Community edition is open source under the GPL version 3, with no limit on users or projects. Single sign-on and some other extras need a paid license.

### How much does it cost to self-host OpenProject?

{cost} The price covers the Machine and the disk that holds the database and the files. It stays the same when you invite more people, until they need a larger Machine.

### Does OpenProject have Gantt charts?

Yes, in the free edition. You can plan tasks, phases and milestones on a timeline, link them, and show several projects in one chart.

### Can it replace Microsoft Project?

For most teams, yes: it has schedules, dependencies, milestones, budgets and reports in the browser. A planner who depends on Microsoft Project's resource leveling should try it with a real plan first.

### Can I use it for Scrum and Kanban?

Yes. It has backlogs, sprints and boards, and one project can use them next to a Gantt chart.

### Can customers or suppliers join?

Yes. Invite them to one project with a role that shows only what they need. They don't see your other projects.

### Does it work on a phone?

Yes, in the browser. There is also an [app for iPhone and Android](https://www.openproject.org/docs/mobile-app-guide/) that connects to your own server.

### What are the alternatives to OpenProject?

Jira, for software teams that need its add-ons. Asana or monday.com, for light planning with no server. Vikunja, for personal lists. Microsoft Project, for expert planners on Windows.

## Deploy OpenProject on Fly.io

Choose Deploy, pick a name and a region close to your team, and Fly.io starts OpenProject with its database, a disk and an HTTPS address. Sign in, change the password, and put your next deadline on the chart.

## Links

- [OpenProject website](https://www.openproject.org)
- [User guide](https://www.openproject.org/docs/user-guide/)
- [System admin guide](https://www.openproject.org/docs/system-admin-guide/)
- [OpenProject on GitHub](https://github.com/opf/openproject)
- [Volumes on Fly.io](https://docs.fly.io/volumes/overview)
