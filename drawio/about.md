Draw the diagram, save the file, and don't sign up for anything. [draw.io](https://www.drawio.com), also called diagrams.net, is a diagram editor that runs in your browser: a free alternative to Lucidchart and Microsoft Visio for flowcharts, network plans, org charts and UML. Your diagrams stay with you, because the editor saves them to your own computer and the server never keeps a copy. People pick it because there is no limit on diagrams and no account to manage.

This template gives you a draw.io of your own at your own address, so you can try it with your team without sending anyone to an outside site.

## What you can do with draw.io

- **Explain a process.** Put a flowchart together from ready-made shapes, and let the lines follow when you move a box.
- **Map your systems.** Draw networks and cloud setups with icons for the well-known providers.
- **Turn text into a picture.** Paste Mermaid or PlantUML code, and edit the result by hand.
- **Open old Visio files.** Bring in a Visio diagram and keep working on it.
- **Keep the picture editable.** Export a PNG or SVG that looks like an image and opens again in draw.io.
- **Show it on your site.** Embed a diagram that readers can zoom and move.

## draw.io compared with other tools

### draw.io vs Lucidchart

Lucidchart is a hosted service with live editing, comments, data links and a smooth interface. Its free plan covers only a few editable documents, and paid plans charge for each person. draw.io doesn't count diagrams or people. Pick Lucidchart if a team draws together at the same time and wants everything in one cloud. Pick draw.io if you want files of your own and no subscription.

### draw.io vs Visio

Microsoft Visio is the long-time standard in large companies and belongs to the Microsoft 365 family. draw.io runs in any browser, on a Mac or Linux too, and can open Visio files. Pick Visio if your company requires it. Pick draw.io if you want to open a page and draw, on any computer.

### draw.io vs Excalidraw

Excalidraw makes quick sketches that look drawn by hand, which is lovely on a call. draw.io has far more shapes, connectors that stay attached, and several pages in one file. Pick Excalidraw for a sketch. Pick draw.io for a diagram that will be in the documentation next year.

### draw.io vs Mermaid

With Mermaid you write a diagram as code, and it lives next to your source in Git. You can't move a box by hand. Pick Mermaid for simple charts that change along with the code. Pick draw.io when the layout matters, or start with Mermaid and finish the drawing here.

## Hosting draw.io on Fly.io

You can use draw.io at its makers' public address, and for many people that is enough. Your own copy helps when a company blocks outside tools, when embedded diagrams should load from your own site, or when you want to choose the version.

This template runs draw.io on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because the drawing happens in your browser. The address is filled in for you, so links and embeds point to your copy. There is nothing to configure and nothing to back up.

## Why run draw.io on Fly.io

- **Costs very little.** It needs one of the smallest Machines, which stops when nobody is drawing.
- **Nothing on the server to lose.** Diagrams are files on your side, so there is no database and no pile of other people's drawings.
- **Embeds come from you.** A diagram on your website loads its viewer from your address.
- **HTTPS is included.** Browsers and embeds want a secure address, and the app has one from the first deploy.
- **Update when you choose.** Your copy changes only when you change it.

## After you deploy

1. Open the app and choose a blank diagram or a template.
2. Draw something, then save it to your device as a `.drawio` file.
3. Export it as a PNG or SVG with the diagram inside, so that others can edit it later.
4. Send the address to your team.

The deploy notes below cover updates, saving to cloud drives, embedding and your own domain.

## Questions

### Is draw.io free?

Yes, to try and to use in the browser, and its source code is open under the Apache 2.0 license. The makers offer this self-hosted edition for evaluation, and sell a version for companies that want to run it in production. Fly.io bills the server. This template is not made or endorsed by draw.io Ltd. draw.io is a registered trademark of draw.io Ltd.

### How much does it cost to self-host draw.io?

{cost} The software in this template costs nothing, so the cost is the server: here, one small Machine, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to draw.io?

Lucidchart and Visio, for paid tools with support. Excalidraw, for hand-drawn sketches. Mermaid, for diagrams written as code. The draw.io desktop app, if you work alone and offline.

### Is draw.io the same as diagrams.net?

Yes. It is one program with two names, from the same makers. Files from one open in the other, whichever address you use.

### Where are my draw.io diagrams saved?

Where you choose: on your computer, or in Google Drive, OneDrive or GitHub after you connect them. Your Fly.io server doesn't keep them. Avoid the Browser choice for work you want to keep, because clearing the browser's data deletes it.

### Can two people edit a draw.io diagram at once?

Not in the self-hosted version. Send the file, or keep it in Git, and take turns. If live editing is a must, look at Lucidchart or draw.io's own online version.

### Who can open my draw.io?

Anyone who has the address can open the editor, because it has no sign-in. They see an empty page and never your diagrams, since those aren't on the server.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point the domain at the app, and change one setting in the deploy notes so that new links use it.

## Deploy draw.io on Fly.io

Choose Deploy, pick a name and a region, and that's all it asks. A minute or two later you have an empty canvas at an address of your own.

## Links

- [draw.io website](https://www.drawio.com)
- [draw.io docs](https://www.drawio.com/docs/)
- [draw.io Docker image and its settings](https://github.com/jgraph/docker-drawio)
- [draw.io source on GitHub](https://github.com/jgraph/drawio)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
