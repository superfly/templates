See where your coding time goes, and keep the record to yourself. Wakapi is a free, open source coding time tracker that you host yourself, and a self-hosted alternative to WakaTime. It works with WakaTime's own editor plugins, so it tracks you in VS Code, JetBrains IDEs, Vim and dozens of other editors without a timer to start. You get charts by project, language, editor and computer, and your full history, for as long as you code.

This template runs Wakapi on Fly.io with a disk for its data and an HTTPS address. A few minutes after you choose Deploy, your editor sends its first minutes.

## What you can do with Wakapi

- **Know what took your week.** See the hours by project, language and day, without filling in a timesheet.
- **Bill a client with real numbers.** Look up how long you worked on their project last month.
- **Track every computer in one place.** Your laptop and your desktop report to the same account.
- **Show your work.** Put a badge with your coding time in a GitHub README, once you make that data public.
- **Bring your past with you.** Import your history from WakaTime, or send your activity to both while you decide.
- **Build on your data.** A REST API and a Prometheus export feed your own scripts and Grafana dashboards.

## Wakapi compared with other tools

### Wakapi vs WakaTime

WakaTime made this kind of tracking popular. It's a hosted service with more reports, goals, integrations and insights on how you use AI tools. Its free plan shows one week of history, and the full history needs a paid plan. Wakapi uses the same plugins and keeps everything, on a server small enough to fit in Fly.io's Free plan. Pick WakaTime for its extra reports and nothing to run. Pick Wakapi if you want your whole history and don't want to send it to a company.

### Wakapi vs ActivityWatch

ActivityWatch is open source too, and it records everything on a computer: apps, browser tabs and time away. The data stays on that machine, and there's no account. Wakapi looks only at code, and brings all your computers together in one web page. Pick ActivityWatch to understand your whole day at one desk. Pick Wakapi to understand your coding, wherever you do it.

### Wakapi vs a manual timer

Tools such as Toggl or Clockify are good for meetings and invoices, if you remember to press start. Wakapi needs no button. It counts the time you're in the editor and sorts it by project for you. Many people use both: a timer for calls, and Wakapi for code.

## wakapi.dev or self-hosting

The author of Wakapi also runs [wakapi.dev](https://wakapi.dev), a free hosted server that anyone can join. It's the quickest way to see if you like it: make an account and put its key in your editor.

A server of your own is better when the details matter. Project names, file names and branch names can say a lot about a client or a job. On your own server, only you can see them, you choose how long they're kept, and you decide who else gets an account. You can try wakapi.dev today and point your editor at your own server later, by changing two lines in one file.

## Hosting Wakapi on Fly.io

Wakapi is one Go program with a SQLite database. Your editors send it small messages all day, so it should always be reachable, over HTTPS, from every place you work. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database. The deploy sets the address and makes the secrets that protect your password and keep you signed in.

## Why run Wakapi on Fly.io

- **It's up whenever you code.** The Machine stays on, so your activity arrives from the office, the train or home.
- **No open port on your home network.** Your laptop reaches the same HTTPS address everywhere.
- **Your work history stays private.** It's on your own Volume, encrypted at rest, with a snapshot every day that Fly.io keeps for 5 days.
- **Very little to look after.** It's one small program and one disk, with no database server beside it.

## After you deploy

1. Open the app and create your account right away. The first account is the admin, and until you make it, anyone who opens the address can.
2. Close sign-up with the command that the deploy shows, so the server is yours.
3. Install the WakaTime plugin in your editor. Point it at your server with the two lines in the deploy notes, using the key from Wakapi's settings.
4. Write some code, then open the dashboard and see it arrive.

The deploy notes below cover the plugin's settings, updates, backups and email reports.

## Questions

### Is Wakapi free?

Yes. It's open source under the MIT license, with no paid edition. On Fly.io you pay only for the server and its disk.

### How much does it cost to self-host Wakapi?

One small Machine and a Volume. This page shows the monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Wakapi?

WakaTime, if you want a hosted service with more reports. ActivityWatch, if you want to track everything on one computer.

### Which editors does it work with?

Any editor with a WakaTime plugin. That includes VS Code, Cursor, the JetBrains IDEs, Vim, Neovim, Emacs, Sublime Text and Xcode.

### Does it send my code?

No. The plugin sends details such as the file path, project, branch, language and time. WakaTime says that its plugins never send what's inside your files, and a setting hides the file names too.

### Can my team use it?

Yes. Invite people with a link that works once, and each person gets their own account and charts.

### What happens when I work offline?

The plugin saves your activity and sends it when you're back. Wakapi accepts activity up to a week old, and the deploy notes show how to raise that before a longer trip.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set the new address in the settings file, as the deploy notes show.

## Deploy Wakapi on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later your editor is counting, and the history is yours.

## Links

- [Wakapi website](https://wakapi.dev)
- [Wakapi source on GitHub](https://github.com/muety/wakapi)
- [Download script for your activity](https://github.com/muety/wakapi/blob/master/scripts/download_heartbeats.py)
- [WakaTime plugins](https://wakatime.com/plugins)
- [What WakaTime plugins send](https://wakatime.com/faq)
- [Volume snapshots](https://docs.fly.io/volumes/snapshots)
