# OpenProject

[OpenProject](https://www.openproject.org) is project management for teams: Gantt charts, boards, tasks, time tracking, meetings and wikis in one place. This template runs the official all-in-one image, version 18.0.3, with OpenProject's own Postgres image beside it.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB and 1 GB of swap, always on, with three containers: `openproject` (the web app, the background jobs and live editing of documents), `postgres` (projects, accounts and waiting jobs) and `valkey` (the cache). OpenProject's docs ask for four CPU cores and 4 GB for up to 200 users. Shared CPUs carry fewer, see Known limits.
- **One volume:** 10 GB at `/var/openproject`, for the uploaded files (`assets` in it) and the database (`postgres`). Fly.io takes a snapshot each day and keeps it for 5 days.
- **Your admin account,** `admin`, with the email address you enter at launch.
- **Three generated secrets:** `OPENPROJECT_SEED_ADMIN_USER_PASSWORD`, the first admin password, `POSTGRES_PASSWORD`, and `SECRET_KEY_BASE`, which protects the sessions and saved keys. Your email address is a secret too, and three more hold plain settings. They replace values that the images set, which `[env]` can't do on a Machine with containers.

Valkey listens only inside the Machine. Other apps in your organization can reach these ports on the private network:

- **80 and 8080:** OpenProject itself, which asks for a sign-in.
- **1234:** Hocuspocus, for live editing. It answers without a password, but opens a document only with a token from OpenProject. The public address has it too, at `/hocuspocus`. The image has no setting to close the port.
- **5432:** Postgres, which asks for its password.
- **11211 and 25:** a cache and a mail service that the image starts by itself. OpenProject doesn't use that cache here, and the mail service refuses to pass on their mail.

Destroying the app deletes the volume, with all projects and files.

## Monthly cost

About $28.29 in Ashburn (`iad`): $26.79 for the Machine and $1.50 for the 10 GB volume. Outbound data is extra.

## First sign-in

1. Copy the admin password that the launch shows. It is shown once. Later, `fly ssh console -a <app> --container openproject -C "printenv OPENPROJECT_SEED_ADMIN_USER_PASSWORD"` prints it.
2. Open `https://<app>.fly.dev` and sign in as `admin`. OpenProject asks for a new password.
3. Connect a mail server before you invite people. See Known limits.

## Known limits

- **No email until you connect a mail server.** The form is at the bottom of **Administration**, **Emails and notifications**, and needs no deploy. Don't set the mail server with `fly secrets` or `[env]`: that locks the form. The [docs](https://www.openproject.org/docs/installation-and-operations/configuration/outbound-emails/) explain each field. Fly.io blocks port 25, so use port 587 or 465.
- **Each start takes 2 to 3 minutes.** OpenProject checks its database first, and the site is down during that time, also in a deploy. The deploy warns that the app isn't listening yet.
- **The CPUs are shared,** and slow down when their burst time is used up. The launch and heavy use both do that. A restart right after the launch took 8 minutes, and one after three load tests more than 10. After 13 quiet minutes it took 144 s. For steady heavy use, run `fly scale vm performance-1x --vm-memory 4096 -a <app>` for a dedicated CPU, about $45 a month for the Machine. Put the same size in `fly.toml`, or the next deploy changes it back.
- **Files can be 5 MB each** until you change the limit in **Administration**, **Files**, **Attachments**.
- **Strangers can ask for an account,** but can't sign in until an admin accepts them. To close the form, change self-registration in **Administration**, **Authentication**, **Login and registration**.
- **Pictures of people come from Gravatar,** which gets a code made from their email address. Turn it off in **Administration**, **Users and permissions**, **Avatars**.
- **Some extras need a paid license,** such as single sign-on, the team planner and custom themes.
- **One Machine only.** The database and the files are on one volume.
- Not tested: sending email, live editing of a document by two people, the phone app, a license, a restore, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Keep a copy outside Fly.io too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Use the tag with no `-slim` at the end. OpenProject changes its database when it starts, and the old image doesn't change it back. Read the [release notes](https://www.openproject.org/docs/release-notes/) before a new major version.
- **Postgres and Valkey** are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Stay on Postgres 18: a new major version can't read the old data without a move.
- **Keep `SECRET_KEY_BASE` with your backup:** `fly ssh console -a <app> --container openproject -C "printenv SECRET_KEY_BASE"`. With another key, OpenProject can't read what it encrypted.
- **Your own domain:** run `fly certs add <domain> -a <app>`, point its DNS at the app, set `OPENPROJECT_HOST__NAME` in `fly.toml` to the domain, and run `fly deploy`.

## Troubleshooting

- **The page doesn't open after a start or a deploy.** Wait 3 minutes, or about 10 right after the launch or heavy use. `fly logs -a <app>` shows `Booting Puma` near the end.
- **"Invalid host_name configuration".** The address in the browser isn't the one in `OPENPROJECT_HOST__NAME`. Change it in `fly.toml` and run `fly deploy`.
- **Uploads fail and the disk is full.** Run `fly volumes extend <volume id> -s <GB> -a <app>`. A volume can't shrink.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 193 s |

The admin account had the email address from the launch. Tested in a browser: the generated password and its forced change, `admin`/`admin` refused, a stranger's account that waits for an admin, a project with linked tasks, uploaded files, a background copy of the project, and the Gantt chart. All of it stayed after a redeploy (145 s) and a restart (144 s). 23 addresses without a sign-in showed no project data. 10 people at once for 60 seconds got 683 pages with no errors, 95% of them within 1.8 seconds, and about 500 MB of memory stayed free. A database dump worked.

The logo is [`app/assets/images/icon_logo.svg`](https://github.com/opf/openproject/blob/9d1ffe483b2ed987d8b24d869cf4a0691314d3e8/app/assets/images/icon_logo.svg) from the OpenProject repo.
