# Wiki.js

[Wiki.js](https://js.wiki) is a wiki for a team's documents, with Markdown and visual editors, full-text search and detailed permissions. This template runs the official image, version 3.12.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 1 GB, always on. It has no volume: Wiki.js keeps pages and uploads in Postgres.
- **One Managed Postgres cluster** on the Developer plan. Wiki.js makes its own `wiki` schema in it, with the two extensions it needs.
- **One generated secret:** the first admin password. You type the admin's email at the launch.

Destroying the app leaves the Postgres cluster, with your wiki in it. It keeps costing money until you destroy it too.

## Monthly cost

About $10.70 in Ashburn (`iad`): $6.70 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the admin password from the deploy's steps. Read it later with `fly ssh console -a <app> -C "printenv ADMIN_PASS"`.
2. Open `https://<app>.fly.dev/login` and sign in with the email you typed at the launch.
3. Select **Create the homepage** and choose an editor.
4. Open `https://<app>.fly.dev/_admin/security`, turn on **Trust X-Forwarded-\* Proxy Headers**, and select **Apply**. Until you do, every visitor seems to come from Fly.io's proxy, so more than ten sign-ins in two minutes, right or wrong, lock everyone out for 15 minutes. Sign-in with Google, Microsoft or another provider needs it too.

   The template can't turn it on for you: at its first start, Wiki.js writes this setting to its database as off, and no variable or file changes it.

A new wiki is private: a visitor who isn't signed in gets the sign-in page. To open it to the public, change the rule of the **Guests** group from deny to allow.

## Known limits

- **Uploads count toward the database.** The Developer plan holds up to 5 GB, and a full disk takes the database down. For many files, add an S3 bucket or another target under **Storage** in the Administration Area.
- **This is Wiki.js 3.** It needs an empty database and doesn't upgrade a Wiki.js 2 database in place.
- **1 GB is the size.** It is the least that Wiki.js's docs ask for. About 590 MB stayed free with 10 visitors at once. A smaller size wasn't tried.
- **Use long passwords.** With the proxy setting on, a script can fake the address that the limit on sign-ins counts.
- **No email.** Wiki.js sends no mail until you add a mail server under **Mail** in the Administration Area.
- **`ADMIN_EMAIL` and `ADMIN_PASS` are read once,** at the first start. Later, change the password in your profile.
- Not tested: file uploads, sign-in providers, Git sync, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. A new version can change the database when it starts, and the old image doesn't undo that, so read the release notes first.
- **A copy in Git:** under **Storage** in the Administration Area, Git sync keeps your pages in a repository of your own.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, and add the domain to your site under **Sites** in the Administration Area.

## Troubleshooting

- **`type "ltree" does not exist` in the logs, and the app doesn't start.** Someone turned on the `ltree` extension in the `public` schema before the first start. Leave it off: Wiki.js makes it in its own schema.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 8 s |

The admin signed in with the generated password. A page made through Wiki.js's API opened in the browser, was found by search, and survived a restart and a redeploy. A visitor who wasn't signed in got the sign-in page. 10 visitors at once on the sign-in page for 40 seconds gave no errors.

The logo is [`logo-wikijs.svg`](https://github.com/requarks/wiki/blob/fe38f4c7e5a2e0a97020c03911791ec53e42fea1/frontend/public/_assets/logo-wikijs.svg) from the Wiki.js repo.
