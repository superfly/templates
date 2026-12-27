# Docmost

[Docmost](https://docmost.com) is a wiki where a team writes documentation together, with live editing and diagrams. This template runs the official image, version 0.98.2.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan.
- **One Upstash Redis database** on the Fixed 250MB plan, with eviction off. It carries live edits and background jobs.
- **One private Tigris bucket** for images and attachments.
- **One generated secret:** `APP_SECRET`, which signs sessions.

Destroying the app leaves Postgres, Redis and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $17.69 in Ashburn (`iad`): $3.69 for the Machine, $4 for Postgres and $10 for Redis. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create your workspace, with your name, email and a password. The first visitor becomes the owner. After that, Docmost refuses a second setup.
2. Write a page in the General space.

## Invite people

Add them under Settings > Members. The template has no email server, so copy each invite link and send it yourself. To have Docmost send invites and password resets, save your mail service's values:

```
fly secrets set MAIL_DRIVER=smtp SMTP_HOST=<host> SMTP_PORT=587 SMTP_USERNAME=<user> SMTP_PASSWORD=<password> MAIL_FROM_ADDRESS=<address>
```

## Known limits

- **Nobody can reset a forgotten password until you add email.** Do it before you invite a team.
- **The image also holds Docmost's paid features,** which stay off without a license key: single sign-on, two-factor sign-in, AI, API keys, page-level permissions, templates, databases (Bases), and Confluence, Word and PDF import.
- **Uploads stop at 50 MB, and imports at 200 MB.** Change `FILE_UPLOAD_SIZE_LIMIT` and `FILE_IMPORT_SIZE_LIMIT` in `[env]`.
- **Postgres holds up to 5 GB** on the Developer plan. Files don't count: they are in the bucket.
- **One Machine only** in this template.
- Not tested: email, a Notion import, a custom domain, and more than one person in the same page.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Docmost changes its database when it starts, and the old image doesn't undo that.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Keep copies of your own:** the Developer plan keeps its daily backup for one day. Export each space as Markdown or HTML from its settings.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `APP_URL` in `fly.toml` and deploy.

## Troubleshooting

- **The app doesn't start and the logs name `APP_SECRET`.** It must have at least 32 characters.
- **`/api/health` answers 503.** Postgres or Redis isn't reachable, and the answer names which one.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 1 min 31 s |

The first visitor made the workspace, and a second setup was refused. A page and an uploaded image survived a restart and a redeploy. With 512 MB, 10 callers at once on a page for 45 seconds gave no errors.

The logo is [`app-icon-512x512.png`](https://github.com/docmost/docmost/blob/68afe36fde8e9530356df4b031701f9f57abc4e6/apps/client/public/icons/app-icon-512x512.png) from the Docmost repo.
