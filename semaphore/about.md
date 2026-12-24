Semaphore UI is a web page for running Red Hat's Ansible, HashiCorp's Terraform, OpenTofu and shell scripts. It keeps the SSH keys and passwords those jobs need, starts jobs on a button, a schedule or a webhook, and saves the output of each run. It is open source under the MIT license.

## What you can do with Semaphore UI

- Give a teammate a button that runs a playbook, without the SSH key behind it.
- Patch servers or run backups on a cron schedule.
- Start a job from a GitHub or Bitbucket webhook.
- Ask for a value before a run, such as the version to install.

## Hosting Semaphore UI on Fly.io

Semaphore is one Go program that serves the web page and runs the jobs. The image already has Ansible, Terraform, OpenTofu, Terragrunt, Python and Bash. Large playbooks can need more `memory` under `[[vm]]` in `fly.toml`.

This template runs Semaphore UI on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database and `config.json`, which holds the key that encrypts your saved SSH keys and passwords.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. Nobody can sign up: add people under Users, then to a project under Team.
2. Add an SSH key in Key Store, a Git repository in Repositories and your servers in Inventory. Then create a task template and run it.
3. Give Terraform and OpenTofu a remote backend for their state, such as an S3 bucket. Without one, a restart deletes the state file, which sits in `/tmp`.
4. Schedules use UTC. To change that, set `SEMAPHORE_SCHEDULE_TIMEZONE` under `[env]` in `fly.toml` and deploy.
5. An update changes the database. Before one, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume daily and keeps each snapshot for 5 days. For your own backup, run `apk add sqlite` and then `sqlite3 /var/lib/semaphore/database.sqlite ".backup /tmp/semaphore.db"` in `fly ssh console`. Copy off `/tmp/semaphore.db` and `/var/lib/semaphore/config/config.json` with `fly ssh sftp get`. Keep both private: together they unlock every saved key.

## Why run Semaphore UI on Fly.io

- **Nightly jobs don't need a laptop.** The Machine stays on, so schedules run.
- **Saved SSH keys are encrypted twice.** Semaphore encrypts them in its database, and the Volume under it is encrypted at rest.
- **Jobs can reach your other Fly.io apps privately.** A playbook can call an app in the same organization at its `.internal` address.

## Questions

### What happens if I lose the encryption key?

Semaphore can't read the SSH keys and passwords in Key Store, and you enter each one again. The key is in `config.json`: back that file up with the database.

### Who can run commands on my servers?

In each project, a Task Runner can only start the task templates that exist, and a Guest can only read. A Manager or an Owner can change what a template runs, so they can run any command on that project's servers and on the Machine. A job there can read `config.json` and the database, which unlock every project's keys.

### Can it manage servers on a closed network?

Yes, with a runner, a copy of Semaphore that you install inside that network. It connects out to your app to fetch jobs, so the network needs no open port. Set `SEMAPHORE_USE_REMOTE_RUNNER=true` under `[env]` and add the runner under Runners. Every job then runs on a runner.

### How do I reset a lost admin password?

In `fly ssh console`, run `semaphore user change-by-login --login admin --password <new password> --config /var/lib/semaphore/config/config.json`.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then change `SEMAPHORE_WEB_ROOT` in `fly.toml` and deploy, because the web page calls that address.

## Links

- [Semaphore UI website](https://semaphoreui.com)
- [Semaphore UI source on GitHub](https://github.com/semaphoreui/semaphore)
- [Semaphore UI docs](https://semaphoreui.com/docs)
- [Runners](https://semaphoreui.com/docs/admin-guide/runners)
- [Private networking on Fly.io](https://docs.fly.io/networking/private-networking)
