# Big-AGI

[Big-AGI](https://big-agi.com) is a chat site for AI models: compare answers from several models side by side, run multi-step "Beam" chats, and use voice and image tools. You bring your own API keys from OpenAI, Anthropic, Google, OpenRouter and others. This template runs the official image, version 2.1.4.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on, with **no public address**. You open it through `fly proxy` from your computer.
- **No volume and no secrets.** Keys and chats stay in your browser.

## Monthly cost

About $3.69 in Ashburn (`iad`) for the Machine. Your AI provider bills its own usage.

## First sign-in

1. Run `fly proxy 3000 -a <app>` and leave it running. If port 3000 is busy on your computer, use another, such as `fly proxy 13000:3000 -a <app>`, and open that port.
2. Open `http://localhost:3000`, select **Models**, add a provider and paste its API key.

Big-AGI has no accounts. Anyone in your Fly.io organization can open it the same way.

## Known limits

- **No public address, on purpose.** Big-AGI's server fetches whatever provider URL a visitor types and shows part of the answer. On a public address, a stranger could use it to read other apps on your organization's private network (`<app>.internal`). The test confirmed this, so the template has no `[http_service]`.
- **Don't set provider keys on the server.** Big-AGI can read keys from settings such as `OPENAI_API_KEY`, but then everyone who can open it spends them. Its own password protection needs a custom build.
- **512 MB is the size.** It held 10 clients at once for 60 seconds with no errors and 300 MB free. At 256 MB the same load passed with only 58 MB free.
- **Shared chat links need a database,** which this template doesn't set up.
- Not tested: a chat with a real API key, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Run `fly proxy` again after the deploy.
- **Nothing to back up on the server.** Chats, personas and keys are in each person's browser, and clearing the browser's data for `localhost` deletes them. Export the chats you want to keep from Big-AGI's menu.
- **Use the same port each time.** The browser keeps separate data for each port, so chats made on `localhost:3000` don't show on `localhost:13000`.

## Troubleshooting

- **`fly proxy` says the port is in use.** Another program has port 3000. Use `fly proxy 13000:3000 -a <app>` and open `http://localhost:13000`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 35 s |

The page loaded through `fly proxy`, the server passed a model-list request on to OpenAI (which refused the test key), and both still worked after a restart and a redeploy. The app's `.fly.dev` name had no address.

The logo is [`public/icons/icon-512x512.png`](https://github.com/enricoros/big-AGI/blob/9d0615ffb49b3fbd5e9eeba465d483f1c7f9c0db/public/icons/icon-512x512.png) from the Big-AGI repo.
