Gitea is a self-hosted service for software development: Git hosting with code review, issues, a project board, a wiki, a package registry and CI that can reuse GitHub Actions workflows. Teams use it as their own GitHub, with branch protection and required approvals on pull requests, and it is free under the MIT license.

## What you can do with Gitea

- Import a repository from GitHub or GitLab with its wiki, issues, pull requests and releases, using an access token. Users, permissions and CI history don't come along.
- Keep a copy of a GitHub repository in sync, or push your commits out to GitHub as a mirror.
- Publish container images and npm, PyPI, Maven, Go or Cargo packages from its registry.
- Send webhooks to Slack, Discord, Matrix, Microsoft Teams or Telegram.

## Hosting Gitea on Fly.io

Gitea is one process with a web port and an SSH port. It keeps everything in one data folder: the repositories, a SQLite database and its settings file. SQLite needs no setup, but Gitea says to avoid it if you expect a lot of growth, because changing the database later can fail. A secret key encrypts data such as two-factor secrets, so it must stay the same across updates.

This template runs Gitea on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. Gitea uses SQLite and skips its setup page. Git runs over HTTPS only, with SSH off. The launch generates the secret key once.

## After you deploy

1. Register right away: the first account becomes the admin. Later sign-ups wait until you activate them under Site Administration > Identity & Access > User Accounts.
2. Gitea reads `GITEA__section__KEY` environment variables when it starts. Add them to `[env]` in `fly.toml` and deploy, such as `GITEA__service__DISABLE_REGISTRATION = "true"` to close sign-up. To undo one, set it back to its old value: deleting the line doesn't.
3. Turn on two-factor sign-in under Settings > Security. After that, Git over HTTPS takes an access token from Settings > Applications in place of your password.
4. Gitea syncs pull mirrors only while it runs. To keep one in sync, set `auto_stop_machines` to `off` in `fly.toml`, so the Machine stays on.
5. Before an update, read the changelog, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`.
6. For a backup, run `su-exec git gitea dump --file /tmp/gitea.zip` in `fly ssh console`, then copy it off with `fly ssh sftp get /tmp/gitea.zip`. Delete the old zip before the next dump.

## Why run Gitea on Fly.io

- **Idle time costs only storage.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The next page view or `git pull` over HTTPS starts it again.
- **The whole instance is one Volume, encrypted at rest.** Fly.io snapshots it every day, keeps each snapshot for 5 days, and can restore one into a new Volume.
- **Clone URLs are right from the first deploy.** Gitea builds them from its address, which the template sets to the app's HTTPS URL.

## Questions

### Can I push over SSH?

No. The template turns SSH off, so you clone and push over HTTPS with your password or an access token. SSH would need a TCP service on port 22 and, over IPv4, a dedicated address.

### Can I run CI?

Gitea Actions is on, but its jobs run on a runner that you install and register yourself, which needs Docker only for jobs in containers.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `GITEA__server__ROOT_URL` in `fly.toml` to the new address and deploy, because Gitea builds clone URLs from it.

### Can I store large files with Git LFS?

Not as set up. Set `GITEA__server__LFS_START_SERVER` to `true` to turn on Gitea's LFS server.

## Links

- [Gitea website](https://about.gitea.com)
- [Gitea source on GitHub](https://github.com/go-gitea/gitea)
- [Gitea docs](https://docs.gitea.com)
- [Back up and restore Gitea](https://docs.gitea.com/administration/backup-and-restore/)
- [Upgrade Gitea](https://docs.gitea.com/installation/upgrade-from-gitea/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
