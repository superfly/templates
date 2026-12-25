# LibreTranslate

[LibreTranslate](https://libretranslate.com) is a translation API and web page that you run yourself. Its Argos Translate models run on your Machine, so your text goes to no outside service. This template runs the official image, v1.11.0, with English, Spanish, French, German, Portuguese, Italian, Chinese and Japanese.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts on the next request.
- **One volume:** 3 GB at `/home/libretranslate/.local`, for the language models and the API key database. The models download on the first start only.
- **No generated secrets.** You make API keys with `ltmanage` after the deploy.

## Monthly cost

At most $13.84 in Ashburn (`iad`): $13.39 for the Machine if it runs all month, and $0.45 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.55 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

LibreTranslate has no accounts. Every request needs an API key, the web page included.

1. Make a key: `fly ssh console -a <app> -C "ltmanage keys add 120"`. The number is the requests a minute that the key allows. List keys with `ltmanage keys`, and remove one with `ltmanage keys remove <key>`.
2. Open `https://<app>.fly.dev`. The first start downloads the models and takes about 3 minutes. Choose the key icon at the top and paste the key.
3. From your apps, send the key as `api_key`: `curl -X POST https://<app>.fly.dev/translate -H "Content-Type: application/json" -d '{"q":"Hello","source":"en","target":"es","api_key":"<key>"}'`

## Known limits

- **Without a key, every request is refused,** and the page shows LibreTranslate's "temporarily limited to users with a valid API key" notice. `LT_UNDER_ATTACK = "true"` does that; it is the only setting that requires a key for the web page too.
- **Eight languages.** Change `LT_LOAD_ONLY` in `fly.toml` and deploy to add more. Each pair adds download time, disk and memory.
- **2 GB is the size.** It served 10 clients translating a sentence for a minute, 1,420 translations and none failed, with 1 GB free. At 1 GB the same load passed with 30 MB free, too little to add languages.
- **The first request after a quiet spell waits** while the Machine starts and loads the models.
- **One Machine only.** The key database is SQLite on one volume.
- Not tested: file translation, more languages, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up the API keys:** the models can download again, so only the key database matters. With the app open, run `fly ssh sftp get /home/libretranslate/.local/db/api_keys.db`. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Add a language:** add its code to `LT_LOAD_ONLY`, set `LT_UPDATE_MODELS = "true"` under `[env]`, and deploy. Without the second setting, LibreTranslate downloads nothing new. Remove it once the language shows up.
- **API keys:** make one for each app or person, so you can remove one alone. The limit is rough, because four worker processes count separately. Open the app first: `fly ssh` needs a running Machine.
- **Call the API from your server.** Visitors can read a key that is in a web page's code.

## Troubleshooting

- **`Please contact the server operator to get an API key`.** The request had no key. Make one with `ltmanage keys add`, and send it as `api_key`.
- **`Invalid API key`.** The key isn't in the database. List the keys with `fly ssh console -a <app> -C "ltmanage keys"`.
- **The health check fails for the first few minutes.** The models are downloading. The check allows 10 minutes.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 3 min 11 s, with the model download |

A request without a key and one with a wrong key were refused; a key from `ltmanage` translated. The key and the models survived a restart and a redeploy. The image's digest is the one Fly.io resolved for the tag.

The logo is [`libretranslate/static/icon.svg`](https://github.com/LibreTranslate/LibreTranslate/blob/9ea7a9939fc60d329465ca49f7870123f0cc57d0/libretranslate/static/icon.svg) from the LibreTranslate repo, with its white fill made black, so it shows on a white page.
