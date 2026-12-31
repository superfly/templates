# Agent Zero

[Agent Zero](https://agent-zero.ai) is an AI agent with a Linux desktop, a browser and a terminal of its own. This template runs the official image, v2.16, on a Sprite, so you use it from a browser.

## Why only a Sprite

The official image is too large for a Machine. The launch stops with "Not enough space to unpack image", because a Machine takes at most 8 GiB unpacked. A Sprite has a bigger disk, so the setup script runs the image there with Docker.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` installs Docker, downloads the image and starts it as a service.
- **Your data on the Sprite's disk,** in `~/agent-zero`. Agent Zero sees it as `/a0/usr`.

It asks for the password (leave it empty to get a generated one) and an OpenRouter API key. The key is optional: you can connect OpenRouter or another provider in Agent Zero.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The model provider bills its own usage.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL, and sign in to Fly.io if the browser asks.
3. Sign in to Agent Zero with the username `admin` and the password.
4. Send a message. Agent Zero asks for a provider and two models: a main one, and a small one for chores such as naming chats.

## Known limits

- **The agent runs commands on the Sprite.** Anyone with the password can do the same, and spend your API key.
- **Keep the tab open while the agent works.** A running process doesn't keep a Sprite awake, only an open connection does. Scheduled tasks don't run while it sleeps. To let a long run finish after you leave, hold the Sprite awake for up to an hour first. In the Sprite, run `sprite-env curl -X PUT /v1/tasks/agent -d '{"expire":"1h"}'`, or `sprite-env keep-awake --for 1h` if it runs on Sprites 2.
- **The first setup takes about 7 minutes.** Most of it is the image download.
- **The launch password and key are for the first run.** Change them in Agent Zero's settings afterwards.
- Not tested: a real answer from a model, an upgrade, and the two Sprites 2 commands on this page.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh`, then run `VERSION=<version>@sha256:<digest> bash setup.sh` in the Sprite. The version and its digest are on [Docker Hub](https://hub.docker.com/r/agent0ai/agent-zero/tags). Your data and settings stay. Packages that the agent installed outside `/a0/usr` don't, because the update replaces the container.
- **Back up:** take a [Sprite checkpoint](https://docs.fly.io/sprites/concepts/checkpoints) before a big change. It saves the whole disk. Projects, chats, memories and settings are in `~/agent-zero`.
- **Stay awake all day:** on Sprites 2, `fly sprites config update <name> --no-auto-idle` turns [auto-sleep](https://docs.fly.io/sprites/keeping-sprites-running) off, so schedules fire too. You then pay for every hour. Sprites 1 doesn't have this setting.
- **Change the password:** open Agent Zero's settings and save a new one under Authentication. It takes the place of the launch password. Don't clear the username there: without one, Agent Zero asks for no password.
- **Change the model key:** add or change it in Agent Zero's model settings.
- **Open a shell next to the agent:** in the Sprite, run `sudo docker exec -it agent-zero bash`.

## Troubleshooting

- **The page doesn't load after a long sleep.** Give it a minute: Docker starts first, then Agent Zero.
- **It still doesn't load.** Read the logs in the Sprite: `/.sprite/logs/services/docker.log` (on Sprites 2, `sudo journalctl -u docker`), then `/.sprite/logs/services/http.log`.
- **The agent doesn't answer.** Check the model and its key in Agent Zero's settings. The chat shows the provider's error.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 1) | Dec 24, 2026 | v0.5.38 | about 7 min, then 37 s for a restart |

The page and the API sent a visitor with no sign-in to the login page, a wrong password was refused, and the right one opened the app. A file in the agent's work folder stayed after a restart and after a second run of the setup script. From outside, the Sprite's address asked for a Fly.io sign-in first.

On Dec 25 the setup also ran on Sprites 2: healthy in 153 s, 35 s for a second run, and the first sign-in worked.

After these tests, the setup script changed: it now restarts the service after it creates it, and is ready only when a new process answers. That change has not run on a Sprite yet.

The logo is [`webui/public/icon.svg`](https://github.com/agent0ai/agent-zero/blob/2b0b3a416d80638379dc575798a4174ab4d3e1d9/webui/public/icon.svg) from the Agent Zero repo, without its DOCTYPE line.
