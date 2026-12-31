# Gotenberg

[Gotenberg](https://gotenberg.dev) is an API that turns web pages, HTML, Markdown and Office files into PDFs. It runs Chromium and LibreOffice for you, so your app sends a request and gets a PDF back. This template runs the official image, version 9.16.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB. It stops when nobody uses it and starts on the next request.
- **One secret,** `GOTENBERG_API_BASIC_AUTH_PASSWORD`, generated at launch. Every request needs the user name `gotenberg` and this password.
- **No volume.** Gotenberg keeps no files after a conversion.

## Monthly cost

At most $6.70 in Ashburn (`iad`), if the Machine never stops. While it is stopped, you pay only for the Machine's own disk, about $0.23 a month ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

Gotenberg has no web page. Send a request with the password from the launch:

```
curl -u gotenberg:<password> -F url=https://example.com -o page.pdf https://<app>.fly.dev/forms/chromium/convert/url
```

The [API docs](https://gotenberg.dev/docs) list the other routes, such as `/forms/chromium/convert/html` and `/forms/libreoffice/convert`.

## Known limits

- **Don't convert Office files from people you don't trust.** A crafted spreadsheet, even one renamed to `.docx`, can run code in the container through LibreOffice ([GHSA-84jm-m229-j23p](https://github.com/gotenberg/gotenberg/security/advisories/GHSA-84jm-m229-j23p)), and on Dec 24, 2026 no Gotenberg release had the fix. Every conversion needs the password, so the risk is an app that passes on its visitors' files. If you convert only web pages and HTML, add `LIBREOFFICE_DISABLE_ROUTES = "true"` to `[env]` in `fly.toml`.
- **If your app must convert them,** add `LIBREOFFICE_RESTART_AFTER = "1"` to `[env]` in `fly.toml`. It blocks the known exploit, but doesn't fix the flaw, and Office conversions get slower. One at a time, a small file took 0.58 seconds, up from 0.34. With 10 at once for a minute, the longest took 85 seconds, up from 19, and requests fail at 90.
- **The first conversion after a start is slow.** Chromium's first start on a new Machine took about 22 seconds, and LibreOffice's about 13. The template raises Gotenberg's start limits to 60 seconds and its request limit to 90 seconds, so the first request waits instead of failing. Later conversions took under 3 seconds.
- **Two Chromium conversions run at once; the rest wait.** With Gotenberg's default of 6, four long pages at once used all 1 GB and the Machine stopped answering. With `CHROMIUM_MAX_CONCURRENCY = "2"`, eight long pages at once all finished within 41 seconds, and 159 MB stayed free.
- **Private addresses are refused.** `CHROMIUM_DENY_PRIVATE_IPS` makes Chromium refuse `.internal`, loopback and metadata addresses (the test got 403 for each), so an app that passes its visitors' URLs can't reach your private network.
- Not tested: an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Nothing on the Machine needs a backup.
- **Read the password:** open `https://<app>.fly.dev/health`, so the Machine runs, then run `fly ssh console -C "printenv GOTENBERG_API_BASIC_AUTH_PASSWORD"`.
- **Your own HTML:** upload it as `index.html` to `/forms/chromium/convert/html`, together with its images and styles. Link to them by file name alone, with no folders.
- **If your users choose what gets converted,** close the other ways to your private network. The template stops Chromium from opening private addresses, but not file downloads or webhooks. Set `API_DOWNLOAD_FROM_DENY_PRIVATE_IPS`, `WEBHOOK_DENY_PRIVATE_IPS`, `LIBREOFFICE_DENY_PRIVATE_IPS` and `PDF_DENY_PRIVATE_IPS` to `"true"` under `[env]` and deploy. The first two also refuse your own private apps.
- **Missing fonts:** a substitute font has other widths, so lines and pages break in other places. For HTML, upload the font and load it with `@font-face`. For Office files, build your own image from Gotenberg's with your fonts added.
- **Office files with many photos:** LibreOffice opens each picture at full size, so a deck of 40 camera photos needs about 2 GB. Raise `memory` under `[[vm]]` and deploy.
- **A 503 on a busy server:** the conversion, with its wait behind others, took longer than `API_TIMEOUT`, or Chromium crashed. Send fewer at once, or raise `API_TIMEOUT` or `memory`.

## Troubleshooting

- **A request answers 401.** The user name is `gotenberg`, and the password is the secret from the launch. Run `fly secrets list -a <app>` to see that it is set; to change it, run `fly secrets set GOTENBERG_API_BASIC_AUTH_PASSWORD=<new> -a <app>`.
- **A request answers 503 with "context deadline exceeded".** Chromium took longer to start than `CHROMIUM_START_TIMEOUT`. Raise it in `fly.toml` and deploy again.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 33 s |

A URL and a text file each became a PDF, requests with no password or a wrong one got 401, and conversions still worked after a restart, a redeploy and a stop and start. The logs showed each visitor's public address and never the password.

The logo is [`logo.png`](https://github.com/gotenberg/art/blob/10017bee591595ad27a1b31ce1958400ad0b519a/logo.png) from the Gotenberg art repo.
