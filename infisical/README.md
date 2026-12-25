# Infisical

[Infisical](https://infisical.com) keeps API keys, passwords and certificates in one place, and gives each app and person only the ones they need. This template runs the official image, `v0.167.31`.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on. It has no volume: everything is in Postgres.
- **One Managed Postgres cluster** on the Developer plan.
- **One Upstash Redis database** on the 250 MB fixed plan, for background jobs and rate limits. It doesn't evict keys, which Infisical needs.
- **Three generated secrets:** `ENCRYPTION_KEY`, `AUTH_SECRET` and `INSTANCE_SETUP_TOKEN`.

Destroying the app leaves the Postgres cluster and the Redis database, which keep costing money until you destroy them too.

## Monthly cost

About $27.39 in Ashburn (`iad`): $13.39 for the Machine, $4 for Postgres and $10 for Redis. Outbound data is extra.

## First sign-in

1. Copy the setup token: `fly ssh console -a <app> -C "printenv INSTANCE_SETUP_TOKEN"`
2. Open `https://<app>.fly.dev/admin/signup` now, before you store anything. Create the Super Admin and paste the token. Nobody can make this account without it.
3. Name your organization, and leave **Invite only** on.
4. Save the encryption key somewhere outside Infisical: `fly ssh console -a <app> -C "printenv ENCRYPTION_KEY"`

Then create a project, add a secret, and read it with the [Infisical CLI](https://infisical.com/docs/cli/overview). Set `INFISICAL_DOMAIN=https://<app>.fly.dev` so the CLI uses your server and not Infisical's own.

## Known limits

- **`ENCRYPTION_KEY` opens every secret.** Without it, a database backup can't be read. Keep a copy somewhere other than Infisical.
- **Paid features are off.** The free edition has no secret rotation, dynamic secrets, point-in-time recovery, custom roles, approvals, audit logs, SAML or OIDC sign-in, LDAP or SCIM. They need a license from Infisical.
- **No email yet.** Invites and password resets need your SMTP server: set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, `SMTP_FROM_ADDRESS` and `SMTP_FROM_NAME` with `fly secrets set`.
- **One Machine.** Your apps can't fetch secrets while it restarts, which takes a minute or two. Infisical's docs suggest more memory and CPU for a busy production server.
- **1 GB of memory is too small.** The app didn't start with it.
- **Redis needs `?family=0`** at the end of `REDIS_URL`: its private address is IPv6 only. The template adds it.
- Not tested: invites, SMTP, secret syncs, a paid license and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Keep the encryption key.** `fly ssh console -a <app> -C "printenv ENCRYPTION_KEY"` prints it. A restored backup needs the same key. Never change it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Infisical updates its own database when it starts, so read its [release notes](https://github.com/Infisical/infisical/releases) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `SITE_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **"The setup token is missing or incorrect."** Copy it again with the command above, with no spaces around it.
- **The app doesn't start after you add settings.** `fly logs -a <app>` names the setting that Infisical refused.
- **`ENOTFOUND` in the logs.** `REDIS_URL` lost its `?family=0`. Set it again with that ending.
- **The CLI says you aren't signed in, or shows no projects.** It is talking to Infisical's own server. Set `INFISICAL_DOMAIN` as above.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 54 s |

A wrong setup token was refused, and the right one made the Super Admin. A project and a secret were made, and the secret read back the same after a restart.

The logo is the mark from [`img/logoname-black.svg`](https://github.com/Infisical/infisical/blob/96a07f87989270b49cf6f56adf98546e6200253e/img/logoname-black.svg) in the Infisical repo.
