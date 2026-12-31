# Huginn

[Huginn](https://github.com/huginn/huginn) runs small agents that watch the web and act for you: they read sites, feeds and APIs, and send a message or call another service when something happens. This template runs Huginn's official single-process image, version v2026.12.25.2.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with three containers. `web` serves the site and `worker` runs your agents, both from Huginn's image. `nginx` stands in front of `web`. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for your agents, their events and their settings.
- **Three generated secrets:** the admin password, the invitation code, and `APP_SECRET_TOKEN`, which signs sessions. You type the admin's email at the launch.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $17.39 in Ashburn (`iad`): $13.39 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the admin password from the deploy's steps. Read it later with `fly ssh console -a <app> --container web -C "printenv SEED_PASSWORD"`.
2. Open `https://<app>.fly.dev/users/sign_in` and sign in as `admin`.
3. Look at the seven example agents that Huginn makes. The weather agent needs an API key, and the two digest agents need email. Delete the ones you don't want.
4. Select **New Agent**. For a first one, choose **Website Agent**, and give it a page's address, what to extract and a schedule.

## Known limits

- **Sign-up needs the invitation code.** The template generates one, because Huginn's default code is public. Read it with `fly ssh console -a <app> --container web -C "printenv INVITATION_CODE"` and give it to people who may join.
- **Schedules use UTC.** To change it, set `TIMEZONE` in `fly.toml` to a Rails name, such as `"Eastern Time (US & Canada)"`, and deploy.
- **No email.** Email agents and password resets need a mail server: set Huginn's `SMTP_*` settings and `EMAIL_FROM_ADDRESS`. Its `.env.example` lists them. A container gets only the secrets it lists: after `fly secrets set --stage SMTP_PASSWORD=<password>`, add `{ "env_var": "SMTP_PASSWORD", "name": "SMTP_PASSWORD" }` to the `secrets` of `web` and `worker`. They are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch.
- **Three web processes.** **Dry Run** in the agent form reads the page in one of them, for up to 60 seconds, while the others serve everyone else. Three slow dry runs at the same moment make the site wait. For more, raise `WEB_CONCURRENCY` in `fly.toml` and deploy. Each process takes about 250 MB.
- **Agents can reach your private network.** Anyone with an account can point an agent at another app in your Fly.io organization. Give accounts only to people you trust. To refuse private addresses, add `ENABLE_SMOKESCREEN = "true"` under `[env]` in `fly.toml` and deploy. `web` and `worker` share one filter, so one of them logs `address already in use`. That is harmless.
- Not tested: email, sign-in with other services, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The template replaces Huginn's `config/puma.rb` with a copy that has one more line, `queue_requests false`, so that a busy web process takes no new visitors. `nginx` belongs to that: it reads each request to the end before Huginn gets it, so a slow upload can't hold a web process. The copy is the `files` entry of `web` in `containers.json`, as base64. When a new version changes that file, copy it again and add the line. The `nginx` image is in `containers.json` too, or in `machine_config` in `fly.toml` after a dashboard launch. Huginn runs its database migrations each time it starts, and a restart or a deploy takes the site down for 20 to 30 seconds, or about a minute right after heavy use.
- **Keep a copy of your agents:** put them in a scenario and export it. Another Huginn can import the file.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, set `DOMAIN` in `fly.toml` to it, and deploy.

## Troubleshooting

- **The worker's log lines are late.** Huginn writes them in blocks, so in `fly logs` they can be more than a minute old. The time inside the line is the true one.
- **`port 3306 failed` in the logs.** `DATABASE_PORT` is missing, and Huginn uses MySQL's port. Set it to `5432`.
- **An agent shows "No" under Working?** It has made no event in the time you told it to expect one, or its last run failed. Open the agent and read its log. `Values extracted: []` means that the selector matched nothing on the page.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 2 min 34 s |

The admin signed in with the generated password, and sign-up with Huginn's public default code was refused. A Website Agent on a one-minute schedule read a news site and made an event for each headline. Agents and events survived a restart and a redeploy. While 10 people used the site, one dry run, and then two at the same moment, read a page that took 30 seconds. Each page loaded in under 2 seconds, also with 30 slow uploads at that moment, and about 650 MB of memory stayed free. 250 webhook posts in a row were all accepted. A worker and a web server that were ended on purpose came back by themselves in less than 30 seconds. With the private address filter on, an agent read a public page and was refused a private address.

The logo is [`media/huginn-icon.svg`](https://github.com/huginn/huginn/blob/ec001e0b6b714a47946c8159e1af8af94740e634/media/huginn-icon.svg) from the Huginn repo.
