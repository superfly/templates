Gitea is a self-hosted service for software development: Git hosting with code review, issues, a project board, a wiki, a package registry and CI that can reuse GitHub Actions workflows. It is written in Go and uses little memory and CPU. People run it for their own repositories or for a team's, and it is free under the MIT license.

## What you can do with Gitea

- Keep private repositories with issues, pull requests and code review, for yourself or a team.
- Import a repository from GitHub, GitLab, Gogs or OneDev, with its wiki, issues, pull requests and releases. Users, permissions and CI history don't come along.
- Keep a copy of a GitHub repository in sync, or push your commits out to GitHub as a mirror. Pull mirrors sync every 8 hours by default, while the Machine runs.
- Publish container images and npm, PyPI, Maven, Go or Cargo packages from its registry.
- Send webhooks to Slack, Discord, Matrix, Microsoft Teams or Telegram.

## Hosting Gitea on Fly.io

Gitea is one process with a web port and an SSH port. It keeps everything in one data folder: the repositories, a SQLite database and its settings file. SQLite needs no setup, and Gitea suggests PostgreSQL or MySQL only if you expect a lot of growth. A secret key encrypts data such as two-factor secrets, so it must stay the same across updates. CI jobs run on a separate runner that you install.

This template runs Gitea on one Machine with a Volume for the data folder. The Machine stops when nobody uses it and starts again on the next page view or Git command. Gitea uses SQLite and skips its setup page. Git runs over HTTPS only, with SSH off. The launch generates the secret key once and sets Gitea's address to the app's HTTPS URL.

## After you deploy

1. Register right away: the first account becomes the admin. Later sign-ups wait until you activate them under Site Administration > User Accounts.
2. Gitea reads its settings from `GITEA__section__KEY` environment variables when it starts. Add them to `[env]` in `fly.toml` and deploy, for example to close sign-up or to set up email.
3. Turn on two-factor sign-in under Settings > Security. After that, Git over HTTPS takes an access token from Settings > Applications in place of your password.
4. To update, read the changelog, then change the image tag in `fly.toml` and run `fly deploy`. Gitea changes its database on the first start of a new version, so take a snapshot first with `fly volumes snapshots create`.
5. A full backup is the data folder: repositories, database and settings. `gitea dump` writes them to one zip, and Fly.io also snapshots the Volume every day.

## Why run Gitea on Fly.io

- **Idle time costs only storage.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The next page view or `git pull` over HTTPS starts it again.
- **The whole instance is one Volume.** Repositories, the database and the settings all live in the data folder. Fly.io snapshots the Volume every day, and you can restore a snapshot into a new Volume.
- **Clone URLs are right from the first deploy.** Gitea builds them from its address, which the template sets to the app's HTTPS URL.

## Questions

### Can I push over SSH?

Not in this template. It opens only the web port and turns SSH off, so you clone and push over HTTPS with your password or an access token. SSH would need a TCP service on port 22 and, over IPv4, a dedicated address.

### Can I run CI?

Gitea Actions is on, but its jobs run on a runner that you install and register yourself, with Docker. This template doesn't include one.

### Who can sign up?

Anyone can register. The first account becomes the admin, and later ones wait for the admin to activate them. To close sign-up, set `GITEA__service__DISABLE_REGISTRATION` to `true`.

### Can I store large files with Git LFS?

Not as set up. Gitea's LFS server is off by default, and this template doesn't turn it on.

## Links

- [Gitea website](https://about.gitea.com)
- [Gitea source on GitHub](https://github.com/go-gitea/gitea)
- [Gitea docs](https://docs.gitea.com)
- [Back up and restore Gitea](https://docs.gitea.com/administration/backup-and-restore/)
- [Upgrade Gitea](https://docs.gitea.com/installation/upgrade-from-gitea/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
