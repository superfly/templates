Gatus is a status page and uptime monitor that developers set up in one YAML file. It checks your websites, APIs, DNS records and TCP ports on a schedule, and shows the results on a page. It is open source under the Apache 2.0 license.

## What you can do with Gatus

- Check more than whether a site is up: test the status code, the response time or a field in a JSON answer.
- Get a warning before a certificate or domain name expires.
- Show customers a status page, with outage or maintenance notes at the top.
- Send alerts to Slack, Discord, PagerDuty, Telegram or email.
- Find out that a nightly job didn't run: Gatus alerts you when the job's reports stop.

## Hosting Gatus on Fly.io

Gatus is one program on port 8080. It has no accounts or web editor: every check and alert is in `config.yaml`. By default it loses its results at a restart, so this template turns on SQLite.

This template runs Gatus on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the check history. It starts with two checks: the website you name at launch, every minute, and the status page itself.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app to see your site's first result. Anyone with the URL can see the page.
2. Add your sites under `endpoints` in the config. In the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `config.yaml` and replace `raw_value` with `local_path = 'config.yaml'`, then run `fly deploy`.
3. Add an alert. Put the webhook URL in a secret with `fly secrets set --stage SLACK_WEBHOOK_URL=<url>`, set `webhook-url: ${SLACK_WEBHOOK_URL}` under `alerting.slack` in the config, list `type: slack` under `alerts` on each endpoint, and run `fly deploy`. Email needs your own mail server.
4. If a deploy fails, run `fly logs`: the mistake is named after `error parsing config`.
5. Your backup is `fly.toml` and `config.yaml`, so keep them in Git. The Volume holds only the check history, in daily snapshots that Fly.io keeps for 5 days.
6. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the history database.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Gatus on Fly.io

- **A new check is a deploy.** Your checks can go through pull requests.
- **The page has its own address.** It stays up when the servers it reports on go down.
- **Alert keys stay out of the config.** Webhook URLs are in an encrypted vault, and the file holds only their names.

## Questions

### Can I put a password on the status page?

Yes. Under `security.basic`, set `username`, and set `password-bcrypt-base64` to the output of `htpasswd -bnBC 9 "" '<password>' | tr -d ':\n' | openssl base64 -A`. The check results then need the password, but announcements, badges, uptime and response times stay public at their own URLs.

### Does the public page show the URLs I check?

It shows each host name, and the error of a failed check can show the full URL, with any token in it. Set `hide-url: true` and `hide-hostname: true` under `ui` on that endpoint.

### Why didn't Gatus send an alert?

It waits for 3 failures in a row, and sends nothing for an endpoint with no `alerts` list. It also skips a service with wrong settings: `fly logs` then shows `Ignoring provider=slack` and the reason.

### Where do the checks run from?

From your Machine's region, so a network problem there can make healthy sites look down. Set `target: 1.1.1.1:53` under `connectivity.checker`, and Gatus skips its checks while it can't reach that DNS server.

### Can the status page use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Gatus needs no change.

## Links

- [Gatus website](https://gatus.io)
- [Gatus source on GitHub](https://github.com/TwiN/gatus)
- [Configuration reference](https://github.com/TwiN/gatus#configuration)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
