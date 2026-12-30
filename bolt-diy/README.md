# bolt.diy

[bolt.diy](https://stackblitz-labs.github.io/bolt.diy/) builds web apps from a chat with an AI model, and runs them in your browser as you go. You pick the provider and model. This template runs v1.0.3 on a Sprite.

## Why only a Sprite

bolt.diy has no sign-in: anyone who reaches it can use it, with the API key you add. A Sprite's address is private, so only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` builds bolt.diy from its v1.0.3 source with pnpm 9.15.9 and starts `vite preview` as a service.

It asks for nothing. You add the AI provider in bolt.diy.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The AI provider bills its own usage.

## First use

1. Open the app's URL and go through bolt.diy's first-run steps. Add an AI provider and its API key there or in Settings.
2. Describe the app you want.

## Known limits

- **The Sprite's proxy reaches the app as `relay.sprites.dev`** on Sprites 1. The script adds that name and the Sprite's own to Vite's allowed hosts; without them, every page answers "Blocked request".
- **The apps you build run in your browser,** not on the Sprite.
- Not tested: a real answer from a model, a browser other than Chrome, and an upgrade.

## Update and back up

- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the address.
- **Back up:** chats, projects and API keys are in your browser, not on the Sprite. Download a project as a ZIP or push it to Git. If you clear the browser's data, they are gone.

## Troubleshooting

- **"Blocked request. This host is not allowed."** The Sprite's address changed. Run the setup script again with the new `PUBLIC_URL`.
- **The page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | 2 s to create, then 60 s, most of it the build |
| Sprite (Sprites 1) | Dec 24, 2026 | v0.5.41 | 1 min 14 s, most of it the build |

On Sprites 2, the page opened, also for a request with the Sprite's host name. A second run took 14 s and started a new process. An update to 1.0.2 took 38 s and started a new process from the 1.0.2 folder, and the run back to 1.0.3 did the same.

On Dec 18, in Chrome through the Sprite's address, the page loaded with cross-origin isolation on, which bolt.diy's in-browser runtime needs, and showed its first-run steps. On Dec 24, a second run of the setup script with no inputs took 16 s, reused the build and kept the address.

The logo is [`public/logo.svg`](https://github.com/stackblitz-labs/bolt.diy/blob/55801025819399b5616056474fb4190df555f128/public/logo.svg) from the bolt.diy repo.
