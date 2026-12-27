# Postiz

[Postiz](https://postiz.com) plans and publishes posts on more than 30 social networks and blogs from one calendar. This template runs version 2.31.0 from the makers' own image, with Temporal, Postgres and Valkey beside it.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB and 512 MB of swap, always on, with four containers. `postiz` has the site, the API and the worker that publishes. `temporal` keeps the schedule and starts each post at its time. `postgres` holds the data of both. `valkey`, a free Redis-compatible store, holds sign-ins to networks that are in progress.
- **One volume:** 5 GB at `/var/lib/postgresql`, for the database (`18`) and your images and videos (`uploads`). It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `JWT_SECRET`, which signs sessions, `ENCRYPTION_KEY`, which encrypts the access tokens of your channels in the database, and a password for Postgres.
- **27 empty secrets:** one for each key in the table below, and `OPENAI_API_KEY` and `RESEND_API_KEY`. A container can't start without a secret that it lists, so they exist from the start, and you fill in only those you need.

Temporal, Postgres and Valkey listen on `127.0.0.1` only, so nothing outside the Machine can reach them. Other apps in your organization can reach these ports on the private network:

- **3000 and 4200:** Postiz's API and its site, which ask for a sign-in. The public address has both too.
- **3002:** the worker that publishes. It only answers a health check, at `/health/status`.

Destroying the app also destroys the volume.

## Monthly cost

About $27.54 in Ashburn (`iad`): $26.79 for the Machine and $0.75 for the volume. Each 5 GB that the volume grows adds $0.75. Outbound data is extra. [X charges for each post](https://docs.x.com/x-api/getting-started/pricing), and OpenAI bills you for the AI features.

## First sign-in

1. **Create your account at once,** with an email and a password. The first person who signs up owns this Postiz. After that, sign-up is closed. The Google button works only with the YouTube keys from the table below.
2. Choose **Add Channel**. These ask only for your own login, a token or a key from your profile: Bluesky, WordPress, Dev.to, Hashnode, Lemmy, Nostr and Listmonk.
3. For the other networks, set up their keys first: see below.
4. Choose **Create Post**, pick a channel and a time.

## Connect a social network

Most networks let an app post only with keys that you make in the network's developer portal. Postiz has a [guide for each network](https://docs.postiz.com/self-host/providers/overview). Some, such as Meta, TikTok and YouTube, review your app first, and that can take weeks.

1. In the portal, use `https://<app>.fly.dev/integrations/social/<network>` as the redirect address. `<network>` is in the table.
2. Set the keys in one command. The app restarts with them:

   ```
   fly secrets set -a <app> LINKEDIN_CLIENT_ID=<id> LINKEDIN_CLIENT_SECRET=<secret>
   ```

3. In Postiz, choose **Add Channel**.

| Network | `<network>` | Secrets |
|---|---|---|
| X | `x` | `X_API_KEY`, `X_API_SECRET` |
| LinkedIn | `linkedin`, `linkedin-page` | `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET` |
| Facebook, Instagram (Facebook Business) | `facebook`, `instagram` | `FACEBOOK_APP_ID`, `FACEBOOK_APP_SECRET` |
| Threads | `threads` | `THREADS_APP_ID`, `THREADS_APP_SECRET` |
| YouTube | `youtube` | `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET` |
| TikTok | `tiktok` | `TIKTOK_CLIENT_ID`, `TIKTOK_CLIENT_SECRET` |
| Pinterest | `pinterest` | `PINTEREST_CLIENT_ID`, `PINTEREST_CLIENT_SECRET` |
| Reddit | `reddit` | `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET` |
| Discord | `discord` | `DISCORD_CLIENT_ID`, `DISCORD_CLIENT_SECRET`, `DISCORD_BOT_TOKEN_ID` |
| Slack | `slack` | `SLACK_ID`, `SLACK_SECRET` |
| Mastodon | `mastodon` | `MASTODON_CLIENT_ID`, `MASTODON_CLIENT_SECRET` |
| Telegram | none | `TELEGRAM_TOKEN`, `TELEGRAM_BOT_NAME` |

Without its keys, you get an error from Postiz or the network when you add the channel.

- **X** takes credits that you buy first, and a post with a link costs much more. `STRIP_LINKS_FROM_X_POSTS = "true"` under `[env]` in `fly.toml`, and a `fly deploy`, makes Postiz take links out of X posts.
- **TikTok** shows the posts of an app that it hasn't reviewed only to you, whatever you choose in Postiz.

**Any other key needs two edits.** Set the secret, then add its name to the `secrets` list of the `postiz` container, in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Run `fly deploy`.

## Known limits

- **A restart or a deploy takes the site down for about a minute.** Posts that come due in that time go out when Postiz is back.
- **One Machine only.** A second one would be a separate, empty Postiz.
- **Never change `JWT_SECRET` or `ENCRYPTION_KEY`.** Postiz encrypts data with both. Without the right `ENCRYPTION_KEY`, you must connect every channel again.
- **Uploads are public.** Social networks fetch your images and videos from Postiz, so anyone with a file's long, random address can open it.
- **Smaller sizes don't work.** With two CPUs, Postiz uses about as much CPU at rest as Fly.io gives a Machine of that size. In the test, one restart then took over three minutes.
- **AI video clipping isn't set up.** It needs Cloudflare R2 storage and accounts at two more services.
- Not tested: a real post on a network that needs keys, the AI features, email, a custom domain and an upgrade.

## Add people

A new person can only make an account while sign-up is open.

1. In `fly.toml`, set `DISABLE_REGISTRATION = "false"` under `[env]`, and run `fly deploy`.
2. In Postiz, open **Settings > Teams**, add the person, and send them the link. It works for two days.
3. When they have joined, set the value back to `"true"` and deploy again. While sign-up is open, anyone who finds the address can make an account, with a separate, empty calendar.

## Show a draft to a client

Open the preview of a post in the calendar and choose **Share with a client**. The link opens without an account, and a visitor who gives a name can comment. Anyone with the link can read the draft.

Don't add a client to the team for this. Everyone on the team sees every channel and every draft, and a channel group is only a filter.

## Email

Postiz works without email. With it, Postiz sends password resets, team invitations and a note when a post fails. Set your [Resend](https://resend.com) key with `fly secrets set -a <app> RESEND_API_KEY=<key>`, add these lines under `[env]` in `fly.toml`, and run `fly deploy`:

```toml
EMAIL_PROVIDER = "resend"
EMAIL_FROM_ADDRESS = "<address on your domain>"
EMAIL_FROM_NAME = "<name>"
```

New accounts then have to confirm their address first.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Copy the database to your computer:**

  ```
  fly ssh console -a <app> --container postgres -C "pg_dump -h 127.0.0.1 -U postiz postiz" > postiz.sql
  ```

  It holds your posts, and the access tokens of your channels, encrypted. To use it with a new app, you also need the two keys: `fly ssh console -a <app> --container postiz -C "printenv JWT_SECRET ENCRYPTION_KEY"` shows them. Images and videos are only in the volume and its snapshots.
- **Snapshot before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update Postiz:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Postiz changes its database when it starts.
- **Check the web server file on an update.** The `postiz` container has its own copy of Postiz's [`nginx.conf`](https://github.com/gitroomhq/postiz-app/blob/v2.31.0/var/docker/nginx.conf), as base64 in `raw_value`, with two changes: uploads are at `/var/lib/postgresql/uploads/`, and `proxy_cookie_domain fly.dev $host;` makes the sign-in cookie work on `fly.dev`. If the new version changed that file, make the same two changes in the new one.
- **Update Temporal, Postgres or Valkey:** take a snapshot first, then change the version and the digest in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch, and run `fly deploy`. Go up one minor version of Temporal at a time, and stay on Postgres 18: a new major version can't read the old files.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `MAIN_URL` and `FRONTEND_URL` to `https://<domain>` and `NEXT_PUBLIC_BACKEND_URL` to `https://<domain>/api` under `[env]` in `fly.toml`, and run `fly deploy`. Change the redirect address at each network too.

## Troubleshooting

- **You lost your password and have no email set up.** Run `fly ssh console -a <app> --container postgres -C "psql -h 127.0.0.1 -U postiz postiz"`, then these lines with your email and a new password:

  ```sql
  CREATE EXTENSION IF NOT EXISTS pgcrypto;
  UPDATE "User" SET password = crypt('<new password>', gen_salt('bf', 10)) WHERE email = '<email>';
  ```

- **"Registration is disabled" on your first visit.** Someone made an account before you. If the Postiz is new and empty, destroy the app and launch it again.
- **A network says that the app or client ID is wrong.** Its keys are empty or have a typing error. Set them again, and compare the redirect address letter for letter.
- **A post failed.** Open it in the calendar to see the network's answer. `fly logs -a <app>` has the details.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 3 min 9 s |

The test signed up the first owner in a browser, saw the next visitor refused, and invited two teammates. It connected a WordPress site and published posts at their time, one with an image. Posts that came due during a restart and during a stop went out once each when Postiz was back. The account, an upload and the schedule survived redeploys. The volume grew from 5 GB to 10 GB in under a minute when it was more than 80% full, with no restart. In the database, a channel's token was encrypted. A draft's link opened without an account, and a visitor's comment was saved. The password reset and the database copy above worked, and five people working without a pause for 25 seconds had no errors.

The logo is [`postiz.svg`](https://github.com/gitroomhq/postiz-app/blob/326cae9e8efc97794a8d75a42301b92425e0de50/apps/frontend/public/postiz.svg) from the Postiz repo.
