# OpenCode

[OpenCode](https://opencode.ai) is an AI coding agent. It reads and changes code, and runs commands, on the computer it runs on. This template runs its server and web app, v2.6.3, on a Sprite or on a Machine, so you use it from a browser.

## Which target

| | Sprite (recommended) | Machine |
|---|---|---|
| Good for | One person, with a full Linux computer for the agent | One person, from the official image |
| When nobody uses it | Sleeps, and wakes when you open the page | Stops, and starts again when you open the page |
| Address | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> --private-access org_users` | Public, behind the password |
| Where the agent works | `/home/sprite/work`, and the whole disk is kept | `/root/work`, on a 1 GB volume at `/root` |

## What it creates

- **Sprite:** one Sprite at the default size. `sprite/setup.sh` downloads the same version from the OpenCode releases and starts `opencode serve` as a service.
- **Machine:** one `shared-cpu-1x` with 1 GB, from the official image. A 1 GB volume at `/root` holds the sessions, the settings and the work folder.

It asks for the password (leave it empty to get a generated one) and an Anthropic API key. The key is optional at launch, but the agent needs a model provider's key to do anything.

## Monthly cost

- **Sprite:** about 3 cents for each hour awake, and less than a cent a month asleep.
- **Machine:** about $6.85 in Ashburn (`iad`) if it stays on: $6.70 for the Machine and $0.15 for the volume. It stops when nobody is connected, and a stopped Machine costs only the volume.

The model provider bills its own usage.

## First sign-in

1. Save the password from the deploy.
2. Open the app's URL in Chrome or Edge 137, Firefox 153, Safari 27 or newer. On iPhone and iPad, every browser needs iOS 27.
3. On "Connect to a server", choose **Use password**. The server address is filled in. Type the password and choose **Connect**.
4. Ask the agent something. It works in the `work` folder.

## Known limits

- **The agent runs commands on the server.** Anyone with the password can do the same, and spend your API key.
- **The web page itself loads without the password.** It is the same app for everyone; every request for sessions, files and settings needs the password.
- **On a Machine, only `/root` is kept.** Packages installed with `apk` are gone after a deploy. The Sprite keeps its whole disk.
- **On the Sprite, the password and key are set on the first run only.** To change them, edit `~/.config/opencode-sprite/settings.env` in the Sprite and run the setup script again. On a Machine, use `fly secrets set`.
- Not tested: a real answer from a model (the tests used a placeholder key), another provider's key, and an upgrade.

## Troubleshooting

- **"Could not connect."** The password is wrong, or the server address isn't the app's URL.
- **The page asks to update the browser.** The web app needs one of the versions in First sign-in.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `sprite-env services logs http --no-tail`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 18, 2026 | v0.5.38 | `iad` | 27 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | chosen by Sprites | 18 s |

On both targets, the password opened the web app in Chrome, and the API refused a missing or wrong password with 401. A session stayed after a restart and a redeploy (on the Sprite, a second run of the setup script).

The logo is [`packages/ui/src/assets/favicon/favicon-v3.svg`](https://github.com/anomalyco/opencode/blob/af61279cc079a90a911258eea4d20790a4ad2ac7/packages/ui/src/assets/favicon/favicon-v3.svg) from the OpenCode repo.
