Gotenberg is an open source API that makes PDFs. It puts Chromium and LibreOffice behind plain HTTP requests: your app uploads HTML, Markdown or an Office file, or sends a URL, and gets a PDF back. Any language that can post a form can use it, with no PDF library to install. It has the MIT license.

## What you can do with Gotenberg

- Make invoices, tickets and reports from your own HTML and CSS.
- Convert Microsoft Word, Excel and PowerPoint files, and OpenDocument files, to PDF.
- Merge, split, stamp, encrypt or fill in PDFs that you already have.
- Produce PDF/A files for archives and PDF/UA files for accessibility.

## Hosting Gotenberg on Fly.io

Gotenberg is one server that starts Chromium for web pages and LibreOffice for Office files. It has no accounts and no web page. LibreOffice converts one document at a time, and the others wait their turn.

This template runs Gotenberg on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The first call starts the Machine. The first conversion after that is slower, because Chromium or LibreOffice has to start too.

Every conversion needs the user name `gotenberg` and a password that the launch generates and keeps as an encrypted secret. Only `/health` answers without them. Whoever has the password can use every route, and make Gotenberg fetch URLs, so keep it on your server.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `https://<app>.fly.dev/health`, so the Machine runs. Then print the password with `fly ssh console -C "printenv GOTENBERG_API_BASIC_AUTH_PASSWORD"`.
2. Make a first PDF: `curl -u gotenberg:<password> -F url=https://example.com -o page.pdf https://<app>.fly.dev/forms/chromium/convert/url`.
3. For your own HTML, upload it as `index.html` to `/forms/chromium/convert/html`, together with its images and styles. Link to them by file name alone, with no folders.
4. If your users choose what gets converted, close the other ways to your private network. The template stops Chromium from opening private addresses, but not file downloads or webhooks. Set `API_DOWNLOAD_FROM_DENY_PRIVATE_IPS`, `WEBHOOK_DENY_PRIVATE_IPS`, `LIBREOFFICE_DENY_PRIVATE_IPS` and `PDF_DENY_PRIVATE_IPS` to `"true"` under `[env]` in `fly.toml`, then run `fly deploy`. The first two also refuse your own private apps.
5. Don't convert Office files from people you don't trust until you run a release that fixes [GHSA-84jm-m229-j23p](https://github.com/gotenberg/gotenberg/security/advisories/GHSA-84jm-m229-j23p). A crafted spreadsheet, even one renamed to `.docx`, can run code in the container. `LIBREOFFICE_RESTART_AFTER = "1"` under `[env]` blocks the known exploit, not the flaw. If you convert only HTML, set `LIBREOFFICE_DISABLE_ROUTES = "true"`.
6. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. Nothing on the Machine needs a backup.

## Why run Gotenberg on Fly.io

- **A bad document can't take your app down.** Chromium and LibreOffice have their own VM and memory, away from the app that calls them.
- **You don't pay for CPU and memory between PDFs.** The Machine stops when no requests come in, and month-end invoices start it again.
- **Uploads leave nothing behind to clean up.** Gotenberg deletes each request's files, and the template has no Volume that could fill up.

## Questions

### Why does my Gotenberg PDF look different from the original?

Usually a font is missing. Gotenberg uses the fonts in its image, and a substitute has other widths, so lines and pages break in other places. For HTML, upload the font with the page and load it with `@font-face`. For Office files, build your own image from Gotenberg's with your fonts added.

### How much memory does Gotenberg need?

Gotenberg's docs ask for at least 512 MB, and Office files with many photos need much more. LibreOffice opens each picture at full size, so a deck of 40 camera photos needs about 2 GB. Raise `memory` under `[[vm]]` in `fly.toml`.

### Why does a Gotenberg conversion fail with a 503 error?

The conversion, with its wait behind others, took longer than the request limit, or Chromium crashed. Send fewer at once, or raise `API_TIMEOUT` or `memory` in `fly.toml` and run `fly deploy`.

## Links

- [Gotenberg website](https://gotenberg.dev)
- [Gotenberg source on GitHub](https://github.com/gotenberg/gotenberg)
- [Gotenberg docs](https://gotenberg.dev/docs)
- [Control what Gotenberg can reach](https://gotenberg.dev/docs/operate/outbound)
- [Gotenberg troubleshooting](https://gotenberg.dev/docs/troubleshooting)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
