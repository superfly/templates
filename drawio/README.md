# draw.io

[draw.io](https://www.drawio.com) is a diagram editor: flowcharts, network and cloud diagrams, org charts, UML and wireframes. It runs in your browser, and saves diagrams to your device or to your own Google Drive, OneDrive or GitHub. This template runs the official image, version 33.0.9.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server holds no diagrams.
- **One setting:** `DRAWIO_SERVER_URL` is the app's address, so links that draw.io makes point to it.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. While it is stopped, you pay only for the Machine's own disk, about $0.06 a month ([Fly.io prices](https://docs.fly.io/about/pricing)), so light use costs a few cents more. Outbound data is extra.

## First sign-in

draw.io has no accounts. Open `https://<app>.fly.dev`, choose where to save, and start a diagram. Anyone with the URL can use it too, but each visitor sees only their own files.

## Known limits

- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors. The next page took about 6 seconds while the server started.
- **256 MB holds it.** Ten clients at once for 60 seconds, each loading the 12 MB editor script, made 277 requests with no errors, and 120 MB stayed free.
- **Saving to Google Drive, OneDrive or GitHub needs your own sign-in keys** for each service, set as `DRAWIO_*` settings. Without them, save to your device or the browser.
- Not tested: the cloud drives.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. There is nothing on the server to back up.
- **This is draw.io's test version.** The makers offer this image for evaluating draw.io, and sell a version for production use.
- **When you save,** choose Device or Download to get a file. The Browser choice keeps the diagram in that browser only, and clearing its data deletes it.
- **Cloud drives:** register an app with Google Drive, OneDrive or GitHub, and store the keys it gives you with `fly secrets set <NAME>=<value> -a <app>`, under the `DRAWIO_*` names on the [Docker image's page](https://github.com/jgraph/docker-drawio). Dropbox and GitLab aren't choices when you save.
- **PDF export opens the print dialog,** because the image has no export server. PNG and SVG exports save a file.
- **A link from File > Export as > URL has the diagram inside it.** Anyone who gets the link can read it.
- **Fonts:** some load from Google, which gets the font's name and not the diagram.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Set `DRAWIO_SERVER_URL` in `fly.toml` to the new address, with a slash at the end, and deploy. Links and embeds from before keep the old address.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.34 | `iad` | 22 s |

The editor loaded in a browser and drew a shape, and the page answered after a restart, a redeploy and a stop and start. An app on 32.8.8 upgraded to 33.0.9 with one deploy.

The logo is [`src/main/webapp/images/drawio.svg`](https://github.com/jgraph/drawio/blob/2b09b3e228467cb4b74c2318ad364d5542ec76fb/src/main/webapp/images/drawio.svg) from the draw.io repo. This template is not made or endorsed by draw.io Ltd. draw.io is a registered trademark of draw.io Ltd.
