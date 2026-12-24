# Open Notebook

[Open Notebook](https://www.open-notebook.ai) is a research notebook in the browser. You add sources such as PDFs, web pages, videos and notes, then chat with them, search them, write notes and make podcasts from them, with the AI models you pick. This template installs version 1.16.0 on a Sprite.

## Why a Sprite

Open Notebook keeps its data in two fixed folders: the app's `data` folder and the folder of its SurrealDB database. No setting moves both to one place. A Machine can mount only one volume, and its root disk resets on every stop, so one of the two would not last. A Sprite keeps its whole disk, so this template runs on a Sprite.

## What it creates

One Sprite that runs Open Notebook as four services: `http`, the web page; `api`; `worker`, which processes sources and podcasts; and `surrealdb`, the database. The app, the database and your sources are in `~/open-notebook`, about 1.7 GB after the install. Only your organization's admins can open the Sprite's address, and Open Notebook asks for its own password too.

The setup script installs SurrealDB 2.7.0 and `ffmpeg`. It makes `OPEN_NOTEBOOK_ENCRYPTION_KEY`, which encrypts the API keys you save, and a SurrealDB password, and keeps them in `~/open-notebook/.env`. SurrealDB listens only inside the Sprite. It asks for the password of the site, `OPEN_NOTEBOOK_PASSWORD`.

## Monthly cost

A few cents for each hour awake, and less than a cent a month asleep. Idle, Open Notebook uses about 600 MB of memory. Your AI provider bills its own usage.

## First sign-in

1. Open the Sprite's address.
2. Sign in with the password from the launch.
3. Open **Models**, add your AI provider's API key, then pick a language model and an embedding model.
4. Create a notebook and add a source.

## Known limits

- **One password for everyone.** Open Notebook has no user accounts.
- Not tested: adding sources, a real answer from a model, podcasts, and an upgrade.

## Update and back up

- **Before an update,** run `fly sprites checkpoint create -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -s <sprite>` shows its ID, and `fly sprites restore -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It checks out that release in place and keeps the data and settings.
- **Back up:** copy both parts to your computer while nobody uses the app: `fly sprites file pull -s <sprite> -r open-notebook/data ./data` and `fly sprites file pull -s <sprite> open-notebook/.env .`. The first holds the database and your files. The second holds `OPEN_NOTEBOOK_ENCRYPTION_KEY`: without it, the API keys that you saved can't be read.
- **Change the password:** edit `OPEN_NOTEBOOK_PASSWORD` in `~/open-notebook/.env` on the Sprite, then run `sprite-env services restart api`.
- **Let your organization in:** run `fly sprites config update <sprite> --url-auth sprite --private-access org_users`. Before that, only the organization's admins can open the address.

## Troubleshooting

- **The page doesn't load.** On the Sprite, `sprite-env services list` shows the four services and their state, and their logs are in `/.sprite/logs/services/`.

## Last tested

| Date | flyctl | Target | Region | Time to healthy |
|---|---|---|---|---|
| Dec 18, 2026 | v0.5.37 | Sprite | | 2 min 56 s |

The API answered 401 without the password and with a wrong one, and 200 with it. A notebook was still there after the Sprite slept and woke, and after the setup script ran again without the password, which restarted all four services. A second run took 57 s.

The logo is [`frontend/public/logo.svg`](https://github.com/lfnovo/open-notebook/blob/556f25b4ee6b84352105ab22d2cef45077a442db/frontend/public/logo.svg) from the Open Notebook repo.
