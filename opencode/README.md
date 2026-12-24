# OpenCode

[OpenCode](https://opencode.ai) is an AI coding agent. It reads and changes code, and runs commands, on the computer it runs on. This template runs its server and web app, v2.6.3, on a Sprite, so you use it from a browser.

## Why only a Sprite

The agent starts in the folder the server starts in, and `opencode serve` has no setting for that folder. On a Machine, the official image would start it in `/`, outside the volume, so work there would be lost at the next deploy. A Sprite keeps its whole disk.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` downloads v2.6.3 from the OpenCode releases and starts `opencode serve` as a service, in `/home/sprite/work`.

It asks for the password (leave it empty to get a generated one) and an Anthropic API key. The key is optional: without one, the agent uses OpenCode's free models.

The Sprite's address is private: only the organization's admins can open it, unless you run `fly sprites config update <name> --private-access org_users`.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The model provider bills its own usage.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL in Chrome or Edge 137, Firefox 153, Safari 27 or newer. On iPhone and iPad, every browser needs iOS 27.
3. On "Connect to a server", choose **Use password**. The server address is filled in. Type the password and choose **Connect**.
4. Ask the agent something. It starts in the `work` folder. To use another one, select the folder's name under the message box, then **Add project**.

## Known limits

- **The agent runs commands on the Sprite.** Anyone with the password can do the same, and spend your API key.
- **The web page itself loads without the password.** It is the same app for everyone; every request for sessions, files and settings needs the password.
- **The password and key are set on the first run only.** To change them, edit `~/.config/opencode-sprite/settings.env` in the Sprite and run the setup script again.
- **OpenCode's free models may use what you send.** Without a key, the agent starts with Big Pickle, and OpenCode [says](https://opencode.ai/docs/console/models#privacy) that data sent to it may be used to improve the model. Don't use it for private code.
- Not tested: an answer from an Anthropic model (the tests used a placeholder key), another provider's key, and an upgrade.

## Troubleshooting

- **"Could not connect."** The password is wrong, or the server address isn't the app's URL.
- **The page asks to update the browser.** The web app needs one of the versions in First sign-in.
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 1) | Dec 24, 2026 | v0.5.38 | 18 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 18 s |

The password opened the web app in Chrome, and the API refused a missing or wrong password with 401. A session stayed after a second run of the setup script. With no API key, a free model answered a question.

The logo is [`packages/ui/src/assets/favicon/favicon-v3.svg`](https://github.com/anomalyco/opencode/blob/af61279cc079a90a911258eea4d20790a4ad2ac7/packages/ui/src/assets/favicon/favicon-v3.svg) from the OpenCode repo.
