# Misskey

[Misskey](https://misskey-hub.net/en/) is a social network that you run yourself: short posts, emoji reactions, channels, chat and a file drive, connected to other servers through the fediverse. This template runs Misskey 2026.12.0 from the official image.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with two containers: `misskey`, and `valkey` for the job queue and the timelines. Only Misskey takes requests from outside.
- **Managed Postgres,** Developer plan, for accounts and posts.
- **One volume:** 5 GB at `/misskey/files`, for uploads and Valkey's data. It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One secret:** `DATABASE_PASSWORD`, from Managed Postgres.

Misskey's settings file, `default.yml`, is the `files` entry in `containers.json`, in base64. It holds no secret:

```yaml
port: 3000
trustProxy:
  - 172.16.0.0/12
  - 66.241.124.0/23
  - 2a09:8280:1::/48
db: {}
redis:
  host: 127.0.0.1
  port: 6379
id: aidx
```

`trustProxy` lists Fly.io's proxy addresses, so Misskey counts sign-in attempts for each visitor and not for everyone together. The address of the site and the database come from `[env]` and the secret.

At each start, Misskey's own start command updates the database first.

## Monthly cost

About $18.14 in Ashburn (`iad`): $13.39 for the Machine, $4 for Postgres and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. **Decide on the address.** Handles look like `@you@<app>.fly.dev`, and Misskey can't change that part later. For your own domain, follow [Your own domain](#your-own-domain) before you make an account.
2. Open `https://<app>.fly.dev` right away. The first person there becomes the admin.
3. Leave **Initial password for setup** empty, and pick a username and a password. Save the password: Misskey has no command that resets it.
4. Answer the setup questions. **Single User server** and **Group server** keep sign-up closed. **Public server** opens it to anyone.
5. For **Do you want to connect to the Fediverse?**, choose **Yes** to follow people on other servers. The default is **No**. You can change it later under **Control Panel > General > Federation**.

To let someone in while sign-up is closed, make a code under **Control Panel > Invite**. Each code works once.

## Your own domain

Do this before you make the first account.

1. Run `fly certs add <domain> -a <app>` and add the DNS records that it shows.
2. After a dashboard launch, run `fly config save -a <app>` in an empty folder.
3. In `fly.toml`, change `MISSKEY_URL` under `[env]` to `https://<domain>`, then run `fly deploy`.

## Email

Misskey works without email, but then nobody can get a link to reset a password. An admin can reset it for them on the person's page in the Control Panel. To send email, fill in **Control Panel > Email server**.

## Known limits

- **The address in handles is fixed.** Misskey's own settings file says not to change it after the first start.
- **Search in posts is off until you allow it.** Turn on **Usage of note search** under **Control Panel > Roles > Role template**. It reads the database directly, so it gets slower as posts add up.
- **A dedicated IPv4 address needs one more line.** Add it to `trustProxy` in the settings file, or everyone who comes in through it shares one limit of 10 sign-in attempts an hour. To put a changed file back, run `base64 < default.yml | tr -d '\n'`, paste the result as `raw_value`, and run `fly deploy`.
- **The size fits a small community.** With 15 visitors posting and reading without a pause, no request failed, most answers took about 0.2 seconds, and 1.4 GB of memory stayed free.
- **One Machine only.** The uploads are on its volume. A deploy or a restart stops Misskey for about 10 to 15 seconds. The queue is on the volume too, so waiting jobs go on after it.
- Not tested: a custom domain, a mail server, servers that run other software than Misskey, phone apps, and an upgrade to a new version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the containers in its `machine_config` line, and the commands below read it.
- **Back up before an update:** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day. For the uploads, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID).
- **Update:** read the [release notes](https://github.com/misskey-dev/misskey/releases) first. Then change the version and its `@sha256` digest in the `image` line of `fly.toml`, and run `fly deploy`. A new tag with the old digest deploys the old version. To update Valkey, change its image in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch.
- **Your own copy of the database:** run `fly mpg proxy <cluster id>`, then `pg_dump` against it on your computer. The keys that prove your accounts to other servers are in it, so a server without its database can't come back under the same address.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`.

## Troubleshooting

- **The setup page says the password is wrong.** The field **Initial password for setup** must be empty.
- **Nobody from other servers shows up.** Federation is off. Turn it on under **Control Panel > General > Federation**.
- **The home timeline is empty.** A new server knows nobody. Search for a full handle, such as `@name@server`, and follow it.
- **A person lost their password.** An admin opens the person's page in the Control Panel and chooses **Reset password**.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 61 s |

Tested with two Misskey servers: a person on one followed a person on the other, a post with a picture arrived in about 3 seconds, and a reaction, a reply and a delete each went across in under a second. A new post showed up on an open page without a reload. A poll that was due to end during a restart still ended, and an uploaded picture was the same after a restart.

The logo is [`512.png`](https://github.com/misskey-dev/misskey/blob/2026.12.0/packages/backend/assets/icons/512.png) from the Misskey repository.
