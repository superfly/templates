# Gatus

[Gatus](https://gatus.io) checks your websites and APIs on a schedule, keeps their history, shows it on a status page, and can alert you when a check fails. This template runs the official image, version 5.38.0, with its history in SQLite.

## What it creates

- **One Machine:** `shared-cpu-1x` with 256 MB, always on.
- **One volume:** 1 GB at `/data`, for the check history. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One secret from the form:** `WATCH_URL`, the first site to check. `config.yaml` reads it as `${WATCH_URL}`.
- **`config.yaml`,** copied into the Machine at `/config/config.yaml` at each deploy. It holds the checks: your site each minute, and the status page itself.

## Monthly cost

About $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

Gatus has no accounts. Open the app's URL: the status page shows your site's first check within a minute.

To add sites and alerts:

1. Edit `config.yaml` in your copy of this folder. Each site is one entry under `endpoints`, with a `url`, an `interval` and its `conditions`. The [Gatus README](https://github.com/TwiN/gatus#configuration) lists them, and how to alert by Slack, Discord, email and more.
2. Put each password or webhook URL in a secret, such as `fly secrets set --stage -a <app> SLACK_WEBHOOK_URL=<url>`, and write it in `config.yaml` as `${SLACK_WEBHOOK_URL}`.
3. Run `fly deploy -a <app>` in the folder.

## Known limits

- **Anyone with the URL can see the status page,** with the URL of each site you check. To add a password, add this to `config.yaml`, set `GATUS_PASSWORD_HASH` to the output of `htpasswd -bnBC 9 "" '<password>' | tr -d ':\n' | openssl base64 -A`, and deploy:

  ```yaml
  security:
    basic:
      username: admin
      password-bcrypt-base64: "${GATUS_PASSWORD_HASH}"
  ```

- **A password covers the check results only.** Announcements, badges, uptime and response times stay public at their own URLs.
- **256 MB holds 30 checks.** With 32 checks, 30 of them every 20 seconds, and 10 clients on the status page for 60 seconds, every check passed and at least 145 MB was free.
- **One Machine only.** The history is in SQLite on one volume.
- **No alerts until you add them** to `config.yaml`.
- **The image has no shell,** so `fly ssh console` doesn't work. Read the logs with `fly logs -a <app>`.
- Not tested: alerts, a password and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Edit the config after a dashboard launch:** in the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `config.yaml` and replace `raw_value` with `local_path = 'config.yaml'`, then run `fly deploy`.
- **Add an alert:** put the webhook URL in a secret with `fly secrets set --stage SLACK_WEBHOOK_URL=<url>`, set `webhook-url: ${SLACK_WEBHOOK_URL}` under `alerting.slack` in the config, list `type: slack` under `alerts` on each endpoint, and run `fly deploy`. Gatus waits for 3 failures in a row, sends nothing for an endpoint with no `alerts` list, and skips a provider with wrong settings: `fly logs` then shows `Ignoring provider=slack` and the reason. Email needs your own mail server.
- **Hide URLs on the public page:** the error of a failed check can show the full URL, with any token in it. Set `hide-url: true` and `hide-hostname: true` under `ui` on that endpoint.
- **Skip checks while the Machine's network is down:** set `target: 1.1.1.1:53` under `connectivity.checker`. The checks run from the Machine's region.
- **Back up:** keep `fly.toml` and `config.yaml` in Git. The Volume holds only the check history, in daily snapshots that Fly.io keeps for 5 days.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.

## Troubleshooting

- **The deploy fails and the logs say `error parsing config`.** `config.yaml` has an error. The rest of the log line names it.
- **A check shows `${WATCH_URL}` or an empty URL.** The secret isn't set. Run `fly secrets list -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 21 s |

The check history survived a restart and a redeploy, and 30 more checks every 20 seconds all passed.

The logo is [`.github/assets/logo.svg`](https://github.com/TwiN/gatus/blob/d255d0cd4d69ce818574cfdb3a7e82407e6559d7/.github/assets/logo.svg) from the Gatus repo.
