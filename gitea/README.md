# Gitea

[Gitea](https://about.gitea.com) is Git hosting for one person or a team: repositories, issues, pull requests, code review, a package registry and CI with Gitea Actions. This template runs the official image, version 28.5.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit or `git` command.
- **One volume:** 1 GB at `/data`, for the repositories, the SQLite database and the settings.
- **One generated secret:** `GITEA__security__SECRET_KEY`, which encrypts saved secrets such as two-factor keys. Keep it: a new one makes them unreadable.

It asks for nothing at launch. There is no setup page: the settings come from `[env]` in `fly.toml`.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.18 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

1. Open `https://<app>.fly.dev/user/sign_up` right after the deploy and register. The first account becomes the admin. Until you do, anyone who opens the URL can.
2. Create a repository, then clone and push over HTTPS with your username and password, or with an access token from **Settings > Applications**.

## Known limits

- **New accounts wait for you.** After the first account, sign-ups are inactive until the admin activates them in **Site Administration > User Accounts**. To close sign-up, add `GITEA__service__DISABLE_REGISTRATION = "true"` to `[env]` and deploy again.
- **Git over HTTPS only.** SSH is off, because the template opens only the web port.
- **Email is off.** Without SMTP, nobody gets notifications or password reset links. Set the `GITEA__mailer__` settings from Gitea's [configuration cheat sheet](https://docs.gitea.com/administration/config-cheat-sheet) to turn it on.
- **512 MB is the smallest size.** At 256 MB, 10 people browsing at once made the health check fail.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Gitea.
- Not tested: Gitea Actions runners, packages, email, an upgrade, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read Gitea's changelog first.
- **Back up:** open the app so the Machine runs, then run `su-exec git gitea dump --file /tmp/gitea.zip` in `fly ssh console` and copy it off with `fly ssh sftp get /tmp/gitea.zip`. Delete the old zip before the next dump. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Change a setting:** add `GITEA__section__KEY` settings to `[env]` in `fly.toml` and deploy, such as `GITEA__service__DISABLE_REGISTRATION = "true"` to close sign-up. To undo one, set it back to its old value: deleting the line doesn't.
- **Two-factor sign-in:** turn it on under **Settings > Security**. After that, Git over HTTPS takes an access token from **Settings > Applications** in place of your password.
- **Mirrors and schedules:** Gitea syncs pull mirrors only while it runs. To keep one in sync, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy.
- **CI:** Gitea Actions is on, but its jobs run on a runner that you install and register yourself. It needs Docker only for jobs in containers.
- **Git LFS:** set `GITEA__server__LFS_START_SERVER` to `"true"` and deploy.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `GITEA__server__ROOT_URL` in `fly.toml` to the new address and deploy. Gitea builds clone URLs from it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 27 s |

The first account became the admin. A second sign-up was inactive and couldn't sign in. A private repository pushed over HTTPS stayed after a restart and a redeploy, cloned back, and gave a 404 to a visitor who wasn't signed in. At 512 MB, 10 signed-in visitors at once on the repository page for a minute got 804 pages with no errors, and 267 MB stayed free.

The logo is [`public/assets/img/logo.svg`](https://github.com/go-gitea/gitea/blob/e8593fc0200c32cf9a6511de73fe87d93f8fceb2/public/assets/img/logo.svg) from the Gitea repo.
