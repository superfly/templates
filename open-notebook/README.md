# Open Notebook

[Open Notebook](https://www.open-notebook.ai) is a research notebook in the browser. You add sources such as PDFs, web pages, videos and notes, then chat with them, search them, write notes and make podcasts from them, with the AI models you pick. This template runs version 1.16.0, on a Sprite or on a Machine.

## Which target

| | Sprite (recommended) | Machine |
|---|---|---|
| Good for | One person | A group, and long imports |
| When nobody uses it | Sleeps | Stays on |
| Address | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users` | Public, behind the password page |

## What it creates

- **Sprite:** one Sprite that runs Open Notebook as four services: `http`, the web page; `api`; `worker`, which processes sources and podcasts; and `surrealdb`, the database. `sprite/setup.sh` installs SurrealDB 2.7.0 and `ffmpeg`. The app, the database and your sources are in `~/open-notebook`, about 1.7 GB after the install, and the generated secrets are in its `.env`.
- **Machine:** one `shared-cpu-2x` with 2 GB, always on, with two containers from official images: `app`, which is Open Notebook, and `surrealdb`, its database. One 3 GB volume at `/app/data` holds your sources, with the database in its `surrealdb` folder. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two generated secrets:** `OPEN_NOTEBOOK_ENCRYPTION_KEY`, which encrypts the API keys you save, and SurrealDB's password. SurrealDB listens only inside the Sprite or the Machine.

It asks for the password of the site, `OPEN_NOTEBOOK_PASSWORD`.

## Monthly cost

- **Sprite:** a few cents for each hour awake, and less than a cent a month asleep. Idle, Open Notebook uses about 600 MB of memory.
- **Machine:** about $13.84 in Ashburn (`iad`): $13.39 for the Machine and $0.45 for the volume.

Your AI provider bills its own usage.

## First sign-in

1. Open the address from the launch.
2. Sign in with the password from the launch. On a Machine, read it later with `fly ssh console -a <app> -C "printenv OPEN_NOTEBOOK_PASSWORD"`.
3. Open **Models**, add your AI provider's API key, then pick a language model and an embedding model.
4. Create a notebook and add a source.

## Known limits

- **One password for everyone.** Open Notebook has no user accounts. Anyone with the password can also add a web page from your organization's private network as a source. Nothing limits wrong guesses, so keep the generated password.
- **On a Machine, 2 GB is the size.** Five PDFs of 40 pages were read in about 35 seconds while 10 clients read the notebook, with about 800 MB free. At 1 GB the same load used all the memory, and the site stopped answering.
- **On a Machine, two background jobs run at a time** (`OPEN_NOTEBOOK_WORKER_MAX_TASKS`), such as reading a source or making a podcast, and the rest wait. With the default of five, the same PDFs left only about 200 MB free.
- **A source that is being read when the Machine restarts stays on "Processing".** Delete it and add it again.
- **One Machine only.** The database is on one volume.
- **Never change `OPEN_NOTEBOOK_ENCRYPTION_KEY` or `SURREAL_PASSWORD`.** The saved API keys need the first, and SurrealDB reads the second on its first start only.
- Not tested: a real answer from a model, podcasts, an upgrade on a Machine, moving data between a Sprite and a Machine, and adding sources on a Sprite.

## Update and back up

**On a Sprite**

- **Before an update,** run `fly sprites checkpoint create -o <org> -s <sprite>`. It saves the whole disk. `fly sprites checkpoint list -o <org> -s <sprite>` shows its ID, and `fly sprites restore -o <org> -s <sprite> <id>` goes back to it.
- **Update:** copy the setup script from this page into the Sprite as `setup.sh` (`fly sprites console -o <org> -s <sprite>` opens a shell), then run `VERSION=<version> bash setup.sh`. Without `VERSION`, it installs the version in the script. It checks out that release in place and keeps the data and settings.
- **Back up:** copy both parts to your computer while nobody uses the app: `fly sprites file pull -o <org> -s <sprite> -r open-notebook/data ./data` and `fly sprites file pull -o <org> -s <sprite> open-notebook/.env .`. The first holds the database and your files. The second holds `OPEN_NOTEBOOK_ENCRYPTION_KEY`: without it, the API keys that you saved can't be read.
- **Change the password:** edit `OPEN_NOTEBOOK_PASSWORD` in `~/open-notebook/.env` on the Sprite, then run `sprite-env services restart api`.

**On a Machine**

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows the snapshot. An older version may not read the updated data.
- **Update:** change Open Notebook's version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** the volume's daily snapshots, kept 5 days, hold the database and your files. Keep a private copy of the encryption key too: `fly ssh console -a <app> -C "printenv OPEN_NOTEBOOK_ENCRYPTION_KEY"` shows it.
- **Change the password:** run `fly secrets set OPEN_NOTEBOOK_PASSWORD=<new password> -a <app>`.

## Troubleshooting

- **On a Sprite, the page doesn't load.** `sprite-env services list` shows the four services and their state, and their logs are in `/.sprite/logs/services/`.

## Last tested

| Date | flyctl | Target | Region | Time to healthy |
|---|---|---|---|---|
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 2) | chosen by Sprites | 98 s, 2 s of it to create |
| Dec 30, 2026 | v0.5.44 | Sprite (Sprites 1) | chosen by Sprites | 3 min 12 s |
| Dec 24, 2026 | v0.5.34 | Machine | `iad` | 65 s |
| Dec 18, 2026 | v0.5.37 | Sprite | | 2 min 56 s |

On Sprites 2, the page sent the visitor to the password page, the API refused a request without the password, and it reported 1.16.0. A second run took 22 s and started all four services again. An update from 1.15.1 to 1.16.0 started a new API process that reported 1.16.0.

On Sprites 1, a second run took 78 s and started all four services again. A fresh run of 1.15.1 stops at `npm ci`, because the npm on Sprites 1 refuses a package address in that version's lockfile (`EALLOWREMOTE`), so an update from 1.15.1 was not tested there.

On the Machine, the API refused a wrong password, and the page signed in with the right one. A notebook, five PDFs and a saved API key survived a restart and a redeploy.

On the Sprite, the API answered 401 without the password and with a wrong one, and 200 with it. A notebook was still there after the Sprite slept and woke, and after the setup script ran again without the password, which restarted all four services. A second run took 57 s.

The logo is [`frontend/public/logo.svg`](https://github.com/lfnovo/open-notebook/blob/556f25b4ee6b84352105ab22d2cef45077a442db/frontend/public/logo.svg) from the Open Notebook repo.
