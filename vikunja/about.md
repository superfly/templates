Keep every list, plan and project in one place that belongs to you. Vikunja is a free, open source to-do app that you host yourself, and a self-hosted alternative to Todoist, Trello and Microsoft To Do. Use it for tonight's shopping, a kitchen renovation or your team's next release. See the same tasks as a list, a kanban board, a table or a Gantt chart. There's no limit on projects, tasks or people.

This template runs Vikunja on Fly.io with a disk for its data and an HTTPS address, ready for your first task a few minutes after you choose Deploy.

## What you can do with Vikunja

- **Add a task as fast as you can type.** `Pay rent tomorrow *bills !4` becomes a task with its due date, label and priority set.
- **Look at work your way.** Switch a project between list, board, table and Gantt chart without moving anything.
- **Share with the right people.** Share a project with a person, a team or a public link, and choose who can change it.
- **Get reminded on time.** Set reminders and repeating tasks, for the bins on Tuesday or the report each month.
- **Plan work that depends on other work.** Link the tasks that block each other, and assign each one to somebody.
- **Bring your lists along.** Import from Todoist, Trello, Microsoft To Do, TickTick or a CSV file.

## Vikunja compared with other tools

### Vikunja vs Todoist

Todoist is quick and polished, with excellent phone apps and links to many other services. Its free plan allows a few personal projects, and more projects need a subscription. Vikunja has the same quick typing of dates and labels, with boards and Gantt charts too, and no limit on projects, on a server small enough to fit in Fly.io's Free plan. Pick Todoist if the phone app matters most. Pick Vikunja if you want room to grow and your lists on your own server.

### Vikunja vs Trello

Trello is made around the board, and its add-ons bring calendars, forms and more. Its free plan has a limit on boards and collaborators. In Vikunja, the board is one of four views, so the same tasks can also be a plain list or a timeline. Pick Trello if your team loves boards and Power-Ups. Pick Vikunja if some people think in lists and others in boards.

### Vikunja vs Microsoft To Do

Microsoft To Do is free and simple, and it works well with Outlook. It keeps to lists, with no board and no timeline. Pick it for a personal list if you use Outlook all day. Pick Vikunja when a list grows into a project, or when you want to leave Microsoft's cloud.

### Vikunja vs Kanboard

Kanboard is an open source board for small teams, with limits on work in progress and rules that move tasks. Vikunja is wider: personal lists, reminders, sharing and several views. Pick Kanboard for strict kanban. Pick Vikunja for everything else on your plate. Fly.io has a template for both.

## Vikunja Cloud or self-hosting

Vikunja Cloud is run by Vikunja's founder, in Europe, with plans for one person, a family or an organization. There's nothing to maintain, and a subscription helps pay for the project. The [pricing page](https://vikunja.io/pricing) has the plans and a free trial.

Self-hosting has no price per person, so a household, a club or a whole team shares one small server, and your tasks stay on your own disk. If you're one person who never wants to think about a server, Cloud is a fair deal. If you have several people, or like to own your data, run your own.

## Hosting Vikunja on Fly.io

Vikunja is one program with a SQLite database and a folder for attachments. It needs an address that its share links can use, and a secret that keeps people signed in. This template sets both. It runs Vikunja on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the files. Sign-up is closed from the start, so nobody finds your server and makes an account.

## Why run Vikunja on Fly.io

- **Reminders are on time.** Vikunja checks for them every minute while it runs, and the Machine stays on.
- **The same lists everywhere.** Your phone, your laptop and your partner's tablet open one HTTPS address, with no open port at home.
- **Closed to strangers.** You make each account yourself with one command.
- **Your plans are private.** Tasks and attachments are on your own Volume, encrypted at rest, with a snapshot every day that Fly.io keeps for 5 days.

## After you deploy

1. Create your account with the command that the deploy shows. Your email and a generated password are already in it.
2. Open the app and sign in.
3. Make a project, type your first task with a date in it, and switch to the board view.
4. Run the same command with another name, email and password for each person you want to add, then share the project with them.

The deploy notes below cover email, updates, backups and lost passwords.

## Questions

### Is Vikunja free?

Yes. It's open source under the AGPL-3.0 license, and a server of your own has no limit on users. A paid Pro license adds an admin panel, time tracking, audit logs and user invites.

### How much does it cost to self-host Vikunja?

One very small Machine and a Volume, for one person or many. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Vikunja?

Todoist, Trello and Microsoft To Do, if you want a hosted app. Kanboard, if you want an open source board and nothing more.

### How do I move from Todoist or Trello?

Vikunja imports from both. Each needs a free API key from the old service, added to your server's settings first, and Vikunja's guide shows how. TickTick and CSV files need no key.

### Is there a phone app?

The web app works well on a phone, and you can add it to the home screen. It can also sync with Apple Reminders and some Android task apps over CalDAV, which Vikunja calls an early version.

### Can people sign up on their own?

Not at first. You can open sign-up with one setting, and the deploy notes show which one.

### Do reminders work without email?

Yes. They appear in Vikunja's notifications, and a webhook can pass them to another service. To get them by email, connect a mail server.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set the new address in the settings file, as the deploy notes show, so share links use it.

## Deploy Vikunja on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you type your first task, on a server that's yours.

## Links

- [Vikunja website](https://vikunja.io)
- [Vikunja source on GitHub](https://github.com/go-vikunja/vikunja)
- [Import from other services](https://vikunja.io/docs/migration-from-third-party-services/)
- [Use Vikunja with a calendar app](https://vikunja.io/docs/caldav/)
- [What to back up](https://vikunja.io/docs/what-to-backup/)
- [Volume snapshots](https://docs.fly.io/volumes/snapshots)
