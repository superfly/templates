# Gitea

[Gitea](https://about.gitea.com) is Git hosting for one person or a team: repositories, issues, pull requests, code review, a package registry and CI with Gitea Actions. This template runs the official image, version 28.5.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit or `git` command.
- **One volume:** 1 GB at `/data`, for the repositories, the SQLite database and the settings.
- **One generated secret:** `GITEA__security__SECRET_KEY`, which encrypts saved secrets such as two-factor keys. Keep it: a new one makes them unreadable.

It asks for nothing at launch. There is no setup page: the settings come from `[env]` in `fly.toml`.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. A stopped Machine costs only the volume.

## First sign-in

1. Open `https://<app>.fly.dev/user/sign_up` right after the deploy and register. The first account becomes the admin. Until you do, anyone who opens the URL can.
2. Create a repository, then clone and push over HTTPS with your username and password, or with an access token from **Settings > Applications**.

## Known limits

- **New accounts wait for you.** After the first account, sign-ups are inactive until the admin activates them in **Site Administration > Identity & Access > User Accounts**. To close sign-up, add `GITEA__service__DISABLE_REGISTRATION = "true"` to `[env]` and deploy again.
- **Removing a setting from `[env]` doesn't undo it.** The image copies each `GITEA__` setting into `/data/gitea/conf/app.ini` on the volume, the secret key too. To undo a setting, set it to its old value and deploy.
- **Git LFS is off.** For large files, add `GITEA__server__LFS_START_SERVER = "true"` to `[env]` and deploy. The files go on the volume, so make it larger first.
- **Git over HTTPS only.** SSH is off, because the template opens only the web port.
- **Email is off.** Without SMTP, nobody gets notifications or password reset links. Set the `GITEA__mailer__` settings from Gitea's [configuration cheat sheet](https://docs.gitea.com/administration/config-cheat-sheet) to turn it on.
- **512 MB is the smallest size.** At 256 MB, 10 people browsing at once made the health check fail.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Gitea.
- Not tested: Gitea Actions runners, packages, email, an upgrade, and a custom domain.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 32 s |
| Dec 18, 2026 | v0.5.38 | `iad` | 27 s |

The first account became the admin. A second sign-up was inactive and couldn't sign in. A private repository pushed over HTTPS stayed after a restart and a redeploy, cloned back, and gave a 404 to a visitor who wasn't signed in. At 512 MB, 10 signed-in visitors at once on the repository page for a minute got 804 pages with no errors, and 267 MB stayed free.

The logo is [`public/assets/img/logo.svg`](https://github.com/go-gitea/gitea/blob/e8593fc0200c32cf9a6511de73fe87d93f8fceb2/public/assets/img/logo.svg) from the Gitea repo.
