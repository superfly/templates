LibreTranslate is an open source translation API with a web page of its own, under the AGPL. Its models run on your server, so your text isn't sent to a service such as Google Translate or Microsoft's Azure Translator. The template starts with English, Spanish, French, German, Portuguese, Italian, Chinese and Japanese.

## What you can do with LibreTranslate

- Translate text or HTML from your own code. With HTML, the tags stay in place.
- Detect the language of a text, or set the source to `auto` and translate it in one request.
- Keep product names and terms consistent with a glossary that you send with the request.
- Translate whole files, such as PDFs, Microsoft Word documents and SRT subtitles.
- Add machine translation to Mastodon or Weblate, which both have a LibreTranslate setting.

## Hosting LibreTranslate on Fly.io

LibreTranslate is a Python app that loads a model for each language pair into memory. Most models go to or from English, so French to German passes through English on the way. API keys are in a small SQLite database.

This template runs LibreTranslate on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the models and the API keys. The first start downloads the models, which takes a few minutes. Later, the first request starts the Machine and waits for the models to load.

Anyone can open the web page, but neither the page nor the API translates without an API key. You make the keys yourself.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app, so the Machine runs. Then make a key with `fly ssh console -C "ltmanage keys add 120"`. The number is a rough limit of requests a minute, because four worker processes count separately.
2. On the web page, choose the key icon at the top and paste the key. Your browser remembers it.
3. From your app, send the key as `api_key` in a POST request to `/translate`, with `q`, `source` and `target`. Call it from your server, because visitors can read a key in a page's code.
4. Give each app or person their own key. Run `ltmanage keys` the same way to list them, and `ltmanage keys remove <key>` to remove one.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run LibreTranslate on Fly.io

- **The text stays on your Machine.** The models translate it there, in the region you pick.
- **You don't pay for CPU and memory between translations.** The Machine stops when no requests come in. The Volume is always billed, and it keeps the models from downloading at every start.
- **The API keys are encrypted at rest,** because the Volume that holds their database is.

## Questions

### How do I add a language to LibreTranslate?

In `fly.toml`, add the language's code to `LT_LOAD_ONLY` and set `LT_UPDATE_MODELS = "true"` under `[env]`, then run `fly deploy`. Without the second setting, LibreTranslate downloads nothing new. Remove that setting once the language shows up. More languages need more memory and disk.

### Why does LibreTranslate tell me to contact the server operator?

The request had no API key. On your own LibreTranslate, the operator is you: make a key with `ltmanage keys add`, then send it as `api_key` or paste it on the web page.

### What should I back up in LibreTranslate?

The API key database, because the models can be downloaded again. While the Machine runs, copy it with `fly ssh sftp get /home/libretranslate/.local/db/api_keys.db`. Fly.io also keeps daily snapshots of the Volume for 5 days, which aren't a main backup.

### Is LibreTranslate free?

The software is free, and Fly.io bills the Machine and the Volume. The paid API on libretranslate.com is separate, and its keys don't work here.

## Links

- [LibreTranslate website](https://libretranslate.com)
- [LibreTranslate source on GitHub](https://github.com/LibreTranslate/LibreTranslate)
- [LibreTranslate docs](https://docs.libretranslate.com)
- [Use the API](https://docs.libretranslate.com/guides/api_usage/)
- [Manage API keys](https://docs.libretranslate.com/guides/manage_api_keys/)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
