# Paperclip

[Paperclip](https://paperclip.ing) is a task manager for teams of AI agents, with an org chart, budgets and approvals. It runs the agents too, such as Claude Code and Codex, on the computer it runs on. This template runs version 2026.1221.0 on a Sprite, so you use it from a browser.

## Why only a Sprite

Paperclip's official image is too large for a Machine. The launch stops with "Not enough space to unpack image", because a Machine takes at most 8 GiB unpacked. A Sprite runs the same version, and already has Claude Code, Codex and Gemini CLI on it.

## What it creates

- **One Sprite** at the default size, with Paperclip as a service and sign-in turned on. `sprite/setup.sh` downloads Paperclip already installed, as one read-only file from a public Tigris bucket, and checks its SHA-256. If it can't use the file, it installs Paperclip from npm, which takes a few minutes longer. Fly.io makes the file from the official npm package, unchanged, except that the script gets the Claude and Cursor SDKs from npm and has Paperclip prepare its Copilot files at the launch. Paperclip's own team doesn't make it.
- **Node.js 24 for Paperclip only,** in the same file. Your agents use the Node.js that comes with the Sprite.
- **Paperclip's own Postgres,** on the Sprite's disk, with a backup every hour next to it. Paperclip can use an outside database through `DATABASE_URL`. The template keeps the built-in one, because the agents' files are on the same disk and one checkpoint saves both.

**Paperclip needs one model key or subscription.** Its setup stops at **Connect a model** until you sign in with a subscription, such as Claude or ChatGPT, or paste an API key. The launch also asks for an Anthropic and an OpenAI key, for your agents. You can leave those empty, because the setup asks again either way.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The model provider bills its own usage.

## First sign-in

1. Open the app's URL, and sign in to Fly.io if the browser asks.
2. Create an account in Paperclip with your email address and a password. Nothing is sent to the address.
3. Choose **Claim this instance**. The first person to do this is the admin, so do it right after the deploy.
4. Name your organization and your first agent.
5. At **Connect a model**, choose Claude or OpenAI and sign in with your subscription, or choose **Use API key instead** and paste a key. The window has no way to skip this step, and **Next** stays grey without one of them.
6. Choose **Get started** and tell the agent what to do first.

## Known limits

- **Keep the tab open while agents work.** A running process doesn't keep a Sprite awake, only an open connection does. Schedules and routines don't fire while it sleeps. To let a long run finish after you leave, hold the Sprite awake for up to an hour first. In the Sprite, run `sprite-env curl -X PUT /v1/tasks/agent -d '{"expire":"1h"}'`, or `sprite-env keep-awake --for 1h` if it runs on Sprites 2.
- **Agents run commands on the Sprite.** Anyone who can assign them work can do the same, and spend your API keys.
- **A Claude agent on the default model fails its first run.** Paperclip 2026.1221.0 brings Claude Code 2.1.257, and Claude Opus 5.5 needs 2.1.280 or newer. To fix it, open the agent, choose **Harness / Runtime**, set **Execution engine** to **Claude CLI** and save. The agent then runs the newer Claude Code that is already on the Sprite.
- **The keys are set on the first run only.** To change them, edit `~/.config/paperclip-sprite/settings.env` in the Sprite, then run `sprite-env services restart http`.
- **A restart takes 20 to 35 seconds,** also after the Sprite sleeps for a long time.
- **Usage reports are on.** Paperclip sends anonymous usage data to its makers. To stop it, add the line `PAPERCLIP_TELEMETRY_DISABLED=1` to the same file and restart the service.
- Not tested: the end of **Connect a model** and a real answer from a model (the tests had no real key), and the two Sprites 2 commands on this page.

## Update and back up

- **Update:** download this template's newest [`setup.sh`](https://github.com/superfly/templates/blob/main/paperclip/sprite/setup.sh) and run `fly sprites exec -o <org> -s <name> --file setup.sh:/home/sprite/setup.sh -- bash /home/sprite/setup.sh`. It makes a checkpoint, downloads the new version while the old one runs, then switches. Your companies and settings stay. If the new version doesn't start within 5 minutes, the old one runs again with its data from before the update.
- **Update to a version this template doesn't have yet:** add `-e VERSION=<version>` before the `--` in that command. It installs that version from npm, so it takes a few minutes. Versions are on the [releases page](https://github.com/paperclipai/paperclip/releases).
- **Go back after an update:** `fly sprites checkpoint list` shows the [checkpoint](https://docs.fly.io/sprites/concepts/checkpoints) "Before Paperclip <version>", and `fly sprites restore` returns the whole Sprite to it. What you did after the update is lost.
- **Back up:** a checkpoint saves the whole disk. Everything Paperclip keeps is in `~/.paperclip`, and its hourly database backups are in `~/.paperclip/instances/default/data/backups`. The key in `secrets/master.key` there decrypts the saved secrets, so keep a copy of it.
- **Stay awake all day:** on Sprites 2, `fly sprites config update <name> --no-auto-idle` turns [auto-sleep](https://docs.fly.io/sprites/keeping-sprites-running) off, so schedules fire too. You then pay for every hour. Sprites 1 doesn't have this setting.
- **Add teammates:** give them access to the address with the command above, then invite them in Paperclip.
- **Close sign-up:** when everyone has an account, add the line `PAPERCLIP_AUTH_DISABLE_SIGN_UP=true` to `settings.env` and restart the service.
- **Use a Claude or ChatGPT subscription:** sign in at **Connect a model** in the first setup, or in the **Connect** step when you add an agent.

## Troubleshooting

- **"Claim this instance" doesn't show.** Someone has claimed it. Ask them for an invite.
- **An agent stops at once.** Its key or sign-in is missing. The run's log in Paperclip names what it needs.
- **The launch says that the prebuilt image isn't available.** The script installs Paperclip in its place. Wait for the line "Paperclip 2026.1221.0 is ready."
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 25, 2026 | v0.5.42 | 29 s to 35 s (five runs) |
| Sprite (Sprites 1) | Dec 25, 2026 | v0.5.42 | 44 s to 80 s (five runs; the slowest had a slow disk) |
| Sprite (Sprites 2), installed without the image | Dec 25, 2026 | v0.5.42 | 110 s and 119 s (two runs) |
| Sprite (Sprites 1), installed without the image | Dec 25, 2026 | v0.5.42 | 5 min 16 s |

A visitor with no account was refused. The first account claimed the instance, signed out and signed in again, and a wrong password was refused. A second account got neither the claim nor the first one's company. A company, an agent, a project and a task stayed after a restart and after a second run of the setup script.

An update from 2026.1214.0 took under 30 s and kept the account, the company and the task. An update to a version that couldn't start went back to 2026.1214.0 by itself, with its data. Going back to a checkpoint worked too, on Sprites 1 and Sprites 2.

The logo is [`ui/public/favicon.svg`](https://github.com/paperclipai/paperclip/blob/f5ed6c430eaae358e0312eaaebfc5c9ea036c9d7/ui/public/favicon.svg) from the Paperclip repo, with its dark color fixed so that it shows on white.
