Get an idea out of your head and onto a whiteboard before the call is over. [Excalidraw](https://excalidraw.com) is a free, open source whiteboard that runs in your browser, with a hand-drawn look that keeps people talking about the idea and not the font. It is a lighter alternative to Miro and Figma's FigJam for architecture sketches, flowcharts and wireframes. People pick it because there is nothing to learn and nothing to sign up for: open the page, press R, and draw a box.

This template gives you a self-hosted Excalidraw at your own HTTPS address, for you, your team or your class, and your drawings never go to the server.

## What you can do with Excalidraw

- **Explain a system in five minutes.** Sketch the web app, the queue and the database, connect them with arrows that follow when you move a box, and paste the picture into the pull request.
- **Turn text into a diagram.** Paste Mermaid code for a flowchart, and rearrange the shapes by hand.
- **Mock up a screen without polishing it.** A rough wireframe invites comments on the flow, because nobody mistakes it for the final design.
- **Put drawings in your docs.** Export a PNG or SVG for a README, a slide or a blog post, on a light, dark or transparent background.
- **Keep diagrams in Git.** A drawing saves to a plain `.excalidraw` file that sits beside your code, and anyone can open it and carry on.
- **Reuse your own shapes.** Save your server icon or your button to the library once, and drop it into every drawing after that.

## Excalidraw compared with other tools

### Excalidraw vs Miro

Miro is a hosted workspace for whole teams: live boards, sticky notes, voting, templates and hundreds of integrations. Its free plan limits how many boards you can edit, and paid plans charge for each member. Excalidraw is one quick canvas with no seats and no account. Pick Miro if you run workshops with many people on one board. Pick Excalidraw if you want to sketch something now and share the picture.

### Excalidraw vs draw.io

draw.io is made for formal diagrams, with large shape sets for cloud providers, networks and UML, and several pages in one file. Excalidraw is faster to start and looks like a sketch, which suits early ideas. Pick draw.io for the network plan that people will consult next year. Pick Excalidraw for the drawing you need in this meeting. Fly.io has a template for each.

### Excalidraw vs tldraw

tldraw is another quick canvas, with live multiplayer on its hosted site, and a developer kit for building a canvas into your own product. That kit has its own license. Excalidraw is under the MIT license, so you can run it, change it and embed it as you like. Pick tldraw if you want its hosted boards or its kit. Pick Excalidraw if you want an open source whiteboard at your own address.

## Excalidraw+ or self-hosting

There are three ways to use Excalidraw. The free site, excalidraw.com, has the same editor, plus live collaboration and read-only links through the makers' servers. Excalidraw+ is their paid plan: it saves your drawings in the cloud and adds folders, comments, presentations and team access. See their [pricing page](https://plus.excalidraw.com/pricing).

Self-hosting gives you the editor at an address you control, which helps when a company blocks outside tools or a school wants one link for every student. It leaves out live collaboration, share links and cloud storage, which need the makers' servers: you share a file or a picture instead. If drawing together at the same time is what you need, use excalidraw.com or Excalidraw+. If you want a private canvas of your own, this template sets it up for you.

## Hosting Excalidraw on Fly.io

Excalidraw does all its work in the browser, so the server only has to hand out the page. This template runs the official image on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own, because there is nothing to store. The app gets an HTTPS address from the first deploy. There is no database, no password and no setting to fill in.

## Why run Excalidraw on Fly.io

- **You pay for the minutes people draw.** A whiteboard is used in bursts. The Machine stops when the last visitor leaves and starts again when the next one opens the page.
- **No drawings on the server to protect.** Each drawing stays in its maker's browser. If someone broke into the server, they would find a web page and nothing else.
- **A VM of its own.** Fly.io isolates the app from other customers in hardware, so your whiteboard doesn't share a container with a stranger's app.
- **Close to your team.** Choose the region nearest the people who draw, and the editor loads quickly.
- **It changes when you say so.** Your copy stays on the version you deployed, so the tool doesn't move under you in the middle of a course or a project.

## After you deploy

1. Open the app and draw. Press R for a rectangle, A for an arrow and T for text.
2. Save the drawing to a file from the menu. The browser remembers your canvas, but a file is the copy to keep.
3. Export a PNG or SVG with "Embed scene" turned on, so the picture opens again in Excalidraw.
4. Send the address to your team.

The deploy notes below cover updates, what the app loads from outside, and your own domain.

## Questions

### Is Excalidraw free?

Yes. The editor is open source under the MIT license, free for work and personal use, with no limit on drawings or people. Excalidraw+ is a separate paid service from the same makers. On Fly.io you pay only for the Machine.

### How much does it cost to self-host Excalidraw?

{cost} The software costs nothing, so the cost is the server: here, one small Machine, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Can I self-host Excalidraw with live collaboration?

Not with this template. Live collaboration needs a second program, Excalidraw's room server, and a build of the editor that points to it. To draw together, use excalidraw.com, which is free. This template gives you the editor, files and image exports.

### Where does Excalidraw save my drawings?

In your browser, on your own computer. The server never receives them. Clearing the browser's data deletes the canvas, so save the drawings you care about to a file.

### What are the alternatives to Excalidraw?

Miro and FigJam, for hosted team boards and workshops. draw.io, for detailed diagrams with exact shapes. tldraw, for a similar quick canvas. Mermaid, if you would rather write diagrams as text.

### Can I move my drawings from excalidraw.com?

Yes. On excalidraw.com, save the drawing to a file from the menu, then open that file in your own Excalidraw. Files work both ways.

### Is a self-hosted Excalidraw private?

Your drawings are, because they stay in your browser. The page itself has no sign-in, so anyone with the address can open an empty canvas, and they never see yours. The page also loads fonts and a visit counter from other servers, and neither gets your drawing.

## Deploy Excalidraw on Fly.io

Choose Deploy, pick a name and a region, and Fly.io starts the Machine and gives it an HTTPS address. A minute or two later you have a blank canvas at a link you can send to anyone. Press R and draw the first box.

## Links

- [Excalidraw website](https://excalidraw.com)
- [Excalidraw source on GitHub](https://github.com/excalidraw/excalidraw)
- [Excalidraw docs](https://docs.excalidraw.com)
- [Excalidraw+ pricing](https://plus.excalidraw.com/pricing)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
