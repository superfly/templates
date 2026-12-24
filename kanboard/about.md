See what your team is working on, and stop it from starting ten things at once. Kanboard is a free, open source kanban board that you host yourself, and a simple self-hosted alternative to Trello. Each project is a board with columns, and each task is a card that moves across it. It's plain, quick and made for getting work finished, with limits on work in progress, swimlanes and rules that move tasks for you.

This template runs Kanboard on Fly.io with a disk for its data and an HTTPS address, ready for your first board a few minutes after you choose Deploy.

## What you can do with Kanboard

- **Limit work in progress.** Set a maximum for a column, and it changes color when there's too much in it.
- **Split a busy board.** Give each client, release or person a swimlane of their own.
- **Break big tasks down.** Add subtasks with time estimates, comments, files and due dates.
- **Let the board do the chores.** A rule can close a task when it reaches Done, or assign it to someone when it moves.
- **Find anything with a short search.** Type `assignee:me due:tomorrow`, and save the searches you use most.
- **See how work flows.** Charts show how long tasks take and where they get stuck.

## Kanboard compared with other tools

### Kanboard vs Trello

Trello is friendly and polished, with phone apps and hundreds of add-ons called Power-Ups. Its free plan has a limit on collaborators and boards, and going past it is a price per person. Kanboard has no limit on people, projects or tasks, and work in progress limits and swimlanes are built in. Pick Trello if you want a good-looking app with nothing to run. Pick Kanboard if you want real kanban on a server small enough to fit in Fly.io's Free plan.

### Kanboard vs Jira

Jira can model almost any process, with sprints, roadmaps, permissions and reports, and large software companies depend on it. Small teams often spend more time on the tool than on the task. Kanboard takes ten minutes to learn. Pick Jira if you have several teams and strict processes. Pick Kanboard if you want one board that everyone keeps up to date.

### Kanboard vs Vikunja

Vikunja is a newer open source app that starts from the to-do list and adds kanban, table and Gantt views, with reminders and a polished design. Kanboard starts from the board and stays there, with stronger rules and limits. Its author keeps it healthy with small fixes and isn't adding big features. Pick Vikunja for personal lists and shared projects. Pick Kanboard for a steady board that won't change under you. Fly.io has a template for both.

## Hosting Kanboard on Fly.io

Kanboard is a small PHP app that keeps its SQLite database and attached files in one folder. This template runs it on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. There's no web server to configure, no database to install and no certificate to renew. It suits one person or a small team.

## Why run Kanboard on Fly.io

- **A quiet board costs only its storage.** At night and on weekends the Machine stops, and a stopped Machine isn't billed for CPU or memory. The next visit starts it again.
- **Open it from anywhere.** The board has a public HTTPS address, so people at home and at a client's office see the same tasks.
- **Small on purpose.** Kanboard is light enough to run well on a very small Machine.
- **The whole board is backed up.** Tasks and files are on one Volume, encrypted at rest. Fly.io takes a snapshot every day and keeps it for 5 days.

## After you deploy

1. Right away, sign in as `admin` with the password `admin`, and change it under My profile > Change password. Until you do, anyone who finds the address is an admin.
2. Turn on two-factor sign-in on the same page.
3. Create a project. You get a board with four columns, which you can rename.
4. Add your teammates under Users management, and add the first tasks together.

The deploy notes below cover email, the daily job, updates, backups and a lost password.

## Questions

### Is Kanboard free?

Yes. It's open source under the MIT license, with no paid edition and no limits. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host Kanboard?

One very small Machine and a Volume, and the Machine stops when nobody uses it. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Kanboard?

Trello or Jira, if you want a hosted service. Vikunja, if you want to-do lists as well as boards.

### Is Kanboard still maintained?

Yes, in maintenance mode. It gets fixes and security updates, and its author accepts small improvements. Big new features aren't planned, which suits people who want a tool that stays the same.

### Is there a phone app?

There's no official one. The board works in a phone's browser.

### Can it email people about their tasks?

Yes, after you connect a mail server. Each person then chooses their notifications. For daily reminders of overdue tasks, keep the Machine on, as the deploy notes show.

### Can I add plugins?

Not in this template. Kanboard keeps plugins outside the disk that lasts, so a restart removes them. Everything on this page works without one.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change Application URL under Settings > Application settings, so links in emails use it.

## Deploy Kanboard on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you change the password, name your columns and move the first card.

## Links

- [Kanboard website](https://kanboard.org)
- [Kanboard source on GitHub](https://github.com/kanboard/kanboard)
- [Kanboard's daily job](https://docs.kanboard.org/v1/admin/cronjob/)
- [Kanboard email settings](https://docs.kanboard.org/v1/admin/email/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
