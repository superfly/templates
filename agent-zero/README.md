# Agent Zero

[Agent Zero](https://agent-zero.ai) is an AI agent with a Linux desktop, a browser and a terminal of its own. This template installs v2.16 on a Sprite, so you use it from a browser.

## Why only a Sprite

The official Docker image is too large for a Machine. The launch stops with "Not enough space to unpack image", because a Machine takes at most 8 GiB unpacked. A Sprite has a bigger disk, and it is a full Linux computer, so Agent Zero runs there without Docker.

## What it creates

- **One Sprite** at the default size, with Agent Zero as a service. `sprite/setup.sh` downloads Agent Zero already installed, as one read-only file from a public Tigris bucket, and checks its SHA-256. If it can't use the file, it installs the same version from GitHub and PyPI, which takes longer. Fly.io makes the file from the official source, with the app's code unchanged. Agent Zero's own team doesn't make it. The licenses are in its `THIRD_PARTY_NOTICES`. Parts under the GPL and the AGPL, such as the search service SearXNG, come from their own sources at the launch.
- **A desktop, office apps and a browser.** Agent Zero installs them itself after its first start.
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
- **The desktop is not ready at once.** You can chat right away. The desktop, the office apps and the browser install in the background, in about 3 minutes on Sprites 2 and 6 minutes on Sprites 1. This goes on only while the page is open, and continues at the next start if the Sprite sleeps in between.
- **Web search can come back empty.** The search engines behind SearXNG often block cloud addresses. The agent can still open pages in its browser.
- **The launch password and key are for the first run.** Change them in Agent Zero's settings afterwards.
- **No SSH server and no cron.** The official Docker image runs both, this template doesn't. Use Agent Zero's own scheduled tasks, not cron jobs.
- Not tested: a real answer from a model, and the two Sprites 2 commands on this page.

## Update and back up

- **Update:** download this template's newest [`setup.sh`](https://github.com/superfly/templates/blob/main/agent-zero/sprite/setup.sh) and run `fly sprites exec -o <org> -s <name> --file setup.sh:/home/sprite/setup.sh -- bash /home/sprite/setup.sh`. It makes a checkpoint, downloads the new version while the old one runs, then switches. Agent Zero is down for about half a minute, or a minute on Sprites 1. If the new version doesn't start within 5 minutes, the old one runs again, on the data as the new one left it. If chats or settings look wrong after that, go back to the checkpoint. If the new version does start, the old one is deleted, and the checkpoint is the way back. Your data, your settings and the desktop stay. Python packages that the agent installed don't.
- **Another version:** in the Sprite, run `VERSION=<tag> bash setup.sh`, with a tag from the [Agent Zero releases](https://github.com/agent0ai/agent-zero/releases). Without a ready file for that version, the script installs it from GitHub and PyPI.
- **Agent Zero's own updater** works too. It makes a backup of your data first, and changes only the installed copy. A later `setup.sh` with a newer version replaces that copy. Don't run a `setup.sh` that is older than the version you updated to: older code may not read newer data.
- **Go back after an update:** `fly sprites checkpoint list -o <org> -s <name>` shows the checkpoint `Before Agent Zero <version>` and its ID, and `fly sprites restore -o <org> -s <name> <checkpoint ID>` returns the whole Sprite to it. What you did after the update is lost.
- **Back up:** take a [Sprite checkpoint](https://docs.fly.io/sprites/concepts/checkpoints) before a big change. It saves the whole disk. Projects, chats, memories and settings are in `~/agent-zero`.
- **Stay awake all day:** on Sprites 2, `fly sprites config update <name> --no-auto-idle` turns [auto-sleep](https://docs.fly.io/sprites/keeping-sprites-running) off, so schedules fire too. You then pay for every hour. Sprites 1 doesn't have this setting.
- **Change the password:** open Agent Zero's settings and save a new one under Authentication. It takes the place of the launch password. Don't clear the username there: without one, Agent Zero asks for no password.
- **Change the model key:** add or change it in Agent Zero's model settings.
- **Open a shell next to the agent:** in the Sprite, run `sudo nsenter --all --target "$(pgrep -fo run_ui.py)" bash`. The app's folder `/a0` exists only there.

## Troubleshooting

- **The page doesn't load after a long sleep.** Give Agent Zero a minute to start.
- **It still doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.
- **The agent doesn't answer.** Check the model and its key in Agent Zero's settings. The chat shows the provider's error.

## Last tested

| Target | Date | flyctl | Create to ready |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 25, 2026 | v0.5.42 | 39 s to 45 s, and 59 s for the first download of the file (eight runs) |
| Sprite (Sprites 1) | Dec 25, 2026 | v0.5.42 | 42 s to 63 s, and 82 s when the Sprite itself took 35 s to come up (eight runs) |
| Sprite (Sprites 2), installed without the file | Dec 25, 2026 | v0.5.42 | 83 s to 91 s (three runs) |
| Sprite (Sprites 1), installed without the file | Dec 25, 2026 | v0.5.42 | 140 s to 161 s (three runs) |

On both, the page and the API sent a visitor with no sign-in to the login page, a wrong password was refused, and the right one opened the app and made a chat. After a restart, a file in the agent's work folder was there and nothing was installed again. After a cold stop on Sprites 2, Agent Zero was ready 24 s after the start. An update from v2.15 to v2.16 kept the data and the sign-in, with Agent Zero down for 22 s on Sprites 2 and 30 s on Sprites 1, or 62 s while the desktop was installing. An update to a version that couldn't start went back to the old one by itself. Agent Zero's own updater went from v2.15 to v2.16 on Sprites 2.

After these tests, the setup script changed: it now restarts the service after it creates it, and is ready only when a new process answers. That change has not run on a Sprite yet.

The logo is [`webui/public/icon.svg`](https://github.com/agent0ai/agent-zero/blob/2b0b3a416d80638379dc575798a4174ab4d3e1d9/webui/public/icon.svg) from the Agent Zero repo, without its DOCTYPE line.
