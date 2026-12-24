draw.io, also known as diagrams.net, is a diagram editor that runs in your browser: flowcharts, network and cloud diagrams, org charts, UML and wireframes. It has no accounts, and the server never stores a diagram. Its source code is under the Apache 2.0 license. The makers call this self-hosted image a test version, for trying draw.io out, and sell a paid one for production.

## What you can do with draw.io

- Draw a network or cloud diagram and save it on your computer as a `.drawio` file.
- Turn Mermaid or PlantUML code into a diagram that you can edit.
- Open a Visio file and edit it.
- Export a diagram as a PNG or SVG that draw.io can open again.
- Put a diagram that readers can zoom on your own website.
- Send someone a link that holds the whole diagram.

## Hosting draw.io on Fly.io

draw.io is a set of web files, and the image includes draw.io's own server to deliver them. The drawing happens in the browser, so it needs no database and no storage.

This template runs draw.io on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. It sets draw.io's address to the app's HTTPS URL, so the links and embeds you make point to your copy.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and draw. When you save, choose Device or Download to get a file. The Browser choice keeps the diagram only in that browser, and clearing its data deletes it.
2. To save to Google Drive, OneDrive or GitHub, register an app with that service. Store the keys it gives you with `fly secrets set <NAME>=<value> -a <app>`, under the `DRAWIO_*` names that the Docker image's page lists. Dropbox and GitLab aren't choices when you save.
3. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. There is nothing on the server to back up.

## Why run draw.io on Fly.io

- **Embedded diagrams load from your app.** File > Embed > HTML makes code that gets the viewer from your copy, not from draw.io's servers. draw.io does this only at an HTTPS address, which the app gets at launch.
- **A page view wakes it.** A stopped Machine isn't billed for CPU or memory. The next visit starts it, to the editor or to a page with an embedded diagram, so that first visit waits a little.

## Questions

### Who can open my draw.io?

Anyone with the URL, because it has no login. They get an empty editor and can't see your diagrams, which aren't on the server.

### Does my diagram leave the browser?

Not unless you send it. The browser makes the exports and converts Mermaid and PlantUML itself, and AI generation is off until you set it up with your own key. Some fonts load from Google, which gets the font's name and not the diagram. A link from File > Export as > URL has the diagram inside it, so anyone who gets the link can read it.

### Can two people edit a diagram at the same time?

No. The self-hosted version has no real-time editing, so send the file instead.

### Why does PDF export open the print dialog?

The image has no export server, so draw.io uses the browser's own print to PDF. PNG and SVG exports save a file directly.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `DRAWIO_SERVER_URL` in `fly.toml` to the new address, with a slash at the end, and deploy. Links and embeds that you made before keep the old address.

## Links

- [draw.io website](https://www.drawio.com)
- [draw.io source on GitHub](https://github.com/jgraph/drawio)
- [draw.io Docker image and its settings](https://github.com/jgraph/docker-drawio)
- [draw.io docs](https://www.drawio.com/docs/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
