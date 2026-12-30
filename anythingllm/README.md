# AnythingLLM

[AnythingLLM](https://anythingllm.com) is a chat site for your own documents. You upload files into workspaces, and it answers questions about them with the AI model you pick, such as OpenAI, Anthropic, OpenRouter or Gemini. It also runs AI agents. This template installs version 1.21.0 on a Sprite.

## Why a Sprite

AnythingLLM saves the settings from its UI (AI provider, model, API keys) to a fixed file outside any folder a setting can move. A Machine's root disk resets on every stop, so those settings would not last. A Sprite keeps its whole disk, so this template runs on a Sprite.

## What it creates

One Sprite that runs AnythingLLM as two services: `http`, the server and the web page, and `collector`, which reads your documents. The app, its database, your documents and the settings are in `~/anything-llm`, about 3.2 GB after the install. The collector opens web pages with Chrome, which the setup script installs with the system libraries it needs. Only your organization's admins can open the Sprite's address, and AnythingLLM asks for its own password too.

The setup script makes `JWT_SECRET`, `SIG_KEY` and `SIG_SALT`, for sign-ins and for encrypting saved data, and keeps them in `~/anything-llm/server/.env`. It asks for the password, which AnythingLLM reads from `AUTH_TOKEN`.

## Monthly cost

A few cents for each hour awake, and less than a cent a month asleep. Idle, AnythingLLM uses about 800 MB of memory. The AI provider bills its own usage.

## First sign-in

1. Open the Sprite's address.
2. Sign in with the password from the launch.
3. Pick your AI provider and model, and paste its API key.
4. Create a workspace, upload a document, and ask about it.

## Known limits

- **The first setup takes up to 10 minutes.** It installs the server, the collector and the web page with their packages, Chrome for reading websites, and builds the web page.
- **One password for everyone.** This is AnythingLLM's single-user mode. For accounts for several people, turn on multi-user mode in **Settings** > **Security**.
- Not tested: a real answer from a model, document embedding on a Sprite, agents, multi-user mode and an upgrade. The test used a placeholder key.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It keeps the documents, chats and settings, and builds the app again, so it takes a while.
- **Back up:** copy both parts to your computer while nobody uses the app: `fly sprites file pull -o <org> -s <sprite> -r anything-llm/server/storage ./storage` and `fly sprites file pull -o <org> -s <sprite> anything-llm/server/.env .`. The first holds the documents and the database. The second holds the keys that read the saved data, so keep it private.
- **Change the password:** edit `AUTH_TOKEN` in `~/anything-llm/server/.env` on the Sprite, then run `sprite-env services restart http`.
- **Let your organization in:** run `fly sprites config update <sprite> -o <org> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Troubleshooting

- **The page doesn't load.** On the Sprite, `sprite-env services list` shows both services and their state, and the logs are in `/.sprite/logs/services/http.log` and `collector.log`.

## Last tested

| Date | flyctl | Target | Region | Time to healthy |
|---|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 1) | chosen by Sprites | 6 min 20 s |
| Dec 25, 2026 | `fly launch --template`, development build | Sprite (Sprites 2) | | 4 min 14 s |
| Dec 25, 2026 | `fly launch --template`, development build | Sprite (Sprites 1) | | 9 min 18 s |
| Dec 18, 2026 | v0.5.37 | Sprite | | 14 min 38 s |

On Dec 25, on both, the password signed in and a wrong one was refused. A single link to a page that adds its text with JavaScript came in with that text, and the Bulk Link Scraper read a site's pages. Both still worked on Sprites 2 after a second run of the setup script, which took 32 s. A text file uploaded into a workspace.

On Sprites 1, a second run took 68 s and started a new web process and a new collector. An update from 1.20.0 to 1.21.0, run without `PUBLIC_URL`, took 2 min 8 s and did the same.

On Dec 18, the password from the setup signed in, and a wrong password was refused. An AI provider and key saved through the app's settings API, and a workspace, were still there after the Sprite slept and woke, and after the setup script ran again without the password, which restarted both services. A second run took 51 s.

The logo is [`frontend/src/media/logo/anything-llm-icon.png`](https://github.com/Mintplex-Labs/anything-llm/blob/05e3446c45084a31ae9dbcde3d7aab8cfea667c6/frontend/src/media/logo/anything-llm-icon.png) from the AnythingLLM repo, made smaller.
