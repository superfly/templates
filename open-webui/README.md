# Open WebUI

[Open WebUI](https://openwebui.com) is a chat site for AI models that you run yourself. It works with any provider that has an OpenAI-style API. This template runs v0.14.3, on a Machine or on a Sprite.

## Which target

| | Machine (recommended) | Sprite |
|---|---|---|
| Good for | A group, or scheduled automations | One person |
| When nobody uses it | Stays on | Sleeps, and wakes in about 3 seconds |
| Address | Public, behind the sign-in page | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users` |

## What it creates

- **Machine:** one `shared-cpu-1x` with 1 GB, always on, from the official image. A 1 GB volume at `/data` holds the accounts, chats and uploads.
- **Sprite:** one Sprite at the default size, with the same version as a service. `sprite/setup.sh` downloads Open WebUI already installed, as one read-only file from a public Tigris bucket, and checks its SHA-256. If it can't use the file, it installs Open WebUI from PyPI, which takes longer. Fly.io makes the file from the official package, unchanged, except that the script gets one audio library (`av`) from PyPI. Open WebUI's own team doesn't make it.
- **One generated secret:** `WEBUI_SECRET_KEY`, which keeps people signed in after a deploy.

It asks for the admin's email and password, the AI provider and its API key.

## Monthly cost

- **Machine:** about $6.85 in Ashburn (`iad`): $6.70 for the Machine and $0.15 for the volume.
- **Sprite:** about 3 cents for each hour awake, and less than a cent a month asleep. It is cheaper than the Machine below about 7 hours awake a day. Always awake, it is about $24.

The AI provider bills its own usage.

## First sign-in

1. Open the app's URL and sign in with the admin email and password from the deploy.
2. Pick a model and say hello. If you gave no API key, add one in the admin settings first.
3. Sign-up is off. To let other people in, turn it on in the admin settings.

## Known limits

- **The launch settings count on the first start only.** After that, change the password, the API key and the provider in Open WebUI's own settings. `fly secrets set` has no effect on them.
- **The password has a limit of 72 bytes.** With a longer one, the app starts with no admin, and the first person to sign up becomes the admin.
- **Large documents are slow.** A 1.5 MB text file took more than 5 minutes on the Machine. A `shared-cpu-2x` with 2 GB costs $13.54 a month with the volume, and restarts faster after a large file.
- **One Machine only.** The data is in SQLite on one volume.
- **The `slim` image doesn't fit.** Its document search needs a separate vector database.
- **A script that signs in must not look like a browser.** Open WebUI gives a browser cookies in place of a token, and refuses a sign-in that sends `Sec-Fetch` headers with no matching `Origin`, as `fetch` in Node.js does. `curl` gets a token.
- Not tested: a real answer from a model. The tests used a placeholder key.

## Update and back up

- **After you launch a Machine from the dashboard,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. An update can change the database, and an older version can't read it afterwards.
- **Update the Machine:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Update the Sprite:** download this template's newest [`setup.sh`](https://github.com/superfly/templates/blob/main/open-webui/sprite/setup.sh) and run `fly sprites exec -o <org> -s <name> --file setup.sh:/home/sprite/setup.sh -- bash /home/sprite/setup.sh`. It makes a checkpoint, downloads the new version while the old one runs, then switches. Open WebUI is down for about half a minute, and the old version is deleted when the new one runs. If the new version doesn't start within 5 minutes, the old one runs again with its data from before the update.
- **Go back after an update on a Sprite:** `fly sprites checkpoint list -o <org> -s <name>` shows the ID of the checkpoint `Before Open WebUI <version>`, and `fly sprites restore -o <org> -s <name> <checkpoint ID>` returns the whole Sprite to it. What you did after the update is lost.
- **Back up:** a full backup is the data folder on the volume plus `WEBUI_SECRET_KEY`. The provider's API key is in the database as plain text, so keep copies private. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Set `CORS_ALLOW_ORIGIN` in `fly.toml` to the new address and deploy, then change the WebUI URL in the admin settings.
- **Another provider:** under Connections in the admin settings, add `https://api.anthropic.com/v1` for Anthropic, or any OpenAI-style URL. For Ollama, turn on Ollama there first, then add its URL.
- **Faster document uploads:** under Settings > Documents, set the embedding engine to OpenAI, then reindex your knowledge. The default one runs on the Machine's CPU.
- **A lost admin password:** the launch password does nothing after the first start. [Open WebUI's sign-in guide](https://docs.openwebui.com/troubleshooting/sign-in) shows how to write a new one to the database.

## Troubleshooting

- **The deploy is green, but the admin can't sign in.** The app refused the email or the password on its first start. Destroy the app and deploy again at once, because anyone can sign up as the admin.
- **The first start never ends.** `RAG_EMBEDDING_MODEL_AUTO_UPDATE = "false"` is missing from `[env]`. Without it, the app downloads its search model at each start.
- **A document stays at "processing".** A restart interrupted it. Upload it again.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 24, 2026 | v0.5.38 | `iad` | 1 min 57 s |
| Sprite (Sprites 2) | Dec 25, 2026 | v0.5.42 | chosen by Sprites | 34 s to 39 s (six runs) |
| Sprite (Sprites 1) | Dec 25, 2026 | v0.5.42 | chosen by Sprites | 38 s to 58 s, and 95 s on a slow disk (six runs) |
| Sprite (Sprites 2), installed without the image | Dec 25, 2026 | v0.5.42 | chosen by Sprites | 72 s to 80 s (three runs) |
| Sprite (Sprites 1), installed without the image | Dec 25, 2026 | v0.5.42 | chosen by Sprites | 111 s to 114 s (three runs) |
| Machine | Dec 17, 2026 | v0.5.36 | `iad` | 1 min 49 s |

On both targets, the admin signed in with the email and password from the launch, and a wrong password and a stranger's sign-up were refused. A chat survived a restart, a redeploy and an upgrade from v0.14.0. On the Machine, an uploaded file did too, and 10 readers at once for a minute gave no errors, with about 170 MB free. On the Sprite, the first page after sleep took 0.35 s. An update from v0.13.5 kept the notes, the document search and the sign-in, with Open WebUI down for 17 to 26 s. An update to a version that couldn't start went back to v0.14.3 by itself, with its data.

After these tests, the setup script changed: it now restarts the service after it creates it, and is ready only when a new process answers. That change has not run on a Sprite yet.

The logo is [`static/static/logo.png`](https://github.com/open-webui/open-webui/blob/b659b534d4ea8aa473ff28afa1ff2a4ce6c22ddf/static/static/logo.png) from the Open WebUI repo.
