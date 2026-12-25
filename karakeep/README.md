# Karakeep

[Karakeep](https://github.com/karakeep-app/karakeep) saves links, notes and images in one place. For each link it fetches the page with a real browser and keeps its title, text, a screenshot and an archive, so the page stays readable after it changes or goes away. It has browser extensions and phone apps. This template runs the official image, version 0.36.0.

## What it creates

- **One Machine** (`shared-cpu-2x` with 1 GB) with two containers:
  - `web`: Karakeep, with its database and its workers.
  - `chrome`: Karakeep's own headless Chrome image, which the crawler uses at `127.0.0.1:9222`.
- The Machine stays on, so pages are fetched after you save them.
- **A 3 GB volume** at `/data` for the database, the screenshots and the archives.
- **One secret:** `NEXTAUTH_SECRET`, generated, which signs the sessions. `NEXTAUTH_URL` is set to the app's URL.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. **Do this now:** open `https://<app>.fly.dev/signup` and create your account. The first account is the admin. Until you turn sign-ups off, anyone who opens the URL can make one.
2. Turn sign-ups off. In the app's folder, add this line under `[env]` in `fly.toml`, then run `fly deploy`:

   ```toml
   DISABLE_SIGNUPS = "true"
   ```

3. Save a link from the home page, or install the browser extension and point it at `https://<app>.fly.dev`.

## Known limits

- **No search.** Karakeep's search needs Meilisearch, which this template leaves out.
- **No AI tags or summaries.** They need a model provider's key. See Update and back up.
- **The Chrome image has no version tag.** Karakeep publishes it only as `release`, so the template pins that tag's digest.
- **Two shared CPUs, and the Machine stays on.** With one CPU, Chrome timed out on long Wikipedia pages and some saves were never fetched. When the Machine stopped while idle, the fetches waiting in the queue stalled until the next visit. With two CPUs, 5 Wikipedia pages saved at once were all fetched in less than 3 minutes. 98 MB of memory stayed free.
- Not tested: the browser extension and phone apps, RSS feeds, an upgrade, and AI tags.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `fly ssh sftp get -R /data/assets --container web` for the saved files. For the database, open `fly ssh console --container web`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /data/db.db ".backup /data/backup.db"`. Fetch that file the same way, without `-R`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Lost admin password:** install `sqlite3` as for a backup, then run the reset command from the [Karakeep FAQ](https://docs.karakeep.com/administration/FAQ) on `/data/db.db`. It sets the password to `adminadmin`, so change it as soon as you sign in.
- **Use a long password.** Karakeep doesn't limit wrong ones in this setup.
- **Add people** under **Users** in the admin settings, and only people you trust: your server fetches any page they save.
- **Turn on AI tags with OpenAI:** run `fly secrets set --stage OPENAI_API_KEY=<key>`, add `{"env_var": "OPENAI_API_KEY", "name": "OPENAI_API_KEY"}` to the `web` container's `secrets`, and run `fly deploy`. The containers are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. A container gets only the secrets it lists. OpenAI bills your usage.
- **Keep a full copy of every new page:** set `CRAWLER_FULL_PAGE_ARCHIVE = "true"` under `[env]` in `fly.toml` and deploy.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `NEXTAUTH_URL` in `fly.toml` to the new address and deploy, so shared list and RSS links use it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 60 s |

The first account signed up and signed in, and a wrong password got 401. Saved links got their title, a screenshot and an archive from Chrome. With `DISABLE_SIGNUPS` set, a new sign-up got 403. The account and the bookmarks survived a restart and a redeploy.

The logo is [`logo-icon.svg`](https://github.com/karakeep-app/karakeep/blob/99bd9915f9c7fb946142244ef2562e68434a9024/apps/landing/public/icons/logo-icon.svg) from the Karakeep repo.
