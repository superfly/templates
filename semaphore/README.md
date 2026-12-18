# Semaphore UI

[Semaphore UI](https://semaphoreui.com) runs Ansible playbooks, Terraform and OpenTofu from a web page: on a button, on a schedule, or from a webhook, with a log of each run. This template runs the official image, version 2.20.26, with its data in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/var/lib/semaphore`, for the database and `config/config.json`. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Two secrets from the form:** `SEMAPHORE_ADMIN_EMAIL` and `SEMAPHORE_ADMIN_PASSWORD`. Semaphore makes the admin from them on its first start.
- Semaphore makes its own keys for sessions and for the SSH keys and passwords you save, in `config.json` on the volume.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Save the admin password that the launch shows.
2. Open the app and sign in as `admin`, or with your admin email.
3. Add the SSH key of your servers under **Key Store**, a Git repository with your playbooks under **Repositories**, an inventory and a task template. Then run the template.

## Known limits

- **Semaphore needs servers to work on.** It runs Ansible from this Machine, over SSH, to the hosts in your inventory. Use [Fly.io private networking](https://fly.io/docs/networking/private-networking/) or public addresses to reach them.
- **512 MB is the size.** At 256 MB the API held 10 clients, but the Machine stopped answering one minute into a playbook run. At 512 MB a playbook run left 248 MB free.
- **One Machine only.** The database is SQLite on one volume.
- **The admin email and password are read on the first start only.** Change the password later in Semaphore, under **Users**.
- **Keep `config.json`.** It holds the key that encrypts your saved SSH keys. Without it they can't be read.
- **Repositories are cloned into `/tmp`,** which is empty after each restart. Semaphore clones them again on the next run.
- **An upgrade changes the database.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: a run against a remote server over SSH, schedules, email and an upgrade.

## Troubleshooting

- **The Machine stops answering during a run.** It is out of memory. Keep 512 MB, or more for big playbooks: `fly scale memory 1024`.
- **Sign-in fails after you changed `SEMAPHORE_ADMIN_PASSWORD`.** Semaphore reads it on the first start only. Change the password in Semaphore.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 40 s |

The admin signed in by name, a project, an SSH key and the session survived a restart and a redeploy, and a playbook ran on the Machine.

The logo is [`web/public/favicon.svg`](https://github.com/semaphoreui/semaphore/blob/9cd4c92dd417d765f00ce7c80d73521dcae34125/web/public/favicon.svg) from the Semaphore repo.
