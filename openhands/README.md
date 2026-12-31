# OpenHands

[OpenHands](https://openhands.dev) is an open source coding agent with a web app, Agent Canvas, that can also run Claude Code, Codex and other agents. This template runs version 1.60.0 on a Sprite, so you use it from a browser.

## Why only a Sprite

OpenHands runs its agent straight on the computer it is installed on, or starts a Docker container for each conversation. A Sprite is a whole Linux VM, so the agent gets a real computer with nothing of yours on it, and Docker isn't needed.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` installs OpenHands from npm, the way its [self-hosting guide](https://github.com/OpenHands/OpenHands/blob/main/docs/SELF_HOSTING.md) does, and starts it as a service in public mode, which asks for the password.
- **Your data on the Sprite's disk:** conversations and settings in `~/.openhands`, and `~/work` for your code.

It asks for the password (leave it empty to get a generated one) and an Anthropic API key. The key is optional. With one, OpenHands starts with Claude Opus 5.5 as its model, and you can change that in its settings.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The model provider bills its own usage.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL, and sign in to Fly.io if the browser asks.
3. On **Add a backend**, paste the password in the **API Key** field and choose Next. Leave the other fields as they are.
4. Choose whether to send anonymous usage data to the makers of OpenHands.
5. Pick an agent, check the model and send your first message.

## Known limits

- **The agent runs commands on the Sprite.** Anyone with the password can do the same, and spend your API key.
- **Keep the tab open while the agent works.** A running process doesn't keep a Sprite awake, only an open connection does. Scheduled automations don't run while it sleeps. To let a long run finish after you leave, hold the Sprite awake for up to an hour first. In the Sprite, run `sprite-env curl -X PUT /v1/tasks/agent -d '{"expire":"1h"}'`, or `sprite-env keep-awake --for 1h` if it runs on Sprites 2.
- **Webhooks can't reach it.** The address is private, so GitHub or Slack can't start an automation here.
- **No built-in code editor.** It comes with OpenHands' Docker image, not with the npm package.
- **One password for everyone.** OpenHands has no separate accounts in its open source version.
- Not tested: a real answer from a model (a stand-in model server took its place), Claude Code and Codex as agents, an upgrade, and the two Sprites 2 commands on this page.

## Update and back up

- **Update:** take a [Sprite checkpoint](https://docs.fly.io/sprites/concepts/checkpoints), copy the setup script from this page into the Sprite as `setup.sh`, then run `VERSION=<version> bash setup.sh` in the Sprite. Your conversations and settings stay. Versions are on the [releases page](https://github.com/OpenHands/OpenHands/releases).
- **Back up:** a checkpoint saves the whole disk. If you copy `~/.openhands` elsewhere, copy `~/.config/openhands-sprite/settings.env` too: its `OH_SECRET_KEY` decrypts the saved keys.
- **Change the password:** edit `LOCAL_BACKEND_API_KEY` in `~/.config/openhands-sprite/settings.env` in the Sprite, then run `sprite-env services restart http`.
- **Change the model or its key:** in OpenHands, open Settings, then LLM.
- **Stay awake all day:** on Sprites 2, `fly sprites config update <name> -o <org> --no-auto-idle` turns [auto-sleep](https://docs.fly.io/sprites/keeping-sprites-running) off, so scheduled automations run too. You then pay for every hour. Sprites 1 doesn't have this setting.

## Troubleshooting

- **"Invalid API key" on the first page.** Paste the password from the deploy there, not the key of your model provider.
- **The agent doesn't answer.** Check the model and its key in Settings, then LLM.
- **The page doesn't load.** Give it half a minute after a restart, then read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | 89 s, 4 s of it to create |
| Sprite (Sprites 1) | Dec 25, 2026 | v0.5.38 | about 2 min 20 s, then 32 s for a restart |
| Sprite | Dec 25, 2026 | v0.5.42 | 1 min 45 s |

With no key or a wrong one, the API and the automations refused every request, and the live connection closed before it sent anything. The browser accepted the right password. Against a stand-in model server, the agent ran a command and wrote a file in `~/work`, with no Docker on the Sprite. The conversation, the file and the model key stayed after a restart and after a second run of the setup script. From outside, the Sprite's address asked for a Fly.io sign-in first.

On Dec 25 the setup also ran on Sprites 2: healthy in 93 s, and the first sign-in worked in a browser. With a key given at launch, the model is ready even after **Skip for now** on the first page.

The logo is [`public/favicon.svg`](https://github.com/OpenHands/OpenHands/blob/1c8c6af540273c37ba3d576f98e2f6e8802b894c/public/favicon.svg) from the OpenHands repo.
