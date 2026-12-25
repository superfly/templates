# Linkwarden

[Linkwarden](https://linkwarden.app) is a bookmark manager that keeps a copy of every page you save. This template runs the official image, version 2.18.0.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. It runs the website, the worker and the headless browser that captures pages.
- **One volume:** 1 GB at `/data/data`, for screenshots, PDFs and page copies. It grows by 1 GB when it is 80% full, up to 20 GB.
- **One Managed Postgres cluster** on the Developer plan, for links, tags, highlights and accounts.
- **One generated secret:** `AUTH_SECRET`, which signs sessions and encrypts API keys.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $17.54 in Ashburn (`iad`): $13.39 for the Machine, $0.15 for the volume and $4 for Postgres. Each GB the volume grows adds $0.15. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account, with a username and a password. The first account is the admin.
2. Close sign-ups. Until you do, anyone who opens the URL can make an account:

   ```
   fly secrets set NEXT_PUBLIC_DISABLE_REGISTRATION=true -a <app>
   ```

3. Save a link. Its screenshot, PDF and copies appear when the worker has captured the page, usually in less than a minute.

To add people after that, sign in as the admin and add them under User Administration.

## Known limits

- **2 GB is the smallest size.** With 1 GB, six pages saved at once left about 60 MB free and a health check failed.
- **Heavy pages take minutes.** Several news sites saved at once each took a few minutes, and some sites refuse a headless browser, so a format can be missing. Open the link and choose to preserve it again, or upload a screenshot from your browser with the extension.
- **Search covers names, addresses, descriptions and tags.** Search inside the saved text needs a Meilisearch server, which this template doesn't create. Set `MEILI_HOST` and `MEILI_MASTER_KEY` when you have one.
- **AI tags are off** until you set a provider's key and model, such as `OPENAI_API_KEY` and `OPENAI_MODEL`.
- **No email.** People sign in with a username, and nobody can reset a forgotten password until you add `EMAIL_FROM`, `EMAIL_SERVER` and `NEXT_PUBLIC_EMAIL_PROVIDER=true`.
- **Default limits:** 30,000 links and 20 RSS feeds for each person. Change `MAX_LINKS_PER_USER` and `RSS_SUBSCRIPTION_LIMIT_PER_USER`.
- **One Machine only,** because the saved pages are on its volume.
- Not tested: the phone apps, the browser extension, RSS feeds, imports, AI tags and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update,** in two places. The database: `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The saved pages: `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Linkwarden changes its database when the new version starts.
- **Keep copies of your own:** the Developer plan keeps its daily backup for one day, and volume snapshots are kept for 5 days. Export your links from Settings, and copy the saved pages with `fly ssh sftp get -R /data/data`.
- **Keep the secret:** `fly ssh console -C "printenv AUTH_SECRET"`. With another one, everybody signs in again and API keys stop working.
- **More than 20 GB:** raise `auto_extend_size_limit` in `fly.toml` and deploy. Three light pages used 9 MB, and nine with five heavy news and product pages used 124 MB.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `AUTH_URL` in `fly.toml` and deploy.

## Troubleshooting

- **`Registration is disabled.` when you add an account.** Sign-ups are closed. Add the person as the admin, or set `NEXT_PUBLIC_DISABLE_REGISTRATION=false` for a moment.
- **Sign-in goes to the wrong address.** `AUTH_URL` must be the address in your browser, such as `https://<app>.fly.dev`, with nothing after it.
- **A saved page has no screenshot or PDF.** The page was too heavy or refused the browser. The worker's lines in `fly logs -a <app>` say which.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 1 min 46 s |

Three pages saved together had a screenshot, a PDF, a reader copy and an HTML copy within 30 seconds. The account, the links and the saved copies survived two redeploys. After the sign-up command, a new account was refused. The time to healthy was measured on `shared-cpu-1x` with 2 GB; the Machine then moved to two shared CPUs, because heavy pages were slow on one.

The logo is [`assets/logo.png`](https://github.com/linkwarden/linkwarden/blob/df7b309f7459cc996e2df457135634b36b39262a/assets/logo.png) from the Linkwarden repo.
