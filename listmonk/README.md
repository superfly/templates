# Listmonk

[Listmonk](https://listmonk.app) is a newsletter and mailing list manager: lists, sign-up forms, campaigns, transactional mail and results, in one small program. This template runs the official image, v6.2.0. Sending mail needs an SMTP provider of your own.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on. Campaigns run on a schedule, and unsubscribe links, click links and images in sent emails point to it.
- **One 1 GB volume** at `/listmonk/uploads`, for the images you upload.
- **One Managed Postgres cluster** on the Developer plan, for subscribers, campaigns and settings.
- **One generated secret:** `LISTMONK_ADMIN_PASSWORD`, the password of the first admin.

The release command runs `./listmonk --install --idempotent --yes`, which creates the tables and the admin on the first deploy and does nothing after that, then `./listmonk --upgrade --yes`, which runs migrations. Both come from Listmonk's own compose file. Destroying the app also destroys its volume, but it leaves Postgres, which keeps costing money until you destroy it too.

## Monthly cost

About $6.34 in Ashburn (`iad`): $2.19 for the Machine, $0.15 for the volume and $4 for Postgres. Your email provider and outbound data are extra.

## First sign-in

1. Sign in at `https://<app>.fly.dev/admin` as `admin`, with the generated password, which the deploy shows once. By hand, read it with `fly ssh console -a <app> -C "printenv LISTMONK_ADMIN_PASSWORD"`.
2. Under **Settings > General**, set **Root URL** to `https://<app>.fly.dev`, with no slash at the end, and set the default "from" address to one that your provider lets you use. Until you set the Root URL, links in emails point to `localhost`.
3. Under **Settings > SMTP**, replace the example server with your provider's server, port, username and password, and send a test.
4. Delete the sample list, subscribers and campaign that Listmonk creates.

## Known limits

- **No mail goes out without an SMTP provider,** such as Amazon SES, Postmark or Mailgun. Password resets and opt-in emails need it too.
- **The admin password is read only by the first install.** Changing the secret later changes nothing. Change the password in Listmonk.
- **Postgres connections.** The Developer plan allows 20, and Listmonk's default is 25. `fly.toml` sets 15.
- **Sending speed.** The defaults sent 5,000 emails in about a minute. Lower the rate under **Settings > Performance** if your provider allows less.
- **256 MB held a light load:** an import of 5,000 subscribers, a campaign to all of them, and 25 seconds of steady requests for a public page.
- Not tested: a real email provider, bounces, a very large list, sign-in with OpenID Connect, a custom domain, and a Postgres plan above Developer.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too: run `fly mpg proxy <cluster id>`, then `pg_dump` on your computer.
- **Images** are on the volume. Fly.io takes a snapshot of it each day and keeps it for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Check that the two commands in `release_command` are still in Listmonk's [docker-compose.yml](https://github.com/knadh/listmonk/blob/master/docker-compose.yml).
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then change **Root URL**. Links in emails that you already sent keep the old address, so leave the app's `fly.dev` address on.

## Troubleshooting

- **"There are 1 pending database upgrade(s)" in the logs, and the app stops.** The release command didn't run. Run `fly deploy` with the `[deploy]` section in `fly.toml`.
- **Links in emails point to `localhost`.** Set the Root URL, step 2 above.
- **A campaign pauses by itself.** Listmonk pauses it after too many send errors. Check **Settings > SMTP** and the log under **Settings > Logs**.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 16 s |

Sign-in, an import, an image upload and a campaign to a test mail server worked, and all of it was kept after a restart and a redeploy. An upgrade from 6.1.0 to 6.2.0 was tested with Docker, not on Fly.io, and kept its data.

The logo is [`logo.svg`](https://github.com/knadh/listmonk/blob/ef0a75872463f10a4848af6c547d1c057405453a/static/public/static/logo.svg) from the Listmonk repo.
