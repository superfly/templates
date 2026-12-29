# Zulip

[Zulip](https://zulip.com) is team chat where every conversation has a topic, so you can read what matters and skip the rest. This template runs the official server image, version 13.5, with Zulip's own Postgres image beside it.

## What it creates

- **One Machine:** `shared-cpu-4x` with 3 GB and 2 GB of swap, always on, with five containers: `zulip` (the app), `postgres` (messages and accounts), `rabbitmq` (waiting jobs), `valkey` (rate limits and short-lived data) and `memcached` (the cache).
- **One volume:** 10 GB at `/zulip-data`, for the database, the uploaded files and Zulip's own keys. It grows by 5 GB when it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume, with all messages.
- **Two generated secrets,** the passwords of Postgres and RabbitMQ. Your email address and four mail settings are secrets too, and two more hold plain folder names. They replace values that the images set, which `[env]` can't do on a Machine with containers.

The memcached container starts with `-l 127.0.0.1`. Its image listens on every address, with no password, and has no other setting for it. Zulip keeps Python objects in this cache, so an app that can write to it could run code in Zulip. Keep the flag in `containers.json` when you update.

Other apps in your Fly.io organization can reach three ports: 80 (Zulip), 5432 (Postgres, with the password) and 25 (Zulip's receiver for incoming email, which is off until you set it up).

## Monthly cost

About $22.28 in Ashburn (`iad`): $20.78 for the Machine and $1.50 for the volume. Each 5 GB that the volume grows adds $0.75. Outbound data is extra.

## First sign-in

1. Print a link that works once. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

```sh
fly ssh console -a <app> --container zulip -C "/sbin/entrypoint.sh app:managepy generate_realm_creation_link"
```

2. Open the link, name your organization, and keep **Use `<app>.fly.dev`** checked. The account that you make is the owner. Nobody can make an organization without such a link.
3. Connect a mail server, then invite people.

**Coming from Slack?** See [Zulip's import steps](https://zulip.com/help/import-from-slack). Import first, on a new server, because an import makes its own organization.

## Email

Zulip confirms each new person's address by email, also when they come with an invite link. Until you connect a mail server, nobody can join by themselves. Get the details from an email service, then run:

```sh
fly secrets set -a <app> SETTING_EMAIL_HOST=<server> SETTING_EMAIL_HOST_USER=<user> SECRETS_email_password=<password> SETTING_NOREPLY_EMAIL_ADDRESS=<sender>
```

- Zulip restarts, which takes about a minute. Then test it: `fly ssh console -a <app> --container zulip -C "/sbin/entrypoint.sh app:managepy send_test_email you@example.com"`.
- **Both senders must be allowed by your email service.** Zulip sends most email from `SETTING_NOREPLY_EMAIL_ADDRESS`, and some from the address you gave at launch. To change that one, set `SETTING_ZULIP_ADMINISTRATOR` the same way.
- The port is 587 with TLS. For port 465, change `SETTING_EMAIL_PORT` to `"465"` and replace `SETTING_EMAIL_USE_TLS` with `SETTING_EMAIL_USE_SSL = "True"` in `fly.toml`, then run `fly deploy`. Fly.io blocks port 25.
- **To add someone with no mail server,** make the account yourself. The person can change the password in their settings:

```sh
fly ssh console -a <app> --container zulip -C "/sbin/entrypoint.sh app:managepy create_user --realm= --password <password> <email> '<full name>'"
```

## Known limits

- **Phone notifications are off until you register.** They go through Zulip's own service, which is free for up to 10 users, and for more in many communities ([Zulip's plans](https://zulip.com/plans/#self-hosted)). Add `SETTING_ZULIP_SERVICE_PUSH_NOTIFICATIONS = "True"` under `[env]` in `fly.toml`, run `fly deploy`, then `fly ssh console -a <app> --container zulip --pty -C "/sbin/entrypoint.sh app:managepy register_server"`. By default this also [sends usage statistics](https://zulip.readthedocs.io/en/latest/production/mobile-push-notifications.html#uploading-usage-statistics) to Zulip.
- **A restart or a deploy takes the chat away for about a minute.** Jobs that wait in RabbitMQ at that moment, such as an email that is about to go out, are lost. Messages are in Postgres and stay.
- **Keep four CPUs and 3 GB.** With 10 people at once, half of the pages came within 0.23 seconds, and about 900 MB of memory stayed free. With two CPUs and 2 GB they took 1.8 seconds, and a restart after that load took several minutes. Zulip [asks for 4 GB](https://zulip.readthedocs.io/en/latest/production/requirements.html) from 25 people a day: run `fly scale memory 4096 -a <app>`, and put the same size in `fly.toml`.
- **One Machine only.** The database and the files are on one volume.
- Not tested: phone notifications, the phone and desktop apps, an import from Slack, sign-in through an identity provider, incoming email, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Zulip changes its database when it starts, and the old image doesn't change it back.
- **Update Zulip:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [release notes](https://zulip.readthedocs.io/en/latest/overview/changelog.html) first.
- **The other four images** are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Stay on Postgres 18: a new major version can't read the old files. Zulip rebuilds its Postgres image often under the one tag `18`, so an update there changes only the digest.
- **Back up** the messages, the files and Zulip's keys in one file, and keep it outside Fly.io:

```sh
fly ssh console --container postgres -C "pg_dump -U zulip -Fc -f /zulip-data/zulip.dump zulip"
fly ssh console --container zulip -C "tar -cf /zulip-data/backup.tar -C /zulip-data zulip.dump uploads zulip-secrets.conf"
fly ssh sftp get --container zulip /zulip-data/backup.tar zulip-$(date +%F-%H%M).tar && fly ssh console --container zulip -C "rm /zulip-data/zulip.dump /zulip-data/backup.tar"
```

  Zulip's own `app:backup` command doesn't work here. Its image has the tools of Postgres 14, which refuse to read Postgres 18, so its daily backup is off.
- **Restore,** also into a new app from this template. It replaces the database and the keys, and puts the files back. In the first line, put the name of your backup file:

```sh
fly ssh sftp put --container zulip zulip-<date>.tar /zulip-data/backup.tar
fly ssh console --container zulip -C "su zulip -c /home/zulip/deployments/current/scripts/stop-server"
fly ssh console --container zulip -C "tar -xf /zulip-data/backup.tar -C /zulip-data"
fly ssh console --container postgres -C "pg_restore -U zulip --clean --if-exists -d zulip /zulip-data/zulip.dump"
fly ssh console --container zulip -C "rm /zulip-data/zulip.dump /zulip-data/backup.tar"
fly apps restart <app>
```

- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, set `SETTING_EXTERNAL_HOST` in `fly.toml` to the domain, and run `fly deploy`.

## Troubleshooting

- **"Organization creation link required", or "expired or invalid".** The link works once. Run the command in First sign-in again.
- **The page doesn't open in the first minutes.** The first start builds the database, which takes 2 to 3 minutes. `fly checks list -a <app>` shows `passing` when it is ready.
- **"Zulip needs to send email" at the top of the page.** No mail server is set. See Email.
- **An invited person gets no email.** Run the test command in Email. It prints the mail server's answer, such as `Username and Password not accepted`.
- **You lost the owner password and have no mail server.** Set a new one: `fly ssh console -a <app> --container zulip --pty -C "/sbin/entrypoint.sh app:managepy change_password --realm= <email>"`. It asks for the password twice, and doesn't show it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.41 | `iad` | 215 s |

The launch ran in a development build of flyctl, and the rest in v0.5.41. In a browser: the link made the organization and its owner, and the same link was refused after that. An invited person got the email from a test mail server and joined. An account made with the command signed in, and a wrong password was refused. A message reached a second person in 0.3 seconds, and search found it by another form of its words. An uploaded file, the messages and a changed setting stayed after a redeploy (58 s) and a restart (51 s). A backup went into a second new app, with its messages, file, setting and sign-in keys. An unread message sent an email about two minutes later. With Gmail's server and a made-up password, Zulip showed Gmail's refusal. Another app in the organization reached ports 80, 25 and 5432, and was refused on all others, memcached's included. Zulip logged the visitor's own address. 10 people at once for 40 seconds got 1,654 answers with no errors.

The logo is [`static/images/logo/zulip-icon-circle.svg`](https://github.com/zulip/zulip/blob/c2f9db4602a1b88285036313006332d7d0b0782e/static/images/logo/zulip-icon-circle.svg) from the Zulip repo.
