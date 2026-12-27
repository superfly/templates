# Paperless-ngx

[Paperless-ngx](https://docs.paperless-ngx.com) turns scans, PDFs and email attachments into an archive you can search. It reads the text on each page with OCR and files each document by sender, type and tag. This template runs the official image, version 3.6.3.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. The image runs as a container, because its process manager (s6-overlay) must be process 1.
- **One volume:** 5 GB at `/data`, for your documents (`/data/media`), and the SQLite database and the search index (`/data/data`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Upstash Redis database** on the pay-as-you-go plan, with eviction off, for the queue of background jobs.
- **Two generated secrets:** the admin password and `PAPERLESS_SECRET_KEY`, which signs sessions.

Destroying the app deletes the volume and your documents. It leaves the Redis database, which you destroy with `fly redis destroy`.

## Monthly cost

About $14.14 in Ashburn (`iad`), plus Redis use: $13.39 for the Machine and $0.75 for the 5 GB volume. Each extra GB is $0.15. Redis costs $0.20 per 100,000 commands, which is about $3 to $6 a month when nobody uses the app. Outbound data is extra.

## First sign-in

1. Save the admin password from the deploy's steps. Read it later with `fly ssh console -a <app> -C "printenv PAPERLESS_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`.
3. Drag a PDF or a photo of a document into the page. After it is processed, search for a word that is on it.
4. To read mail, open **Mail**, add an account, then add a rule that says which messages to import.

## Known limits

- **SQLite, not Postgres.** The database is on the same volume as the documents, so one snapshot holds both. SQLite is Paperless-ngx's own default. Its docs recommend PostgreSQL for many users.
- **OCR starts with English, German, Italian, Spanish and French.** English is the one in use. For another of these, add `PAPERLESS_OCR_LANGUAGE = "deu+eng"` under `[env]` in `fly.toml` and run `fly deploy`. For any other language, also add `PAPERLESS_OCR_LANGUAGES = "pol"`, which installs it at each start.
- **Word, Excel and `.eml` files need two more services.** Tika and Gotenberg aren't in this template. PDFs, images and plain text work.
- **No shared scanner folder.** The folder that Paperless-ngx watches is `/data/consume` on the Machine. A scanner can send documents by email or through the API.
- **AI suggestions and document chat are off.** They need a model provider, and they send your documents' text to it. Turn them on with the `PAPERLESS_AI_*` settings in the app's docs.
- **A changed secret doesn't change the password.** `PAPERLESS_ADMIN_PASSWORD` only sets the first one. Change it in the app, under **My Profile**.
- **One Machine only.** The documents and the database are on one volume. A restart takes 1 to 3 minutes. It is slowest right after a lot of OCR or an export, when the shared CPU has no burst left.
- Not tested: mail import, other OCR languages, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version changes the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep a copy of your own.** Snapshots last 5 days. Run `fly ssh console -a <app> -C "document_exporter /usr/src/paperless/export"`, then `fly ssh sftp get -a <app> -R /usr/src/paperless/export export`. The first command writes every document with its tags and dates to a folder outside the volume, and the second one copies the folder to your computer. Paperless-ngx can import it into the same version only. For a very large archive, use the snapshots: that folder is on the Machine's own small disk.
- **More space:** `fly volumes extend <volume id> -s <GB> -a <app>`.
- **Your own domain:** run `fly certs add <domain> -a <app>`, point its DNS at the app, add `PAPERLESS_URL = "https://<domain>"` under `[env]` in `fly.toml`, and run `fly deploy`. Without it, sign-in fails on the new address.

## Troubleshooting

- **`No sanity check tasks found` on the status page** is normal on a new app. It goes away when the first weekly check has run. To check your files sooner, run `fly ssh console -a <app> -C "document_sanity_checker"`. It prints the result, and the mark stays until the weekly check.
- **`s6-overlay-suexec: fatal: can only run as pid 1` in the logs.** The image isn't running as a container. Keep `machine_config` in `fly.toml`.
- **"Bad Request (400)" on your own domain.** `PAPERLESS_URL` still holds the old address.
- **A document has no text, or wrong letters.** The scan is in a language that OCR isn't set to. Set `PAPERLESS_OCR_LANGUAGE`, as above, then reprocess the document from its **Actions** menu.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 15 s |

The admin signed in with the generated password. A scanned PDF with no text layer was uploaded in the browser, and 16 seconds later a search for a name on the page found it. The document survived a redeploy, and a restart of the first test app, which used the fixed Redis plan. The document exporter wrote the files, and they were copied off the Machine. 10 visitors at once on the sign-in page for 40 seconds gave no errors, with 1.1 GB free.

Idle, Paperless-ngx sent 24 and 52 Redis commands in two samples of 45 seconds.

The logo is [`docs/assets/logo_leaf.svg`](https://github.com/paperless-ngx/paperless-ngx/blob/fbadc2e1b8c34f80b48be0766cae7168e0e8ec24/docs/assets/logo_leaf.svg) from the Paperless-ngx repo.
