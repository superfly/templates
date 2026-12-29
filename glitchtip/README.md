# GlitchTip

[GlitchTip](https://glitchtip.com) collects errors, slow requests, logs and uptime checks from your apps. It receives them from the Sentry SDKs. This template runs the official image, version 7.0.3, with its own Postgres 18 database.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on. It runs two containers: `glitchtip` and `postgres`.
- **One volume:** 3 GB at `/var/lib/postgresql`, for the database, older errors and logs, and source maps. It grows by 1 GB when it is 80% full, up to 20 GB. Fly.io takes a snapshot each day and keeps it for 5 days. Destroying the app deletes the volume and the data.
- **Two generated secrets:** `SECRET_KEY`, which signs sessions and invitations, and `POSTGRES_PASSWORD`.
- **Four settings kept as secrets,** so that one command changes them: `ENABLE_USER_REGISTRATION`, `EMAIL_ENABLED`, `EMAIL_URL` and `DEFAULT_FROM_EMAIL`. Sign-ups and email start turned off.

GlitchTip runs as root in its container, because a new volume belongs to root. The internet reaches GlitchTip through HTTPS only, and nothing outside the Machine can reach Postgres.

## Monthly cost

About $7.84 in Ashburn (`iad`): $7.39 for the Machine and $0.45 for the volume. Each GB that the volume grows adds $0.15. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` and create your account. Do it right away: the first person to sign up gets in, and then sign-ups close.
2. Make your organization and a project. GlitchTip shows the project's DSN, the address that your app reports to.
3. Put the DSN in your app's Sentry SDK, and send a test error.

## Add your team

GlitchTip refuses to invite new people while sign-ups are closed.

1. Open sign-ups: `fly secrets set ENABLE_USER_REGISTRATION=True -a <app>`.
2. Invite each person from Members, and send them the invitation link. It works without email.
3. When they have joined, close sign-ups again: `fly secrets set ENABLE_USER_REGISTRATION=False -a <app>`.

While sign-ups are open, a stranger can make an account, but can't make an organization or see yours.

## Send alerts by email

Alerts go to Slack, Discord, Google Chat and other webhooks without any setup here. Email needs a mail server, and it also turns on password resets:

```
fly secrets set EMAIL_ENABLED=True EMAIL_URL='smtp+tls://user:password@smtp.example.com:587' DEFAULT_FROM_EMAIL=errors@example.com -a <app>
```

In the user name and the password, write `@` as `%40`, `/` as `%2F` and `:` as `%3A`.

## Upload source maps

Make a token under Profile, then Auth Tokens, and give `sentry-cli` your address:

```
export SENTRY_URL=https://<app>.fly.dev SENTRY_AUTH_TOKEN=<token> SENTRY_ORG=<organization> SENTRY_PROJECT=<project>
sentry-cli sourcemaps inject dist
sentry-cli sourcemaps upload --release <release> dist
```

## Known limits

- **A long flood of errors slows GlitchTip down.** The CPU is shared: it runs fast for about a minute of full load, then drops to fewer than 10 large errors a second until the flood ends. Reports wait their turn in that time. An SDK that gives up after a few seconds can lose some. Lower `sample_rate` in your SDK, or give the Machine more CPU under `[[vm]]` in `fly.toml`.
- **Slow uploads can block everyone else.** GlitchTip handles 20 requests at once. If one client holds all 20 with slow uploads, nobody else gets an answer until they end. Errors that are already saved stay safe.
- **Watch the volume if you send a lot.** GlitchTip's makers estimate 30 GB for a million events a month. To let the volume grow past 20 GB, raise `auto_extend_size_limit` in `fly.toml` and run `fly deploy`.
- **Data is kept for 90 days.** Change it with `GLITCHTIP_RETENTION_DAYS` in `[env]`.
- **After 7 days, errors and logs move from Postgres to files on the volume.** You can still open an older error by its address, but the list of events in an issue shows only the ones in Postgres. The two `HOT_DAYS` settings set the number of days. More days mean more tables in Postgres, and more memory.
- **Passwords and card numbers in errors are saved as your app sends them.** To remove them first, add `GLITCHTIP_PII_SCRUB_DEFAULT = '{"enabled": true}'` to `[env]` in `fly.toml` and run `fly deploy`. It covers every project, also the ones you already have. It doesn't change errors that are already saved.
- **GlitchTip hides the last part of each visitor's IP address.** You can turn that off in the project's settings.
- **`TRUSTED_PROXIES` holds Fly.io's shared addresses.** If you give the app a dedicated IPv4 address, add it there. Without it, every error shows that address in place of the visitor's.
- **No session replay, profiling or cron monitoring** as in Sentry. A heartbeat monitor can watch a cron job.
- **One Machine only.** The database has no second copy to take over, and a deploy or a restart stops GlitchTip for about a minute.
- Not tested: a real mail provider, Slack and other webhooks, sign-in through other services, the MCP server and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up the database:** this writes a dump on the Machine, downloads it to a file with the date and time in its name, and then deletes the copy on the Machine.

  ```
  fly ssh console --container postgres -C "pg_dump -U glitchtip -Fc -f /tmp/glitchtip.dump glitchtip" && \
  fly ssh sftp get --container postgres /tmp/glitchtip.dump glitchtip-$(date +%F-%H%M).dump && \
  fly ssh console --container postgres -C "rm /tmp/glitchtip.dump"
  ```

- **Back up the files:** this copies errors and logs older than 7 days, and source maps.

  ```
  fly ssh console --container glitchtip -C "tar -cz -C /var/lib/postgresql glitchtip" > glitchtip-files-$(date +%F-%H%M).tar.gz
  ```

  Until GlitchTip has saved its first source map or moved its first old errors, there are no files, and the command says `Cannot stat`.

- **Restore the database:** this loads a dump into a second database, and replaces the current one only when the load worked. Errors that arrived after the dump are lost.

  ```
  fly ssh sftp put --container postgres glitchtip-<date>.dump /tmp/glitchtip.dump && \
  fly ssh console --container postgres -C "createdb -U glitchtip restored" && \
  fly ssh console --container postgres -C "pg_restore -U glitchtip -d restored /tmp/glitchtip.dump" && \
  fly ssh console --container postgres -C "psql -U glitchtip -d postgres -c 'DROP DATABASE glitchtip WITH (FORCE)'" && \
  fly ssh console --container postgres -C "psql -U glitchtip -d postgres -c 'ALTER DATABASE restored RENAME TO glitchtip'" && \
  fly ssh console --container postgres -C "rm /tmp/glitchtip.dump" && \
  fly apps restart <app>
  ```

  If `pg_restore` fails, GlitchTip still has its current database. Before you try again, run `fly ssh console --container postgres -C "dropdb -U glitchtip --if-exists restored" && fly ssh console --container postgres -C "rm -f /tmp/glitchtip.dump"`.

- **Update GlitchTip:** back up first, because GlitchTip changes its database when it starts, and the old image doesn't undo that. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [changelog](https://gitlab.com/glitchtip/glitchtip-backend/-/blob/master/CHANGELOG) before a new major version.
- **Update Postgres:** change its `image` line in `containers.json`, and stay on version 18. After a dashboard launch, the containers are in the `machine_config` line of `fly.toml`.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `GLITCHTIP_DOMAIN` in `fly.toml` and deploy. New DSNs then use the new address, and the old one keeps working.

## Troubleshooting

- **`Only existing users may be invited`.** Sign-ups are closed. See "Add your team".
- **You lost your password and have no mail server.** Set a new one: `fly ssh console -a <app> --container glitchtip --pty -C "python /code/manage.py changepassword you@example.com"`. It asks for the password twice, and doesn't show it. If GlitchTip then says "Too many failed login attempts", wait 5 minutes.
- **A stranger signed up before you.** Destroy the app and deploy the template again. It is still empty, so you lose nothing.
- **Errors don't arrive.** Check that the DSN in your app has your app's address, and run `fly logs -a <app>`. The logs show warnings and errors only. For more, set `LOG_LEVEL = "INFO"` in `fly.toml` and deploy.
- **`Timeout occurred while waiting for a slot to become available` in the logs.** Too many requests ran at once. Keep `GRANIAN_BACKPRESSURE` at 20. With the 8 background workers, that stays below the 30 database connections in `DATABASE_POOL_MAX_SIZE`.
- **The page loads, but nothing opens.** `https://<app>.fly.dev/_health/full/` says if the database answers.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 29, 2026 | v0.5.41 | `iad` | 48 s |

The first account was made in a browser, and the next sign-up was refused. An error and a log line from the Sentry SDK for Python, transactions, an uptime check and a source map of 29 MB all showed up. With sign-ups open, a teammate joined by invitation, and a stranger with an account saw nothing. Data survived a restart and a new deploy. Errors 12 and 15 days old opened from the files on the volume. The backup steps ran twice in one folder and gave two dumps. The restore steps then brought back the 6,674 errors of the second one, and sign-in worked. The file backup worked too, but restoring the files was not tested. From another Machine, the ports of GlitchTip and Postgres were closed.

Load, with 15 days of tables: 50 senders of 33 KB errors without pauses for 60 seconds got 3,529 answers, half of them in 0.86 seconds. Then 100 senders for 25 seconds got 1,902, half in 0.8 seconds. After that the CPU had used up its burst. The same 100 senders got 372, half in 10.1 seconds, and the 50 senders of 33 KB errors got 569, half in 7.2 seconds. No request failed in any of them, every accepted error was saved, and GlitchTip answered in less than half a second soon after. The lowest free memory was 68 MB, with 30 MB of swap in use. `shared-cpu-1x` with 1 GB was too small in an earlier test: 47 of 213 requests timed out with 100 senders.

The logo is [`glitchtip-logo-collasped.svg`](https://gitlab.com/glitchtip/glitchtip-frontend/-/blob/8cd124b5baf56b75f6e559381be66edcdabc2b8a/src/assets/images/glitchtip-logo-collasped.svg) from the GlitchTip frontend repo.
