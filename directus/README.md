# Directus

[Directus](https://directus.io) puts an admin app and a REST and GraphQL API on top of a database. You define collections and fields in the browser, your team edits the content, and your sites and apps read it from the API. This template runs the official image, version 12.8.0, with the data in SQLite on a volume.

## License

- Directus 12 is under the [Monospace Sustainable Core License 1.0 (MSCL-1.0)](https://github.com/directus/directus/blob/v12.8.0/license). It allows internal use, and each version becomes GPL-3.0 four years after its release.
- Without a license key, Directus runs the Core tier. Core has no SSO, no custom permission rules, no custom or self-hosted LLMs and no AI translations.
- Organizations under $5M in annual revenue and under 50 employees can get a [free license key](https://directus.com/oig). This template sets no key.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and the uploaded files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SECRET`, which signs the sign-in tokens.

It asks for the admin's email and password.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/admin/login` and sign in with the admin email and the password from the deploy.
2. Create your collections in **Settings**, then **Data Model**.
3. To read content from a site or app, create an access policy or a static token for it in **User Directory**.

## Known limits

- **The admin email and password from the launch count on the first start only.** After that, change them in Directus.
- **Keep `SECRET`.** With a new one, everyone is signed out.
- **Uploads go in `/data` next to the database.** Directus doesn't create an uploads folder of its own, so the files go in the volume's root. Extend the volume with `fly volumes extend` for many files.
- **One Machine only.** The data is in SQLite on one volume.
- **No email.** Password resets and invites need SMTP settings (`EMAIL_TRANSPORT` and others) as secrets.
- **No geometry fields.** The image has no Spatialite, so map fields are limited.
- Not tested: email, extensions and the license key.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min |

The admin signed in with the password from the launch, and a wrong password got 401. With no key, the server reported no license, and the Core tier worked. A collection, an item and an uploaded file survived a restart, a redeploy and an upgrade from 12.7.0. 10 readers at once on the API for a minute gave no errors, with about 210 MB free.

The logo is [`app/src/assets/logo-dark.svg`](https://github.com/directus/directus/blob/3e3bdddd20bc5f80200452d2b1aad4e3029c95e4/app/src/assets/logo-dark.svg) from the Directus repo, at v12.7.0.
