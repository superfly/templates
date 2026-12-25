# Infisical

[Infisical](https://infisical.com) keeps API keys, passwords and certificates in one place, and gives each app and person only the ones they need. This template runs the official image, `v0.167.31`.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB and 512 MB of swap, always on, with three containers: `infisical` (the app), `postgres` (your encrypted secrets, people and projects) and `valkey` (background jobs, rate limits and the cache). Postgres and Valkey listen on `127.0.0.1` only, so nothing outside the Machine can reach them. Infisical also answers on port 8080 on your organization's private network, where it asks for a sign-in too.
- **One volume:** 3 GB at `/data`, for the database (`postgres` in it) and the job queue (`valkey`). It grows by 1 GB each time it is 80% full, up to 20 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Four generated secrets:** `ENCRYPTION_KEY`, `AUTH_SECRET`, `INSTANCE_SETUP_TOKEN` and `DB_PASSWORD`. Three more secrets, `PGDATA`, `HOST` and `NODE_OPTIONS`, hold plain settings. They replace values that the images set, which `[env]` can't do on a Machine with containers.

Destroying the app deletes the volume, with all your secrets.

## Monthly cost

About $15.23 in Ashburn (`iad`): $14.78 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Copy the setup token: `fly ssh console -a <app> --container infisical -C "printenv INSTANCE_SETUP_TOKEN"`
2. Open `https://<app>.fly.dev/admin/signup` now, before you store anything. Create the Super Admin and paste the token. Nobody can make this account without it.
3. Name your organization, and leave **Invite only** on.
4. Save the encryption key somewhere outside Infisical: `fly ssh console -a <app> --container infisical -C "printenv ENCRYPTION_KEY"`

Then create a project, add a secret, and read it with the [Infisical CLI](https://infisical.com/docs/cli/overview). Set `INFISICAL_DOMAIN=https://<app>.fly.dev` so the CLI uses your server and not Infisical's own. Your other apps in the same Fly.io organization can use `http://<app>.internal:8080`, which stays off the internet.

## Email

1. After a dashboard launch, run `fly config save -a <app>` in an empty folder first.
2. Add these lines under `[env]` in `fly.toml`, with your mail server's values:

   ```toml
   SMTP_HOST = "smtp.example.com"
   SMTP_PORT = "587"
   SMTP_USERNAME = "<user name>"
   SMTP_FROM_ADDRESS = "infisical@example.com"
   SMTP_FROM_NAME = "Infisical"
   ```

3. Run `fly secrets set SMTP_PASSWORD=<password> --stage -a <app>`.
4. Add `{ "env_var": "SMTP_PASSWORD", "name": "SMTP_PASSWORD" }` to the `secrets` of the `infisical` container in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. A container gets only the secrets in its list.
5. Run `fly deploy`.

## Known limits

- **`ENCRYPTION_KEY` opens every secret.** Without it, a database backup can't be read. Keep a copy somewhere other than Infisical.
- **Paid features are off.** The free edition has no secret rotation, dynamic secrets, point-in-time recovery, custom roles, approvals, audit logs, SAML or OIDC sign-in, LDAP or SCIM. They need a license from Infisical.
- **No email until you connect a mail server.** Invites and password resets need one. See [Email](#email).
- **One Machine.** Your apps can't fetch secrets while it restarts, which takes about 30 seconds, or a little longer after an update.
- **The size fits a team, not a big company.** 10 people who opened pages with no pause for 30 seconds, twice in a row, got no errors, 95% of the answers within a second, and about 350 MB of memory stayed free. With two CPUs, requests timed out when the test was repeated. Infisical's docs suggest more memory and CPU for a busy production server.
- **1 GB of memory is too small.** The app didn't start with it.
- Not tested: invites, sending email, secret syncs, a paid license and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Keep the encryption key.** `fly ssh console -a <app> --container infisical -C "printenv ENCRYPTION_KEY"` prints it. A restored backup needs the same key. Never change it.
- **Back up before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Your own copy of the database:** run `fly ssh console -a <app> --container postgres -C "pg_dump -U infisical -Fc -f /data/infisical.dump infisical"`, then `fly ssh sftp get -a <app> --container postgres /data/infisical.dump`. Keep it apart from the encryption key.
- **Restore that copy:** these commands load it into a second database, and replace the old one only after that works. The fifth one empties the cache, which still holds the old values. It also drops the jobs that wait.

  ```sh
  fly ssh console -a <app> --container postgres -C "createdb -U infisical restored"
  fly ssh console -a <app> --container postgres -C "pg_restore -U infisical -d restored /data/infisical.dump"
  fly ssh console -a <app> --container postgres -C "dropdb -U infisical --force infisical"
  fly ssh console -a <app> --container postgres -C "psql -U infisical -d postgres -c 'ALTER DATABASE restored RENAME TO infisical'"
  fly ssh console -a <app> --container valkey -C "valkey-cli flushall"
  fly apps restart <app>
  ```

- **Move to a new app:** launch the template again, and copy the dump there with `fly ssh sftp put -a <new app> --container postgres infisical.dump /data/infisical.dump`. Restore it as above, but in place of the restart run `fly secrets set ENCRYPTION_KEY=<old key> -a <new app>`, which restarts the app too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Infisical updates its own database when it starts, so read its [release notes](https://github.com/Infisical/infisical/releases) first.
- **Postgres and Valkey** are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Stay on Postgres 16: a new major version can't read the old files.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `SITE_URL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **"The setup token is missing or incorrect."** Copy it again with the command above, with no spaces around it.
- **The app doesn't start after you add settings.** `fly logs -a <app>` names the setting that Infisical refused.
- **The CLI says you aren't signed in, or shows no projects.** It is talking to Infisical's own server. Set `INFISICAL_DOMAIN` as above.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 94 s |

A wrong setup token was refused, and the right one made the Super Admin. 60 secrets read back the same after a restart, and 5 after an update from v0.167.23, each time with an empty cache. A copy of the database was restored on the same app and on a second one with the old key. 500 waiting jobs were all still there after a restart, and after Valkey was killed.

The logo is the mark from [`img/logoname-black.svg`](https://github.com/Infisical/infisical/blob/96a07f87989270b49cf6f56adf98546e6200253e/img/logoname-black.svg) in the Infisical repo.
