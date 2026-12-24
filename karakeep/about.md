Karakeep, previously Hoarder, is an open source bookmark manager you run yourself, under the AGPL-3.0 license. Save a link, note, image or PDF, and Karakeep fetches the page and keeps its title, a screenshot and the readable text. It suits anyone who wants a reading list on their own server.

## What you can do with Karakeep

- Save a page from the browser extension or the phone apps, and read it offline on iPhone or Android.
- Keep a full copy of a page that may disappear: choose Save a copy on the bookmark.
- Follow RSS feeds, and let rules sort what comes in.
- Share a list with other accounts, or publish it as a read-only link.
- Highlight passages, and reach your bookmarks from scripts through the API.

## Hosting Karakeep on Fly.io

Karakeep is a web app with background workers. It keeps bookmarks in SQLite and saved pages in a folder, and it needs a Chrome browser to load the pages you save.

This template runs Karakeep and Chrome as two containers on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and saved pages. Two parts are left out: search, which needs a Meilisearch server, and AI tags, which need a key from a provider such as OpenAI.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Create your account at `/signup` right away, because the first one is the admin. Karakeep doesn't limit wrong passwords here, so pick a long one.
2. Turn off sign-ups: add `DISABLE_SIGNUPS = "true"` under `[env]` in `fly.toml`, then run `fly deploy`. Add people later under Users in the admin settings.
3. Give accounts only to people you trust, because your server fetches any page they save.
4. Point the browser extension and the phone app at your app's address.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. For your own copy, run `fly ssh sftp get -R /data/assets --container web` for the saved files. For the database, open `fly ssh console --container web`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /data/db.db ".backup /data/backup.db"`. Fetch that file the same way, without `-R`.

## Why run Karakeep on Fly.io

- **Pages are fetched while you're away.** The Machine stays on, so a link saved from your phone doesn't wait for your next visit.
- **Chrome has no public address.** It runs in its own container next to Karakeep, inside the same Machine.
- **Your reading history is on an encrypted disk.** The Volume is encrypted at rest, and Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Can I import from Pocket, Omnivore or Chrome?

Yes. Karakeep imports Pocket, Omnivore and Linkwarden exports, and the HTML bookmarks file that Chrome and Firefox make. Look under Import / export in the settings.

### Does Karakeep keep a full copy of every page?

Not by default: it keeps the readable text and a screenshot. To save a full copy of each new page, set `CRAWLER_FULL_PAGE_ARCHIVE = "true"` under `[env]` in `fly.toml` and deploy.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `NEXTAUTH_URL` in `fly.toml` to the new address and deploy, so shared list and RSS links use it.

### I lost the admin password. How do I get back in?

Install `sqlite3` as in step 6, then run the reset command from the Karakeep FAQ on `/data/db.db`. It sets the password to `adminadmin`, so change it as soon as you sign in.

### How do I turn on AI tags?

For OpenAI, run `fly secrets set --stage OPENAI_API_KEY=<key>`. In `machine_config` in `fly.toml`, add `{"env_var": "OPENAI_API_KEY", "name": "OPENAI_API_KEY"}` to the `web` container's `secrets`, then run `fly deploy`. OpenAI bills your usage.

## Links

- [Karakeep website](https://karakeep.app)
- [Karakeep source on GitHub](https://github.com/karakeep-app/karakeep)
- [Karakeep docs](https://docs.karakeep.com)
- [Reset a lost password](https://docs.karakeep.com/administration/FAQ)
- [Karakeep settings](https://docs.karakeep.com/configuration/environment-variables)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
