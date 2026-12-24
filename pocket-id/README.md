# Pocket ID

[Pocket ID](https://pocket-id.org) lets you sign in to your self-hosted apps with a passkey. It is an OpenID Connect provider: apps such as Grafana, Immich or Outline send people to it to sign in, and nobody has a password. This template runs the official image, version 3.4.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/app/data`, for the SQLite database, the signing keys and uploaded logos. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `ENCRYPTION_KEY`, which encrypts the signing keys and other secrets in the database. Lose it and Pocket ID can't read them.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/signup/setup` right after the deploy and create the admin account. Until you do, anyone who opens the URL can.
2. Add a passkey when Pocket ID asks. It is the only way to sign in.
3. In **Settings**, select **Add client** for each app, with its callback URL. Pocket ID shows the client ID and secret to give the app.

Sign-up for other people is off. Invite them from **Settings**, **Users**.

## Known limits

- **The address is part of every token.** `APP_URL` is set to `https://<app>.fly.dev`. To use your own domain, add it with `fly certs add`, change `APP_URL` in `fly.toml` and deploy, then update the apps that use Pocket ID.
- **256 MB is the size.** Ten clients that each read the list of OIDC clients without a pause got 1,572 answers in a minute, with none failed and 139 MB free.
- **One Machine only.** The data is in SQLite on one volume.
- **The image has no shell,** so `fly ssh console` can run only `/app/pocket-id` and its commands.
- **Sign-in limits are per visitor address.** `TRUSTED_PLATFORM = "Fly-Client-IP"` in `fly.toml` makes Pocket ID count each visitor's own address.
- Not tested: a real sign-in with a passkey from another app, email and LDAP. The test made the admin and an OIDC client through Pocket ID's API.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** Fly.io's daily snapshots are kept 5 days. `fly volumes update <volume id> --snapshot-retention 60` keeps new ones for 60. A restored copy starts only with the same `ENCRYPTION_KEY`, so don't change that secret or delete the app.
- **Let people sign in to an app:** a new client lets nobody in, you included. Open **Administration**, then **Clients**, and choose who can sign in on the client's **Access** tab.
- **Add a person:** open **Administration**, then **Users**, then **Add user**. Then choose **Login code** and send them the link.
- **Add a spare passkey:** open **My account**, then **Passkeys**, on another device.
- **Your own domain, best on the first day:** passkeys belong to one address, so after `APP_URL` changes, everyone needs a new one. Sign in with the link command under Troubleshooting and add yours again.

## Troubleshooting

- **You lost your passkey, or closed the tab before you added one.** Make a sign-in link: `fly ssh console -a <app> -C "/app/pocket-id one-time-access-token <username>"`.
- **The health check fails for the first few seconds after a deploy.** Pocket ID is still starting; it passes within 30 seconds.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 23 s |

The setup made the first user an admin and then closed: a second setup got a 409 and a public sign-up a 403. An OIDC client, the signing key and the admin's session survived a restart, a redeploy and an upgrade from 3.2.0.

On Dec 24, one address tried wrong login codes until it was refused. Another address could still try, and a faked address header didn't get around the limit.

The logo is [`frontend/static/img/static-logo.svg`](https://github.com/pocket-id/pocket-id/blob/8747fce106914b1fd9bed746779390685b25de6d/frontend/static/img/static-logo.svg) from the Pocket ID repo.
