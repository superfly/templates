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
- **No AI tags or summaries.** They need a model provider's key. To add OpenAI, run `fly secrets set OPENAI_API_KEY=<key> -a <app>`, add `{ "env_var": "OPENAI_API_KEY", "name": "OPENAI_API_KEY" }` to the `web` container's `secrets` in `containers.json`, and run `fly deploy`. A container gets only the secrets it lists.
- **The Chrome image has no version tag.** Karakeep publishes it only as `release`, so the template pins that tag's digest.
- **Two shared CPUs, and the Machine stays on.** With one CPU, Chrome timed out on long Wikipedia pages and some saves were never fetched. When the Machine stopped while idle, the fetches waiting in the queue stalled until the next visit. With two CPUs, 5 Wikipedia pages saved at once were all fetched in less than 3 minutes. 98 MB of memory stayed free.
- Not tested: the browser extension and phone apps, RSS feeds, an upgrade, and AI tags.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 60 s |

The first account signed up and signed in, and a wrong password got 401. Saved links got their title, a screenshot and an archive from Chrome. With `DISABLE_SIGNUPS` set, a new sign-up got 403. The account and the bookmarks survived a restart and a redeploy.

The logo is [`logo-icon.svg`](https://github.com/karakeep-app/karakeep/blob/99bd9915f9c7fb946142244ef2562e68434a9024/apps/landing/public/icons/logo-icon.svg) from the Karakeep repo.
