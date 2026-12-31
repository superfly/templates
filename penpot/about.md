Design screens and click through them in the browser, with your whole team in the same file. [Penpot](https://penpot.app) is an open source design and prototyping tool, and people often call it the open source Figma alternative. You draw frames, build components and link screens into a prototype. Developers open the same file and copy the CSS from it. Every account gets the full editor, so nobody waits for a paid seat to fix a label.

This template runs your own Penpot on Fly.io, with its database, file storage and export service ready. Teams pick it when client work or an unreleased product has to stay on their own server, or when the number of people who need the design tool keeps growing.

## What you can do with Penpot

- **Design an app or a website.** Draw with vector tools, text and images, and set layouts with the same Flex and Grid rules that browsers use.
- **Test an idea before anyone codes it.** Connect screens into a prototype and send the link to a customer or your boss.
- **Work in one file together.** You see each other's cursors, and comments stay next to the part they are about.
- **Keep one design system.** Share components, colors and type across files. Design tokens give designers and developers the same names for them.
- **Hand over to developers.** The Inspect tab shows the CSS, HTML and SVG of whatever is selected.
- **Add what is missing.** Install plugins in the editor, or turn on webhooks and the API to connect your files to other tools.

## Penpot compared with other tools

Most teams that look at Penpot use one of these now, or have it on the same list.

### Penpot vs Figma

Figma has the bigger community, and more plugins, templates and tutorials than any other tool here. It runs only as Figma's own service, and most of its paid plans charge for each person who edits. Penpot covers the main work, from components and variants to prototypes and code, and you can run it yourself. Pick Figma if your clients and new hires expect it. Pick Penpot if you want the files on your own server, or a bill that stays the same when the team grows.

### Penpot vs Sketch

Sketch is a polished Mac app that works offline, with a web app for viewing and comments. Its editor needs a Mac. Penpot's editor runs in the browser, so a designer on Windows and a developer on Linux open the same file. Pick Sketch if everyone who designs has a Mac and likes native apps. Pick Penpot if the team uses a mix of computers.

### Penpot vs draw.io

draw.io makes flowcharts, network maps and process diagrams, and it is quick to learn. It is made for diagrams, so it has no prototypes or design components. Pick draw.io to explain how a system works. Pick Penpot to design what people will see and click. Fly.io has a template for each.

## Penpot's cloud or self-hosting

The team that makes Penpot runs it as a service too, with a free plan, and paid plans for bigger teams and more storage. It is the easy choice if you want to start in a minute and look after nothing.

Your own copy has no limit on people, teams or files except the size of the server. You decide who can join, where the files are and when to update. Agencies like that their clients' work never sits in someone else's account.

## Hosting Penpot on Fly.io

Penpot is several programs that work together: the web page, the API, an export service and a small in-memory store for live updates. This template runs all four on one VM that stays on, which Fly.io calls a Machine. Accounts and designs go in a Managed Postgres database that Fly.io runs and backs up. Images and fonts go in a private bucket on Tigris, an object storage service that works with Fly.io. The template joins the parts and makes the keys, so there is no Compose file to look after.

## Why run Penpot on Fly.io

- **Unreleased work stays private.** Only the app's own address is open to the internet. The database and the bucket are encrypted at rest, and the app's keys are encrypted in a vault.
- **One bill for the whole team.** You pay for the server and the storage, and a new designer adds nothing to it.
- **Close to the people who draw.** Choose the region nearest your team, so shared cursors and saves have a short trip.
- **A link that clients can open.** The app has HTTPS from the first minute, and it can use your own domain.
- **Room to grow.** When the team gets bigger, change the size of the Machine in one line.

## After you deploy

1. Create your account and name your first team.
2. Close sign-up.
3. Invite people. Penpot makes a link for each one, and you send it in chat or email.
4. Make a file, or add a free library from the dashboard and take it apart.

The deploy notes below cover email, single sign-on, updates and backups.

## Questions

### Is Penpot free?

Yes. It is open source under the MPL 2.0 license, and your own copy has no charge for each person. You pay for the server, the database and the storage it uses.

### How much does it cost to host Penpot?

{cost} The price is for the whole team, however many people sign in.

### Can I import my Figma files?

Yes, with a plugin. Penpot's team makes an exporter that you run inside Figma, and it saves a file that Penpot opens. Simple files come over well. Check complex components by hand after the import.

### Does my team need an email service?

No. People sign up with an email address and a password, and you send each invitation link yourself. Add an email service when you want Penpot to send invitations and password resets.

### Can I close sign-up?

Yes, with one command, and it is the second step after the deploy. People with an invitation link can still join.

### Can I export my designs?

Yes. Save a shape or a board as PNG, JPEG, WebP, SVG or PDF. You can also download a whole file in Penpot's own open format, and open it in another copy of Penpot.

### Does Penpot work offline?

No. The editor is a web page and saves to your server as you work, so it needs a connection.

## Deploy Penpot on Fly.io

Deploy the template, create the first account and draw something. Then invite one developer to the file and let them copy the CSS. That is a good first test of whether Penpot fits the way your team works.

## Links

- [Penpot website](https://penpot.app)
- [User guide](https://help.penpot.app/user-guide/)
- [Self-hosting guide](https://help.penpot.app/technical-guide/)
- [Source code](https://github.com/penpot/penpot)
