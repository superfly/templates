OneDev is a self-hosted Git server with issues, pull requests, build pipelines and package registries in one app. It does the work of GitHub or GitLab on your own server, and links each issue to the commits that fix it and the builds that ship it. The Community Edition is free and open source under the MIT license.

## What you can do with OneDev

- Search code by symbol in any commit, and comment on any line, not only in a pull request.
- Require approvals for a branch, such as two reviewers from one group.
- Move an issue along by itself: a commit that says "Fix #14" can close it.
- Publish Docker images and npm, Maven, PyPI, NuGet or Helm packages next to the code.
- Turn emails from customers into issues, once you set up mail.

## Hosting OneDev on Fly.io

OneDev is a Java app. It needs at least 2 GB of memory, and more for many large repositories. It keeps its database and repositories inside its own program folder.

This template runs OneDev on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. The first visit after a stop can show a 404 page while OneDev loads: wait and reload. The launch creates the `admin` account, so the open setup page never shows. Git runs over HTTPS only.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the launch password.
2. Close sign-up: by default, anyone who opens the address can make an account. Turn off "Enable Account Self Sign-Up" under Administration > Security Settings, and add people under Administration > User Management.
3. Create a project and push to `https://<app>.fly.dev/<project>`, with your password or a token from My Access Tokens. For more room, run `fly volumes extend <volume id> -s <GB>`.
4. For a backup, click Backup Now under Administration > System Maintenance > Database Backup, which downloads the database. Then run `fly ssh sftp get -R /opt/onedev/site` for the repositories and attachments.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. OneDev upgrades the copy on the Volume when it starts.

## Why run OneDev on Fly.io

- **Quiet days cost only storage.** A stopped Machine isn't billed for CPU or memory, and the next page view starts it.
- **Code and history sit on one Volume, encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.
- **Clone addresses are right from the first deploy.** The template sets OneDev's server URL to the app's HTTPS address.

## Questions

### Where do build jobs run?

On a computer you add. Connect one that has Docker under Administration > Agents, then add a Remote Docker Executor under Administration > Job Executors. A connected agent keeps the Machine on. A Server Host Executor runs jobs on the OneDev Machine itself, but as root beside your repositories, so only for jobs you trust.

### Why didn't my scheduled job run?

OneDev starts scheduled jobs and database backups only while it runs. Set `auto_stop_machines` to `off` in `fly.toml`, deploy, and open the app once.

### Can people see my code without an account?

No. Anonymous access is off by default, and a new account sees a project only if you give it a role there or the project has a default role.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change Server URL under Administration > System Settings, because clone addresses and links in emails use it.

### What if I lose the admin password?

Open the app so it starts, then run `/opt/onedev/bin/reset-admin-password.sh <new password>` in `fly ssh console`. OneDev restarts, and two-factor sign-in is off for `admin`.

## Links

- [OneDev website](https://onedev.io)
- [OneDev docs](https://docs.onedev.io)
- [OneDev source on GitHub](https://github.com/theonedev/onedev)
- [Back up and restore OneDev](https://docs.onedev.io/administration-guide/backup-restore)
- [Community and Enterprise editions](https://onedev.io/pricing)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
