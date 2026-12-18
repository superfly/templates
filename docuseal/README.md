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
- **An upgrade changes the database.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: email, an upgrade, and a custom domain.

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
