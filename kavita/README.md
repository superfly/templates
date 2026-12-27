# Kavita

[Kavita](https://www.kavitareader.com) is a reading server for comics, manga and books. It lists your files as series with covers, opens them in a reader in the browser, and remembers each person's page. This template runs the official image, version 0.9.2.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on.
- **One volume:** 10 GB at `/kavita/config`. It holds the database, the covers, the backups and your files, in `/kavita/config/library`. Destroying the app destroys the volume and the books on it.
- **No secrets.** Kavita makes its own signing key on its first start.

## Monthly cost

About $8.20 in Ashburn (`iad`): $6.70 for the Machine and $1.50 for the 10 GB volume. Each extra GB is $0.15. Reading and downloading is outbound data, which is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and register. The first account is the admin. Until you do, anyone who opens the address can. After that, registration is closed.
2. Install [flyctl](https://docs.fly.io/flyctl/install) and copy your files: `fly ssh sftp put -R ./library /kavita/config/library -a <app>`. Inside `library`, use a folder for each kind, such as `Comics`, `Manga` and `Books`, and a folder for each series inside those. The remote folder must not exist yet.
3. Under **Settings > Libraries**, choose **Add Library**, pick the type, and choose its folder, such as `/kavita/config/library/Comics`. Wait until its books show up before you add the next library.

## Known limits

- **No upload in the browser.** Kavita reads a folder and never takes in books through its web page. Files come in with `fly ssh sftp`.
- **Libraries must be under `/kavita/config`.** That is the volume. Anything elsewhere is lost on the next deploy.
- **File names matter.** Kavita reads the series and number from the name or from the metadata in the file. A file directly in a library's folder, outside a series folder, is not picked up well. See [the scanner guide](https://wiki.kavitareader.com/guides/scanner/) and [naming your files](https://wiki.kavitareader.com/guides/scanner/managefiles/).
- **Kavita calls itself beta software** until version 1.0. Take a snapshot before each update.
- **Starting takes 15 to 50 seconds,** so the Machine stays on. Reading apps would give up on a stopped one.
- **One Machine only.** The database is SQLite on one volume.
- Not tested: Kobo sync, phone apps, email, Kavita+, a very large library, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://github.com/Kareadita/Kavita/releases) first.
- **Back up:** Kavita saves its database and settings every night. Copy them off with `fly ssh sftp get -R /kavita/config/backups`, and the books with `fly ssh sftp get -R /kavita/config/library`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Add a series later:** `fly ssh sftp put -R "./Series" "/kavita/config/library/Comics/Series"`. Kavita sees the new folder and lists it in about a minute.
- **More room:** `fly volumes extend <volume id> -s <size in GB>`. A Volume can grow but not shrink.
- **Add a person:** invite them under **Settings > Users**. Without email set up, Kavita shows a link that you send yourself.
- **Reading apps:** each person's OPDS address and key are under **Settings > Auth Keys / OPDS**. For a Kobo, set **Host Name** under **Settings > General** to `https://<app>.fly.dev` first, then follow [the Kobo guide](https://wiki.kavitareader.com/guides/features/kobo-sync/).
- **Usage data:** Kavita sends anonymous usage data to its makers. To stop it, turn off **Allow Anonymous Usage Collection** under **Settings > General**.

## Troubleshooting

- **A new library stays empty.** Another scan was running when you added it, and Kavita puts the second one off for 3 hours. Choose **Scan Library** in the library's menu when the first scan is done.
- **Books are gone after a deploy.** They were in a folder outside the volume. Keep every library under `/kavita/config/library`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.38 | `iad` | 48 s |

The first account became the admin, a second registration was refused, and a wrong password was refused. Two comics, two manga volumes, an EPUB and a PDF copied in with `sftp` showed up as series and opened. A visitor who wasn't signed in got a 401 for each. Everything stayed after a restart and a redeploy. With 10 clients loading comic pages at once for 25 seconds, all 1,716 requests worked and 300 MB stayed available. An upgrade from 0.9.1 kept the account and a library in Docker, not on Fly.io.

The logo is [`Logo/kavita.svg`](https://github.com/Kareadita/Kavita/blob/4eac603f61e17a9813dd26f0b5bdd5f519a1bd52/Logo/kavita.svg) from the Kavita repo.
