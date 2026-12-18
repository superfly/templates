# DokuWiki

[DokuWiki](https://www.dokuwiki.org) is a wiki that keeps its pages, history and uploads in plain files, with no database. It has page history, access control and many plugins. This template runs the official image, release 2026-07-14d.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/storage`, for pages, uploads, settings, users and the plugins you add. Fly.io takes a snapshot each day and keeps it for 5 days.
- **No secrets.** The installer writes the admin and the settings to the volume.

## Monthly cost

About $2.34 in Ashburn (`iad`) when it runs all the time: $2.19 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/install.php` right after the deploy. Name the wiki, create the admin (the "superuser"), and choose who can read and edit. Until you do, anyone who opens the URL can, and becomes the admin. DokuWiki has no setting that does this for you.
2. After the installer, `install.php` refuses to run again.
3. Sign in, and open **Admin** to add users, plugins and templates.

## Known limits

- **One Machine only.** The wiki is in files on one volume, so a second Machine would be a separate wiki.
- **256 MB is the size,** the smallest there is. With 10 clients reading a page for 60 seconds, then 10 searching for 30 seconds, no request failed, and 125 MB of 210 MB stayed free.
- **The first visit after a quiet time waits** a few seconds while the Machine starts.
- **No email.** Password resets need a mail server, through the [SMTP plugin](https://www.dokuwiki.org/plugin:smtp).
- Not tested: an upgrade, plugins, and email.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 28 s |

The installer made the admin, then refused to run again. A page and the admin's session survived a restart and a redeploy.

The logo is [`data/media/wiki/dokuwiki.svg`](https://github.com/dokuwiki/dokuwiki/blob/d8f97ebcc93055567a9a9a4ecbb7c825a6230e64/data/media/wiki/dokuwiki.svg) from the DokuWiki repo.
