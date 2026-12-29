# Calibre-Web Automated

[Calibre-Web Automated](https://calibre-web-automated.org) is an ebook server built on Calibre and Calibre-Web. It imports each book you give it, converts it if needed, fetches its details and cover, and hands it to your browser, e-reader or reading app. This template runs the project's official image, version 5.0.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 10 GB at `/config`. It holds the settings and accounts, the library (`/config/library`), the folder for new books (`/config/ingest`) and copies of the files you import (`/config/processed_books`). Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the books on it.
- **No secrets.** The app makes its own key on its first start.

## Monthly cost

About $8.20 in Ashburn (`iad`): $6.70 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Downloading books is outbound data, which is extra.

## First sign-in

1. Open `https://<app>.fly.dev/settings` right after the deploy and sign in as `admin` with the password `admin123`.
2. Under **Password**, set your own. It needs at least 8 characters, with a lowercase letter, an uppercase letter, a number and a symbol. Until you change it, anyone who knows the default login can sign in.
3. Choose **Upload books** and drag in your first book.

## Add books

- **In the browser:** open **Upload books** and drag files in.
- **From a folder on your computer:** install [flyctl](https://docs.fly.io/flyctl/install) and run `fly ssh sftp put ./book.epub /config/ingest/book.epub -a <app>`. The app imports the file, then removes it from `ingest`.

Books become EPUB unless you choose another format under **Settings > Import**. PDFs stay PDFs.

## Known limits

- **Keep every folder under `/config`.** That is the volume. A library made anywhere else is lost on the next deploy.
- **Imported books take up space more than once.** The app keeps a copy of each file it imports, converts or repairs in `/config/processed_books`, for good. To clear them, set **Delete backups after** under **Settings > Import**.
- **Anyone can use up the sign-in attempts for a name.** The app allows 3 tries a minute and 40 a day for each user name, from all visitors together. `fly apps restart <app>` clears the count.
- **1 GB is the size.** At 512 MB, converting one long novel stopped the app from answering.
- **One Machine only.** The databases are SQLite on one volume.
- Not tested: sync with a Kobo or KOReader, sending to a Kindle, email, sign-in with another provider, an existing Calibre library, a very large library, and an update.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the databases, and the old image doesn't change them back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/crocodilestick/Calibre-Web-Automated/releases) first, and keep the `CWA_` lines under `[env]`: they put the library on the volume.
- **Back up:** copy the whole volume with `fly ssh sftp get -R /config`. It holds the library, the accounts and the settings. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Add a person:** **Settings > Users > Add user**. From the second adult on, everyone gets a library of their own.
- **E-readers and reading apps:** an admin turns on Kobo sync under **Settings > Kobo** and KOReader sync under **Settings > KOReader**. The OPDS address for other apps is `https://<app>.fly.dev/opds`.
- **The daily version check** asks the project's server for the newest version and adds one to its count of installs. To stop it, turn off **Check for new versions every day** under **Settings > Updates**.

## Troubleshooting

- **"Please wait one minute before the next login".** Someone used up the tries for that name. Wait a minute. If it stays, the day's 40 tries are gone: run `fly apps restart <app>`.
- **You forgot the admin password.** Run `fly ssh console -a <app> -C "python3 /app/calibre-web-automated/cps.py -p /config/app.db -s 'admin:<new password>'"`. The new one must meet the password rules above.
- **A book doesn't show up.** For an upload, open **Tasks** in the sidebar, which says why it failed. For a file you copied in, run `fly logs -a <app>`. The app keeps a failed file in `/config/processed_books/failed`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.41 | `iad` | 65 s |

The default login worked once, and stopped working after the password change. A weak new password and a wrong password were refused. An EPUB copied into `/config/ingest` was in the library 9 seconds after the copy began, and a MOBI uploaded in the browser became an EPUB in 6 seconds. The books, the new password and a changed site title stayed after a restart and a redeploy. A conversion that a redeploy cut off started again and finished. A signed-out visitor got no list of books. With 10 clients loading the list and 5 loading a cover for 30 seconds, no request got an error and 464 MB stayed available. The backup and password commands above were run.

`CWA_INIT_SCRIPTS = "bash"` picks the image's older start-up scripts. With the default ones, version 5.0.0 doesn't start on an empty volume, because it looks for `/config/library` before anything makes it. Test a new version on an empty volume without this line and with `CWA_INGEST_DIR = "/config/ingest"`. If it starts, both workarounds can go.

The logo is [`README_images/cwa-logo-round-light.svg`](https://github.com/crocodilestick/Calibre-Web-Automated/blob/d2f5c367edb0f29c69f4528a66ba12caa9d4c480/README_images/cwa-logo-round-light.svg) from the Calibre-Web Automated repo, which is under the [GPL-3.0](https://github.com/crocodilestick/Calibre-Web-Automated/blob/d2f5c367edb0f29c69f4528a66ba12caa9d4c480/LICENSE) license.
