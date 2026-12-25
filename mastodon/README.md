# Mastodon

[Mastodon](https://joinmastodon.org) is a social network that nobody owns: each server has its own people and rules, and they all talk to each other. This template runs Mastodon 5.0.4 from the official images.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with four containers: `web`, `sidekiq` for background jobs, `streaming` for live updates, and `nginx` in front of them. Only nginx takes requests from outside.
- **Managed Postgres,** Developer plan, for accounts and posts.
- **Upstash Redis,** Fixed 250 MB, for the job queue and the home feeds.
- **One volume:** 5 GB at `/opt/mastodon/public/system`, for photos, videos and avatars. It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Five generated secrets:** `SECRET_KEY_BASE`, the three `ACTIVE_RECORD_ENCRYPTION_*` keys and `VAPID_PRIVATE_KEY`. Keep them as they are. Mastodon can't read its encrypted data with other ones, and phones and browsers get no more notifications after a new `VAPID_PRIVATE_KEY`, until each person signs in again.
- **Four mail settings,** also as secrets, with placeholder values until you set them.

**Why nginx:** the web app and the live updates are two programs, and browsers want both at one address. The nginx settings are the `files` entry in `containers.json`, in base64.

**Why its own `config/vapid.yml`:** phone and browser notifications need a pair of push keys. Mastodon reads the pair from this file, and the template's version computes the public key from `VAPID_PRIVATE_KEY`, so notifications work from the start. The file is in `containers.json` too, for `web` and `sidekiq`.

**Why a volume and not a bucket:** other servers and visitors load media straight from its address, and the bucket a template makes is private.

Each deploy runs `bundle exec rails db:prepare` first, Mastodon's own command that creates and updates the database.

## Monthly cost

About $28.14 in Ashburn (`iad`): $13.39 for the Machine, $4 for Postgres, $10 for Redis and $0.75 for the volume. Outbound data is extra.

## First sign-in

1. **Decide on the address.** Handles look like `@you@<app>.fly.dev`, and Mastodon can't change that part later. For your own domain, follow [Your own domain](#your-own-domain) before you make an account.
2. Make your owner account. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer. Use an email address that can get mail, because Mastodon checks its domain:

   ```sh
   fly ssh console -a <app> --container web -C "tootctl accounts create <username> --email <email> --confirmed --approve --role Owner"
   ```

   It prints your password once.
3. Sign in at `https://<app>.fly.dev/auth/sign_in`, then change the password under **Preferences > Account**.
4. Under **Administration > Server settings**, add a name, a description and a contact. Sign-up is closed until you open it there under **Registrations**.
5. If your address has the word "mastodon" in it, such as `my-mastodon.fly.dev`, paste this line under **Administration > Server settings > About**, in **Extended description**. Mastodon's [trademark policy](https://joinmastodon.org/trademark) asks for it, and visitors see it on your About page:

   ```text
   This server is not affiliated with or endorsed by Mastodon GmbH or Mastodon Inc.
   ```

## Your own domain

Do this before you make the first account.

1. Run `fly certs add <domain> -a <app>` and add the DNS records that it shows.
2. After a dashboard launch, run `fly config save -a <app>` in an empty folder.
3. In `fly.toml`, change `LOCAL_DOMAIN` under `[env]` to your domain, then run `fly deploy`.

Mastodon then answers only at the new address. Leave the word "Mastodon" out of the domain: its [trademark policy](https://joinmastodon.org/trademark) doesn't allow it there. In a subdomain, it asks for the line in step 5 above.

## Email

Until you connect a mail server, Mastodon sends no email. New people can't confirm their address, so they can't join, and nobody can reset a password. The rest works.

```sh
fly secrets set -a <app> SMTP_SERVER=<server> SMTP_LOGIN=<user> SMTP_PASSWORD=<password> SMTP_FROM_ADDRESS=<address>
```

The port is 587. For another one, change `SMTP_PORT` under `[env]` in `fly.toml` and run `fly deploy`.

## Known limits

- **The address in handles is fixed.** Mastodon can't change `LOCAL_DOMAIN` once accounts exist.
- **Search finds people, hashtags and links, not words in posts.** That needs Elasticsearch, which this template doesn't include.
- **Media from other servers fills the volume.** Under **Administration > Server settings > Content retention**, set **Media cache retention period** to 7 days or so. Mastodon loads a file again when someone opens it.
- **The size fits a small community.** With 14 visitors and three signed-in people loading pages without a pause, and photos going up at the same time, no request failed and at least 430 MB stayed free.
- **One Machine only.** The media is on its volume. A deploy or a restart stops Mastodon for about 25 seconds. Other servers send again what they couldn't deliver.
- Not tested: a custom domain, notifications on a real phone, video uploads, and an upgrade to a new version.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the containers in its `machine_config` line, and the commands below read it.
- **Back up before an update:** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day. For the media, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID).
- **Update:** read the [release notes](https://github.com/mastodon/mastodon/releases) first. Then change the version and its `@sha256` digest in three places: the `image` line in `fly.toml`, and the `sidekiq` and `streaming` images. Run `fly deploy`. A new tag with the old digest deploys the old version.
- **Your own copy of the database:** run `fly mpg proxy <cluster id>`, then `pg_dump` against it on your computer.
- **Keep the secrets with your backups.** Run `fly ssh console -a <app> --container web -C "printenv"` and save `SECRET_KEY_BASE`, the three `ACTIVE_RECORD_ENCRYPTION_*` values and `VAPID_PRIVATE_KEY`.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`. For a server with many follows, also raise `SIDEKIQ_CONCURRENCY` under `[env]` from its default of 5.

## Troubleshooting

- **`email unreachable` when you make an account.** The address's domain can't get mail. Use a real one.
- **You lost the owner password and have no mail server.** Run `fly ssh console -a <app> --container web -C "tootctl accounts modify <username> --reset-password"`. It prints a new one.
- **New people wait at "Check your inbox".** The mail settings are missing or wrong. Until you fix them, confirm a person with `tootctl accounts modify <username> --confirm`.
- **Your home feed is empty.** A new server knows nobody. Search for a full handle, such as `@name@server`, and follow it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 144 s |

A new post reached a follower's live stream in about half a second (20 posts, the slowest 2.4 seconds), so the job queue has no delay with Upstash Redis. A post with a photo reached a second test server in 2.4 seconds, and replies, likes and deletes went both ways. With the keys from the launch, a mention reached a client of Mozilla's push service in 2.3 seconds. Posts and media survived a restart.

The logo is [`android-chrome-512x512.png`](https://github.com/mastodon/mastodon/blob/v5.0.4/app/javascript/icons/android-chrome-512x512.png) from the Mastodon repository.
