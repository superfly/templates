# Appsmith

[Appsmith](https://www.appsmith.com) is a builder for internal tools: admin panels, forms and dashboards on top of your databases and APIs. This template runs the official image of the Community edition, version 2.8.4.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB, always on. The image runs the editor, the server, MongoDB, PostgreSQL and Redis together.
- **One 5 GB volume** at `/appsmith-stacks`. It keeps your apps, users, saved connections and the key that encrypts them.

It creates no separate database. Other apps in your Fly.io organization can read the web server's traffic metrics on port 2019 without a password. They can't change anything there.

## Monthly cost

About $15.53 in Ashburn (`iad`): $14.78 for the Machine and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/user/signup` and sign up with the admin email you gave. The home page shows a sign-in form, because Appsmith has already prepared that account. Use **Sign up** the first time.
2. Create a workspace, then an app, and connect a datasource.

Nobody else can sign up. To add people:

1. In your workspace, choose **Share** and enter their email and role.
2. Without email set up, make each person a link under **Admin Settings > Account recovery**. It works once, for 15 minutes. They open it and choose a password.
3. With an SMTP server set under **Admin Settings > Email**, Appsmith sends the invites itself.

## Connect to a database on Fly.io

Appsmith reaches databases in the same Fly.io organization over the private network. For Managed Postgres, use the cluster's direct address, port 5432, and SSL mode **Require**. Give the tool its own database user, with only the rights it needs.

## Known limits

- **Keep the memory at 2 GB or more.** Appsmith's docs ask for 8 GB for the all-in-one image. In a test with ten people, 2 GB was enough. For a large team or heavy queries, set `memory` in `fly.toml` to `4gb` and deploy.
- **Keep the four shared CPUs.** With two, a start used up the Machine's burst CPU, and pages took over 2 seconds under load.
- **`APPSMITH_SIGNUP_DISABLED` only counts at the very first start.** After that, the switch is **Allow all users to signup** under **Admin Settings > Authentication > Form login**.
- **One Machine only.** The databases live on its volume.
- **Appsmith collects usage data.** Turn it off under **Admin Settings > General**.
- **The Community edition** has no audit logs, custom roles, workflows or SAML sign-in, and connects at most 3 private Git repositories.
- Not tested: a custom domain, email, Google and GitHub sign-in, Git, and restoring a backup.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up:** run `fly ssh console -C "appsmithctl backup --non-interactive"`. It prints the path of a `.tar.gz` file on the volume. Copy the file off with `fly ssh sftp get <path>`, then keep it safe, because it isn't encrypted and holds your saved connections. Fly.io's daily snapshots of the volume, kept 5 days, are a second copy.
- **Update:** back up, then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. A new tag with the old digest deploys the old version. Appsmith changes its database when the new version starts, and the old image doesn't undo that, so move one minor version at a time and read [the release notes](https://github.com/appsmithorg/appsmith/releases).
- **A full volume:** `fly volumes extend <volume id> --size <GB>` (`fly volumes list` shows the ID).
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `APPSMITH_BASE_URL` in `fly.toml` to the new address and deploy. Invites and recovery links use that address.

## Troubleshooting

- **"There is already an account registered with this email."** An invited person tried to sign up. Make them a link under **Admin Settings > Account recovery**.
- **No admin can sign in.** Run `fly ssh console -a <app>`, then `appsmithctl recover-account` in the shell that opens. It prints a link that works once.
- **`ENV_HOSTNAME cannot be expanded` in the logs, and the Machine restarts in a loop.** `HOSTNAME` is missing from `[env]` in `fly.toml`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 1 min 47 s |

A stranger's sign-up was refused before the admin had an account, and the admin email signed up. An app with a live API query survived a restart and a redeploy. A datasource on Managed Postgres, over the private network, created a table and read a row back. An invited person joined with a recovery link and saw the app. Ten people with a call every 3 seconds got answers in about 0.25 seconds. 10 callers at once for 45 seconds gave no errors, with about 900 MB free.

The logo is [`app/client/src/assets/images/appsmith_logo_square.png`](https://github.com/appsmithorg/appsmith/blob/526388b7eab24e30822b28b6df0a9766bad3548b/app/client/src/assets/images/appsmith_logo_square.png) from the Appsmith repo.
