# Forgejo

[Forgejo](https://forgejo.org) is Git hosting for one person or a team: repositories, issues, pull requests, code review, a package registry and CI with Forgejo Actions. It began as a copy of Gitea and is run by a community under the non-profit Codeberg. This template runs the official image, version 15.0.15, the long-term support release.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit or `git` command.
- **One volume:** 1 GB at `/data`, for the repositories, the SQLite database and the settings. It grows by itself, 1 GB at a time, up to 50 GB. To allow more, raise `auto_extend_size_limit` in `fly.toml` and deploy.
- **One generated secret:** `FORGEJO__security__SECRET_KEY`, which encrypts saved secrets such as two-factor keys. Keep it: a new one makes them unreadable.

It asks for nothing at launch. There is no setup page: the settings come from `[env]` in `fly.toml`. Destroying the app destroys its volume and the repositories too.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. Each GB that the volume grows adds $0.15. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.18 a month together with a 1 GB volume ([Fly.io prices](https://docs.fly.io/about/pricing)).

## First sign-in

1. Open `https://<app>.fly.dev/user/sign_up` right after the deploy and register. The first account becomes the admin. Until you do, anyone who opens the URL can.
2. Create a repository, then clone and push over HTTPS with your username and password, or with an access token from **Settings > Applications**.

## Known limits

- **New accounts wait for you.** After the first account, sign-ups can't sign in until the admin activates them in **Site administration**. To close sign-up, add `FORGEJO__service__DISABLE_REGISTRATION = "true"` to `[env]` and deploy again.
- **Git over HTTPS only.** SSH is off, because the template opens only the web port.
- **Email is off.** Without SMTP, nobody gets notifications or password reset links. Set the `FORGEJO__mailer__` settings from Forgejo's [configuration cheat sheet](https://forgejo.org/docs/latest/admin/config-cheat-sheet/) to turn it on.
- **The first visit after a stop takes about 10 seconds.** To keep Forgejo awake, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy.
- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Forgejo.
- Not tested: Forgejo Actions runners, packages, email, a move from Gitea, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Version 15 gets fixes until July 2027. Read Forgejo's [upgrade guide](https://forgejo.org/docs/latest/admin/upgrade/) before you move to a new major version.
- **Back up:** open the app so the Machine runs, then run `su-exec git forgejo dump --file /tmp/forgejo.zip` in `fly ssh console` and copy it off with `fly ssh sftp get /tmp/forgejo.zip`. Delete the old zip before the next dump. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Change a setting:** add `FORGEJO__section__KEY` settings to `[env]` in `fly.toml` and deploy. To undo one, set it back to its old value: deleting the line doesn't.
- **Two-factor sign-in:** turn it on under **Settings > Security**. After that, Git over HTTPS takes an access token in place of your password.
- **Mirrors and schedules:** Forgejo syncs pull mirrors only while it runs. To keep one in sync, set `auto_stop_machines` to `"off"` in `fly.toml` and deploy.
- **CI:** Forgejo Actions jobs run on a [runner](https://forgejo.org/docs/latest/admin/actions/) that you install and register yourself.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `FORGEJO__server__ROOT_URL` in `fly.toml` to the new address and deploy. Forgejo builds clone URLs from it.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 37 s |

The first account became the admin, and a second sign-up couldn't sign in. A private repository pushed over HTTPS stayed after a restart and a redeploy, cloned back, and gave a 404 to a visitor who wasn't signed in. With 10 signed-in visitors at once on the repository page for 30 seconds, every page loaded and 254 MB stayed free. A volume that was 82% full grew from 1 GB to 2 GB by itself, with no restart. An upgrade from version 14 kept its data in Docker, not on Fly.io.

The logo is [`assets/logo.svg`](https://codeberg.org/forgejo/forgejo/src/commit/b5b76c9dfc0191799b67c72a7f35b950d74ebbdd/assets/logo.svg) from the Forgejo repo. It is by [Caesar Schinas](https://caesarschinas.com/), under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
