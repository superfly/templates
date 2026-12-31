Plan your team's work on boards that everyone understands in a minute, without paying for each person. [Kan](https://kan.bn) is an open source kanban app and an alternative to Trello, with the same boards, lists and cards that you drag from "To do" to "Done". It has a clean, modern look and few settings to learn. Teams choose it when Trello's limits or its price per user start to get in the way.

This template runs Kan on Fly.io with its own Postgres database and private storage for files. You need no email service and no OAuth app: open the page, create an account and start your first board a few minutes after you choose Deploy.

## What you can do with Kan

- **See who does what.** Each card has people, a due date, labels and a checklist, and the board shows the state of the whole project.
- **Talk where the work is.** Comments and attached files stay on the card, and an activity log shows who changed what and when.
- **Move over from Trello.** Kan can import your boards with their lists, cards, labels, comments and checklists.
- **Start each project from a pattern.** Save a good board as a template, and the next client or release begins with the right lists.
- **Show a board to the world.** Make one board public as a roadmap, and keep the rest for members.
- **Let other tools join in.** Kan has an API and webhooks, and an MCP server lets an AI agent such as Anthropic's Claude create and move cards.

## Kan compared with other tools

Most teams that look at Kan know Trello already, and want something as simple that they can run themselves.

### Kan vs Trello

Trello, from Atlassian, is where most people first met a kanban board. It has phone apps, automation and a long list of add-ons called Power-Ups. Its free plan limits how many people and boards a workspace can have, and paid plans charge for each user. Kan has the parts that a small team uses every day, with no limit on people or boards when you host it. Pick Trello if you depend on its phone apps, automation or Power-Ups. Pick Kan if you want simple boards, your data on your own server, and one price for everyone.

### Kan vs Planka

Planka is another self-hosted take on Trello, with a longer history. Both are quick to learn, and boards in both update live. Kan has an MCP server for AI agents and a public page for a board, and it uses the AGPL license, while Planka has a source-available license of its own. Pick Planka if you like its look and its notification options. Pick Kan if an OSI-approved license matters to you, or you want to connect an AI agent. Fly.io has a template for each.

### Kan vs Wekan

Wekan has been an open source kanban board for many years, and it has a setting for almost everything, such as swimlanes, rules and card limits. That depth comes with a busier screen and more to learn. Pick Wekan if you need swimlanes and detailed rules. Pick Kan if you want a board that new people understand without a tour.

### Kan vs Jira

Jira, also from Atlassian, plans software work with sprints, workflows, reports and roles. It can do nearly anything, once someone has set it up. Kan has lists and cards. Pick Jira if you need reports and strict workflows. Pick Kan if your team spends more time on the tool than on the work.

## Kan Cloud or self-hosting

The makers run a hosted version at kan.bn. It is free for one person, and a team pays for each member. See the [pricing page](https://kan.bn/pricing).

Self-hosted Kan has no plans and no limits, and invite links and team members are included. What it takes is a server, a database, a place for files and the updates. This template sets up the first three. For an update, you change one line and deploy, and Kan updates its own database when it starts.

## Hosting Kan on Fly.io

This template runs Kan's official image on one VM that stays on, which Fly.io calls a Machine. Boards, cards and accounts go in a Managed Postgres database that Fly.io runs and backs up. Attached files and profile pictures go in a private bucket on Tigris, an object storage service that works with Fly.io, and Kan gives each viewer a link that expires. The Machine itself holds no data, so you can replace it at any time.

## Why run Kan on Fly.io

- **The whole team for one price.** Add the client, the intern and the designer. The bill follows the server and not the number of people.
- **Working in minutes, with no mail setup.** People sign up with a password and join with an invite link, so you can start before you choose an email service.
- **Your plans stay private.** The database and the files are encrypted at rest, and Kan's keys are encrypted in a vault.
- **A database with a standby.** Managed Postgres makes automatic backups and moves to a second server if the first one fails.
- **Close to your team.** Pick the region where most of you work, and boards open without a long trip.

## After you deploy

1. Create your account and name your workspace.
2. Make a board, or start from one of Kan's templates.
3. Create an invite link, send it to your team, and add people to their boards.
4. Close sign-up when everyone is in.

The deploy notes below cover email, sign-in with Google or GitHub, the Trello import, updates and backups.

## Questions

### Is Kan free?

Yes. Kan is open source under the AGPL-3.0 license, and the self-hosted version has no limit on users, boards or cards. You pay for the server, the database and the storage. The hosted version at kan.bn has a free plan for one person.

### How much does it cost to self-host Kan?

{cost} The software costs nothing, so the cost is one Machine, a small Managed Postgres database and the files you store. It doesn't change when you invite more people.

### What are the open source alternatives to Trello?

Kan, for simple boards with a modern look. Planka is close to it, Wekan has more settings, and Vikunja mixes boards with to-do lists.

### Can I import my Trello boards into Kan?

Yes. Kan brings over boards, lists, cards, labels, comments and checklists, and it leaves out attachments, members and archived cards. On your own server, you first make a free Trello API key, which the deploy notes explain.

### Do I need an email service?

No. People sign up with a password, and you invite them with a link. Add an email service later for password resets and for email when someone mentions you.

### Can people outside my team see my boards?

Only the boards you make public. Everyone else needs an account and an invitation to your workspace. After your team has joined, you can close sign-up, so nobody else can make an account.

### Does Kan have a mobile app?

Kan runs in the browser, on a phone too, and you can add it to your home screen. Trello is the better pick if your team needs phone apps from the app stores today.

### Can an AI agent use Kan?

Yes. Kan publishes an MCP server that connects Claude, Cursor and other agents to your boards with an API key. The agent can then plan a sprint, add cards or sum up what changed.

## Deploy Kan on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the database, the storage and the HTTPS address. A few minutes later you create your account, make a board and send your team the link.

## Links

- [Kan website](https://kan.bn)
- [Kan docs](https://docs.kan.bn)
- [Kan source on GitHub](https://github.com/kanbn/kan)
- [Kan pricing](https://kan.bn/pricing)
- [What the Trello import brings over](https://docs.kan.bn/integrations/trello)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
