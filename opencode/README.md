# OpenCode

[OpenCode](https://opencode.ai) is an AI coding agent. It reads and changes code, and runs commands, on the computer it runs on. This template runs its server and web app, v2.6.3, on a Sprite, so you use it from a browser.

## Why only a Sprite

The agent works in the folder the server starts in, and OpenCode has no setting to choose that folder. On a Machine, the official image would start it in `/`, outside the volume, so the agent's work would be lost at the next deploy. A Sprite keeps its whole disk.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads v2.6.3 from the OpenCode releases and starts `opencode serve` as a service, in `/home/sprite/work`.

It asks for the password (leave it empty to get a generated one) and an Anthropic API key. The key is optional: without one, the agent uses OpenCode's free models.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The model provider bills its own usage.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL in Chrome or Edge 137, Firefox 153, Safari 27 or newer. On iPhone and iPad, every browser needs iOS 27.
3. On "Connect to a server", choose **Use password**. The server address is filled in. Type the password and choose **Connect**.
4. Ask the agent something. It works in the `work` folder.

## Known limits

- **The agent runs commands on the Sprite.** Anyone with the password can do the same, and spend your API key.
- **The web page itself loads without the password.** It is the same app for everyone; every request for sessions, files and settings needs the password.
- **The password and key are set on the first run only.** To change them, edit `~/.config/opencode-sprite/settings.env` in the Sprite and run the setup script again.
- Not tested: a real answer from a model (the tests used a placeholder key), another provider's key, and an upgrade.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh`, then run `VERSION=<version> bash setup.sh` in the Sprite. Your work and settings stay.
- **Back up:** push your work to Git. Code is in `~/work`, and sessions and saved keys are in `~/.local/share/opencode`. Take a [Sprite checkpoint](https://docs.fly.io/sprites/concepts/checkpoints) before a big change: it saves the whole disk.
- **Change the password or the launch key:** edit `~/.config/opencode-sprite/settings.env` in the Sprite, then run `sprite-env services restart http`.
- **Private code:** the makers of several free models may keep what you send and use it to improve them ([what each one does](https://opencode.ai/docs/zen)). Use your own provider's key for private work.
- **Another provider:** connect it in the web app or with `/connect`. A saved account takes the place of the launch key for that provider.
- **Ask before commands:** add `{ "action": "shell", "resource": "*", "effect": "ask" }` to the `permissions` list in `~/.config/opencode/opencode.json`. Settings for providers, MCP servers and agents go in the same file.
- **Private repositories:** give the agent an access token or an SSH key, and ask it to clone into `~/work`.
- **Keep the tab open while the agent works.** A running process doesn't keep a Sprite awake, only an open connection does.

## Troubleshooting

- **"Could not connect."** The password is wrong, or the server address isn't the app's URL.
- **The page asks to update the browser.** The web app needs one of the versions in First sign-in.
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | 2 s to create, then 6 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 18 s |

On Sprites 2, the API refused a request without the password and answered with it. A second run took 5 s and started a new process. An update to 2.7.0 and back to 2.6.3 each started a new process from the right version.

The password opened the web app in Chrome, and the API refused a missing or wrong password with 401. A session stayed after a second run of the setup script.

The logo is [`packages/ui/src/assets/favicon/favicon-v3.svg`](https://github.com/anomalyco/opencode/blob/af61279cc079a90a911258eea4d20790a4ad2ac7/packages/ui/src/assets/favicon/favicon-v3.svg) from the OpenCode repo. This template is not built by the OpenCode team and is not affiliated with it in any way. OpenCode and the OpenCode logo are trademarks of Anomaly.
