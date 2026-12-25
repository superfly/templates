Put the whole team's work on one board, without counting heads. [Planka](https://planka.app) is a kanban board that you host yourself, a self-hosted alternative to Trello that will feel familiar in the first minute. You make a project, add lists, and drag cards across as work gets done. Everyone who has the board open sees the card move. Teams choose it because it looks good, because there is no cap on boards and no fee for each person, and because their files stay on infrastructure they control.

This template gives you Planka on Fly.io with its database, its file storage and an HTTPS address already connected. A few minutes after you choose Deploy, you're dragging your first card.

## What you can do with Planka

- **Run the Monday meeting from the board.** Open it on the big screen, drag cards as people talk, and everyone's own copy keeps up without a reload.
- **Keep the job in the card.** Write the brief in Markdown, attach the signed quote, tick off the task list and argue in the comments, so nobody digs through email.
- **See what's late.** Due dates, labels and members show on the front of a card, and a filter narrows the board to yours.
- **Know how long it took.** Start the stopwatch on a card when you begin and stop it when you finish. At invoice time, the hours are there.
- **Add the field your trade needs.** Put an order number, a budget or a street address on every card with custom fields.
- **Hear about it where you already are.** Send a board's updates to Slack, Telegram, Discord or email, or to your own code with a webhook.

## Planka compared with other tools

### Planka vs Trello

Trello is the board everyone knows, with good phone apps, hundreds of add-ons called Power-Ups, and automation built in. Its free plan has a limit on boards and on people in a workspace, and past that you pay for each person. Planka gives you the same lists and cards with no such limits, but no add-on store, and the free edition is made for a larger screen. Pick Trello if your team lives on its phones or depends on Power-Ups. Pick Planka if you work at a desk and don't want the bill to grow with every hire.

### Planka vs Kanboard

Kanboard is the plain one. It has work in progress limits, swimlanes and rules that move tasks for you, and it runs on a server that costs very little. It looks like the tool it is, dense and plain. Pick Kanboard if you want strict kanban at the lowest cost. Pick Planka if you want a board that people enjoy opening, with room on each card for pictures, comments and files. Fly.io has a template for each.

### Planka vs Vikunja

Vikunja starts from the to-do list and shows the same tasks as a list, a table, a Gantt chart or a board, with reminders and repeating tasks. Planka is a board first, with richer cards. Pick Vikunja for personal tasks and household lists. Pick Planka for a team that thinks in columns. There's a Fly.io template for Vikunja too.

## Planka Pro or self-hosting

The company behind Planka sells Planka Pro, hosted in Germany or on your own server, priced per user ([pricing](https://planka.app/pricing)). Pro adds a layout for phones and tablets, calendar and timeline views, recurring cards, card templates, guest roles, single sign-on and support from the developers.

This template runs the free Community edition. It has the boards, live updates, attachments, comments, custom fields, stopwatch, notifications, two-factor sign-in and API, with no limit on users. If a small team works from laptops, that covers the day. Hosting it yourself usually means a server, PostgreSQL, a place for uploads, HTTPS and a secret key. Here, the launch makes all of them.

## Hosting Planka on Fly.io

The template runs Planka from its official Docker image on one VM that stays on, which Fly.io calls a Machine. Boards and cards go into a Postgres database on Fly.io's Managed Postgres, and avatars, attachments and board backgrounds go into a private Tigris bucket. The Machine itself holds nothing you'd miss, so there is no disk to size or fill up.

You type one thing, the admin's email. The launch generates the admin password and the key that signs every session, and sets the app's public address so live updates work at once. There is no sign-up page for strangers to find. You create each person's account.

## Why run Planka on Fly.io

- **Attachments can't fill the disk.** Files go to object storage that grows with you, so the week everyone uploads site photos is just another week.
- **Live boards need an open line.** Planka keeps a connection open to every browser. The Machine stays on and Fly.io's proxy passes those connections straight through.
- **Your work stays private.** The database is encrypted at rest and reached over your organization's private network, the bucket is private, and Planka checks who is asking before it hands over a file.
- **Backups happen without you.** Managed Postgres backs up your boards every day.
- **Nothing to pay for a new face.** Add the intern, the night shift and the bookkeeper. The cost follows the servers and not the number of people.

## After you deploy

1. Save the password that the launch shows you, and sign in with your email or as `admin`.
2. Accept the terms that Planka shows each person once.
3. Create a project and a board, and add lists such as To do, Doing and Done.
4. Add your teammates under Administration, then put them on the board.

The deploy notes below cover email, notifications, updates, backups and changing the admin password.

## Questions

### Is Planka free?

The Community edition is free to host for personal use and inside your own organization, companies included. Its license doesn't let you sell Planka as a service to others or share it between businesses, which takes a commercial license. It is source-available under the Planka Community License, not a classic open source one.

### How much does it cost to self-host Planka?

{cost} The price covers one small Machine and a Managed Postgres database, whatever the size of your team. Files in the bucket cost nothing until you store more than Tigris's free allowance.

### What are the alternatives to Planka?

Trello, if you want a hosted service with phone apps. Kanboard, for a lighter board with work in progress limits. Vikunja, for to-do lists with a board view. Wekan is an open source board you can host yourself.

### Can I import my Trello boards into Planka?

Yes. Export a board from Trello as JSON, then choose Import when you create a board in Planka. Lists, cards, labels and comments come across. Download important attachments first, because they stay with Trello.

### Does Planka work on a phone?

You can open a board in a phone's browser to check a card, but the free edition is made for a larger screen. The layout for phones and tablets is part of Planka Pro.

### Can clients or freelancers join a board?

Not on the free license, when it's paid work between you and people outside your organization. That takes a commercial license from the makers of Planka. Inside your organization, give each person an account and add them to a board as an editor or a viewer. They see only the boards they're on.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, and change Planka's address as the deploy notes show. Live updates need that address to match.

## Deploy Planka on Fly.io

Choose Deploy, type your email, and Fly.io creates the Machine, the database, the bucket and the HTTPS address. Sign in, make a board, and move the first card to Done before lunch.

## Links

- [Planka website](https://planka.app)
- [Planka source on GitHub](https://github.com/plankanban/planka)
- [Planka documentation](https://docs.planka.cloud/docs/welcome/)
- [Planka Community License](https://github.com/plankanban/planka/blob/master/LICENSE.md)
- [Planka plans and pricing](https://planka.app/pricing)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
- [Tigris object storage](https://docs.fly.io/tigris)
