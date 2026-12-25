# Plane

[Plane](https://plane.so) is an open source project management app: work items on boards and timelines, sprints, and pages your team writes together. This template runs the official all-in-one image of the free Community edition, version 1.5.3.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB, always on, with three containers. `plane` has the whole app: the site, the API, live editing and the background worker. `rabbitmq` holds the job queue. `valkey`, a free Redis-compatible store, holds the cache.
- **One 1 GB volume** for RabbitMQ, so waiting jobs are kept through a restart.
- **One Managed Postgres cluster** on the Basic plan. See [Why the Basic plan](#why-the-basic-plan).
- **One Tigris bucket** for attachments, images and avatars.
- **Two generated secrets:** `SECRET_KEY`, which signs sessions and encrypts the settings you save in the admin area, and `LIVE_SERVER_SECRET_KEY`, which live editing uses.

RabbitMQ and Valkey listen on `127.0.0.1` only, so nothing outside the Machine can reach them. Other apps in your Fly.io organization can reach Plane's site on port 80, its public boards on 3002 and its live editing server on 3005. The API's own port, 3004, listens on IPv4 only, and the private network is IPv6. RabbitMQ gets the same generated password as the Postgres user.

Destroying the app leaves the Postgres cluster and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $52.92 in Ashburn (`iad`): $14.77 for the Machine, $38 for Postgres and $0.15 for the volume. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## Why the Basic plan

Plane opens a new database connection for each request and each background job. In a test on the Developer plan ($4), 45 seconds of heavy use slowed the database so much that a sign-in took more than 40 seconds, and 100 jobs still waited 6 minutes later. On Basic, no job waited after the same load. Light use by one person was fine on Developer.

## First sign-in

1. Open `https://<app>.fly.dev/god-mode/` as soon as it's up. Keep the slash at the end.
2. Fill in your name, email address and a password. You are the instance admin, and nobody else can use that form after you.
3. In the box that opens, choose **Create workspace** and give it a name. Then choose **Redirect to Plane** and sign in with the same email address and password.

## Known limits

- **Create the admin right after the launch.** Until you do, anyone who finds the address can.
- **People join by invitation only.** The template sets `ENABLE_SIGNUP` to `0`, which Plane reads on its first start. To open sign-up, use **Authentication** in `/god-mode/`. Anyone with an account can make another workspace: turn that off under **Workspaces**.
- **No email yet.** Notifications and password resets need your mail server: add it under **Email** in `/god-mode/`. Until then, copy each invitation link from the workspace's **Members** settings and send it yourself, and an admin resets a password with `fly ssh console -a <app> --pty -C "sh -c 'cd /app/backend && python manage.py reset_password you@example.com'"`.
- **Plane's makers offer the all-in-one image for a first look, not for production.** It has the same code as their other images, in one container, so its parts restart and update together.
- **One Machine only.** The job queue is on its volume. A restart or an update stops Plane for about 2 minutes.
- **Keep the 4 CPUs.** The first setup needs them. With 2, it had nearly stopped after 5 minutes in the test, because Fly.io limits how long shared CPUs run at full speed.
- **Files can be up to 25 MB.** Plane's own default is 5 MB. Change `FILE_SIZE_LIMIT` in `[env]`.
- **The Community edition has no importers** for Jira, Linear and others, and no GitHub or Slack sync, time tracking, dashboards or single sign-on through SAML. Those are in Plane's cloud and in its Commercial edition, which is a different image.
- **New secrets need two edits.** A container gets only the secrets that its own list names. After a launch, the containers are in the `machine_config` line of the app's `fly.toml`: add the name to `plane` there, then deploy.
- **Plane sends anonymous usage numbers to its makers** unless you clear the box on the first form. You can turn it off later under **General** in `/god-mode/`.
- Not tested: an upgrade, mail, sign-in with Google, GitHub, GitLab or Gitea, AI features and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Files are in the Tigris bucket, not in this backup.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Plane updates its own database when it starts, and the old image doesn't undo that, so read the [release notes](https://github.com/makeplane/plane/releases) first.
- **Keep the secret key:** `fly ssh console -a <app> -C "printenv SECRET_KEY"`. A restored database can't read its saved mail password without it. Never change it.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `DOMAIN_NAME` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **The page says that Plane didn't start.** The first start builds the database, which takes about 4 minutes. `fly ssh console -a <app> -C "tail -n 3 /app/logs/access/migrator.log"` shows its progress.
- **`fly logs` shows no errors from Plane.** Plane writes them to files in the Machine: `fly ssh console -a <app> -C "tail -n 50 /app/logs/error/api.err.log"`. `worker.err.log` and `live.err.log` are next to it. A restart clears them.
- **History or notifications come late.** `fly ssh console -a <app> --container rabbitmq -C "rabbitmqctl list_queues -p plane name messages"` shows how many jobs wait.
- **Too many requests.** Plane allows one address 30 requests a minute without a sign-in, and 10 sign-in attempts. Wait a minute.
- **The Machine runs out of memory.** Run `fly scale memory 4096 -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 5 min 41 s |

The first visitor made the admin account in a browser. A work item, its history, an uploaded file and a page survived a restart and a redeploy. Two browsers edited one page together. A stranger couldn't sign up, and an invited person joined with a copied link. A published board opened without an account. 60 jobs that waited in RabbitMQ were all done after a restart. From another Machine in the organization, every port of RabbitMQ and Valkey refused the connection.

Load: ten people who listed and created work items without a pause for 45 seconds got 583 answers with no error, 95% of them in 1.1 seconds or less. A third of the memory stayed free.

The logo is [`apps/web/public/icons/icon-512x512.png`](https://github.com/makeplane/plane/blob/940e27cb8a31c153d9a96cc17934235c0149c9c8/apps/web/public/icons/icon-512x512.png) from the Plane repo.
