# Vane

[Vane](https://github.com/ItzCrazyKns/Vane) (formerly Perplexica) answers questions with an AI model and a web search, and shows its sources. This template runs v1.12.2 on a Sprite, with its own SearXNG for the search.

## Why only a Sprite

Vane has no sign-in: anyone who reaches it can use it and spend your API key. A Sprite's address is private, so only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`.

## What it creates

- **One Sprite** at the default size. `sprite/setup.sh` builds Vane from its v1.12.2 source, installs SearXNG (pinned to one commit) and the headless Chromium that Vane reads pages with, and starts Vane and SearXNG as two services.

It asks for nothing. You add the AI provider in Vane on the first visit.

## Monthly cost

About 3 cents for each hour awake, and less than a cent a month asleep. It sleeps when nobody uses it. The AI provider bills its own usage.

## First use

1. Open the app's URL. Vane asks for an AI provider and its API key.
2. Ask a question.

## Known limits

- **The first setup takes 5 to 15 minutes.** It builds Vane from source. The build gets a font from Google Fonts, so if it fails, the script tries it again, up to 3 times. A second run of the script reuses the build.
- **Some search engines refuse the Sprite.** In the test, DuckDuckGo and Wolfram Alpha didn't answer; the other engines gave 20 results for one query.
- **Playwright doesn't support the Sprite's Ubuntu 26.04 yet.** The script sets `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64` so that Chromium installs and runs.
- **The API keys are in `~/vane/data/config.json`** in the Sprite, as Vane keeps them.
- Not tested: a real answer from a model (the test used a placeholder key), and an upgrade.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It builds the new version and keeps the providers, the search history and the uploads. The old version stays in `~/vane/app-<old version>`: delete it when the new one works.
- **Back up:** copy both folders to your computer: `fly sprites file pull -o <org> -s <sprite> -r vane/data ./data` and `fly sprites file pull -o <org> -s <sprite> -r vane/uploads ./uploads`. `data` holds the search history and your API keys, so keep the copy private.

## Troubleshooting

- **The page doesn't load.** Read the logs in the Sprite: `/.sprite/logs/services/http.log` and `/.sprite/logs/services/searxng.log`.
- **Answers have no sources.** SearXNG isn't running, or its engines refused the search. Check its log.

## Last tested

| Target | Date | flyctl | Time to healthy |
|---|---|---|---|
| Sprite (Sprites 2) | Dec 25, 2026 | `fly launch --template`, development build | 5 min 19 s |
| Sprite (Sprites 1) | Dec 25, 2026 | `fly launch --template`, development build | 8 min 36 s |
| Sprite (Sprites 1) | Dec 18, 2026 | v0.5.38 | 12 min 11 s, most of it the build |

On Dec 25, Vane's page opened at the Sprite's private address, SearXNG returned results, and a second run of the setup script kept the build, on both. With Google Fonts blocked for the first build, the second build worked and the launch took 5 min 42 s.

On Dec 18, SearXNG returned results in the Sprite, Chromium opened a page, and Vane answered on its own address. A provider added in Vane stayed after a second run of the setup script, which took 24 s.

The logo is [`public/icon.png`](https://github.com/ItzCrazyKns/Vane/blob/9e8d883768c43520464345fefe58654f5cee451b/public/icon.png) from the Vane repo.
