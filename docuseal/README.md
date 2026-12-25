# DocuSeal

[DocuSeal](https://www.docuseal.com) lets you send documents for signature and fill PDF forms online, as an open source alternative to DocuSign. This template runs the official image, version 3.4.3.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. The image runs the web app, its background jobs and a small Redis for them, all in the one Machine.
- **One volume:** 1 GB at `/data/docuseal`, for the SQLite database and the uploaded documents. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET_KEY_BASE`, which signs sign-in sessions and encrypts saved settings.
- **One added file:** `fly_client_ip.rb`, copied into `/app/config/initializers`. Fly Proxy adds the app's own address as the last hop of `X-Forwarded-For`, so without it DocuSeal records that one address for every signer in the audit trail. The file makes DocuSeal use `Fly-Client-IP`, which Fly Proxy sets to the visitor's real address and overwrites when a visitor sends it.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/setup` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Upload a PDF, place the fields, and send it to a signer.

## Known limits

- **Email needs SMTP.** DocuSeal sends signature requests by email only after you add an SMTP server in **Settings > Email**. Until then, copy each signer's link by hand.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate DocuSeal.
- **512 MB is the smallest size.** It served 10 signed-in users at once for a minute with no errors and 190 MB free. At 256 MB the health check never passed.
- **Some features are paid.** The free edition covers sending, signing and templates. SSO, bulk send and some branding need a DocuSeal Pro license.
- **The DocuSeal name stays in the signing pages.** Its license (AGPL-3.0 with added terms) asks for it.
- Not tested: email, an upgrade, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** run `ruby -rsqlite3 -e 'SQLite3::Database.new("/data/docuseal/db.sqlite3").execute(%q(VACUUM INTO "/tmp/docuseal.sqlite3"))'` in `fly ssh console`. Then run `fly ssh sftp get /tmp/docuseal.sqlite3` and `fly ssh sftp get -R /data/docuseal/attachments`. Delete the `/tmp` copy before you make the next one. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Keep the secret key:** save it with `fly ssh console -C "printenv SECRET_KEY_BASE"`, and never change it. With another key, DocuSeal can't read its saved settings, such as the mail password and the signing certificate.
- **Add teammates:** open **Settings > Users**, and type a password for them if email is off. Each one is an admin, because other roles need DocuSeal Pro.
- **Signing certificate:** DocuSeal makes its own at setup. It's self-signed, so PDF readers don't trust it by default. Upload yours under **Settings > E-Signature**, or get a trusted one with Pro.
- **Assistants:** turn on the MCP server under **Settings > MCP**.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `APP_URL` in `fly.toml` to the new address and deploy, or signer links keep the old one.

## Troubleshooting

- **The Machine restarts in a loop with "does `/app/bin/bundle` exist".** The volume is mounted at `/data`, which hides the image's working folder. Mount it at `/data/docuseal`.
- **Links in emails start with `http://`.** `FORCE_SSL` is missing from `[env]` in `fly.toml`.
- **Links in emails show the wrong address.** Change the app URL in **Settings > Account**, and `APP_URL` in `fly.toml` for a custom domain.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 36 s |

The admin account and a template survived a restart and a redeploy, and `/setup` sent a second visitor to the sign-in page. On Dec 18, with `fly_client_ip.rb`, DocuSeal logged the visitor's real address for a plain request and for requests with made-up `Fly-Client-IP`, `X-Forwarded-For` and `Client-IP` headers.

The logo is [`public/logo.svg`](https://github.com/docusealco/docuseal/blob/d1e84d6a2493776a34550b0330c5cfb63ef8db81/public/logo.svg) from the DocuSeal repo.
