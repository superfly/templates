# OneDev

[OneDev](https://onedev.io) is a Git server with issues, pull requests, code search, CI/CD and package registries in one app. It keeps its data, its embedded database and the Git repositories in one folder. This template runs version 17.2.12.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/opt/onedev`, for the app, the database and the repositories. At start, the image copies OneDev there from its own files. Fly.io takes a snapshot each day and keeps it for 5 days. Grow it with `fly volumes extend` when the repositories need more room.
- **Two secrets from the launch form,** `initial_email` and `initial_password`. At its first start, OneDev reads them with `initial_user` and `initial_server_url` from `[env]`, creates the admin and saves the app's address, so it never shows its open setup page.

## Monthly cost

About $13.54 in Ashburn (`iad`) when it runs all the time: $13.39 for the Machine and $0.15 for the volume. It costs less when the Machine stops. Outbound data is extra.

## First sign-in

1. Save the admin password from the launch. It shows once.
2. Open the app's address and sign in as `admin`.
3. Create a project, then push to it over HTTPS: `git push https://<your app>/<project> main`, with `admin` and the password, or an access token from **My Access Tokens**.

## Known limits

- **CI/CD jobs need an agent elsewhere.** The Machine can't run Docker, so OneDev's built-in executors don't work on Fly. Connect a OneDev agent on a machine that has Docker, and add a remote executor for it.
- **Git over HTTPS only.** SSH isn't exposed.
- **A cold start takes about 40 seconds.** After the Machine stops, the first visit waits for it to start, and OneDev answers 404 for about 20 seconds while it loads.
- **Changing the `initial_` settings later does nothing.** OneDev reads them only before the admin exists. Change the password and the address in OneDev.
- **2 GB on 2 shared CPUs is the size.** On `shared-cpu-1x` with 1 GB, the first start passed, but after a restart OneDev was still loading 6 minutes later. On 2 GB, about 800 MB stayed free.
- **One Machine only.** The embedded database is on one volume.
- Not tested: a CI job with an agent, email, packages and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. OneDev upgrades the copy on the Volume when it starts.
- **Back up:** select Backup Now under **Administration > System Maintenance > Database Backup**, which downloads the database. Then run `fly ssh sftp get -R /opt/onedev/site` for the repositories and attachments. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Close sign-up:** by default, anyone who opens the address can make an account. Turn off "Enable Account Self Sign-Up" under **Administration > Security Settings**, and add people under **Administration > User Management**.
- **Build jobs:** connect a computer that has Docker under **Administration > Agents**, then add a Remote Docker Executor under **Administration > Job Executors**. A connected agent keeps the Machine on. A Server Host Executor runs jobs on the OneDev Machine itself, but as root beside your repositories, so only for jobs you trust.
- **Scheduled jobs and backups** start only while OneDev runs. Set `auto_stop_machines` to `"off"` in `fly.toml`, deploy, and open the app once.
- **A lost admin password:** open the app so it starts, then run `/opt/onedev/bin/reset-admin-password.sh <new password>` in `fly ssh console`. OneDev restarts, and two-factor sign-in is off for `admin`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then change Server URL under **Administration > System Settings**. Clone addresses and links in emails use it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 60 s |

The admin existed with the launch password at the first start, a wrong password got 401, and the server URL was the app's address. A project created over the REST API took a push over HTTPS, and an anonymous clone was refused. The repository survived a restart, which took 38 s to answer again, and a redeploy. After those, the volume held 204 MB.

The logo is [`server-core/src/main/java/io/onedev/server/web/asset/icon/logo.svg`](https://github.com/theonedev/onedev/blob/6ec8d5afb69db50863aa521f57baafc64badd368/server-core/src/main/java/io/onedev/server/web/asset/icon/logo.svg) from the OneDev repo.
