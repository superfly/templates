# Excalidraw

[Excalidraw](https://excalidraw.com) is a whiteboard in your browser, for diagrams and sketches that look drawn by hand. This template runs the official image, built on May 6, 2026. Excalidraw's makers no longer give their images version numbers, so the template pins this one by its digest.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts on the next visit.
- **No volume and no secrets.** The server only hands out the web app. It never gets a drawing.

## Monthly cost

At most $2.19 in Ashburn (`iad`), if the Machine never stops. A stopped Machine costs only $0.15 per GB of its disk, so light use costs a few cents. Outbound data is extra.

## First sign-in

Excalidraw has no accounts. Open `https://<app>.fly.dev` and draw. Anyone with the URL can use it too, but each visitor sees only their own drawing.

## Known limits

- **A drawing stays in the browser that made it.** Clearing that browser's site data deletes it. To keep a drawing or move it to another computer, use **Save to** in the menu and choose a file.
- **One drawing at a time.** The browser keeps the canvas you have open. Save it to a file before you start another.
- **Live collaboration doesn't work.** It needs a room server, which this template doesn't run. The image asks for the one at `oss-collab.excalidraw.com`, and that one refused the connection in the test.
- **Export to Link doesn't work.** The image sends the drawing, encrypted, to `json.excalidraw.com`, which takes drawings only from Excalidraw's own site. Send the file or an image instead.
- **The page loads two things from outside:** fonts from Excalidraw's CDN, with a copy on your server as the fallback, and a page counter from Simple Analytics. The image has no setting for either.
- **The first visit after a quiet time waits.** The Machine stops after a few minutes with no visitors, and the next page took about 3 seconds.
- **256 MB holds it.** Ten clients at once for 60 seconds, each loading the 2 MB editor script, made 732 requests with no errors, and 159 MB stayed free.
- Not tested: an upgrade, the AI tools and the shape library.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** run `docker buildx imagetools inspect excalidraw/excalidraw:latest`, copy its digest over the `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. The tag stays `latest`, so the digest alone picks the version.
- **Back up your drawings, not the server.** The server holds none. Keep the `.excalidraw` files from **Save to** in a shared drive or in Git. A PNG or SVG exported with **Embed scene** on opens again in Excalidraw too.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. A browser keeps the drawing for each address, so save it to a file before you change to the new one.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 20 s |

A shape drawn in a browser was still there after a page reload, and the page answered after a restart, a redeploy and a stop and start.

The logo is [`public/favicon.svg`](https://github.com/excalidraw/excalidraw/blob/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c/public/favicon.svg) from the Excalidraw repo.
