# Mattermost

[Mattermost®](https://mattermost.com) is a team chat server with channels, threads, file sharing, and apps for desktop and phone. This template runs the official image of Team Edition, version 12.2.1. Team Edition is the free, open source build, with no paid features inside.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for messages, accounts and the settings you change in the System Console.
- **One private Tigris bucket** for uploaded files.

Destroying the app leaves the Postgres cluster and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy and create your account. The first account is the admin. Until you make it, anyone who opens the address can.
2. Name your team, and make a channel.
3. Send people the invite link: **Invite people** in the team menu. After the first account, nobody can sign up without an invite.

## Known limits

- **Team Edition is for up to 250 people.** Sign-in is by email and password. Single sign-on and guest accounts are in the paid plans, and Mattermost recommends those for government and sensitive business use.
- **No email.** Invites work as links. For email invites, notifications and password resets, add an SMTP server in **System Console > Environment > SMTP**.
- **No notifications on a locked phone** until you turn on a push service in **System Console > Environment > Push Notification Server**. Mattermost's free one is a test service with no guarantee.
- **No calls or playbooks.** The image tries to install both at each start. Calls needs an open UDP port and Playbooks needs a paid license, so `MM_PLUGINSETTINGS_AUTOMATICPREPACKAGEDPLUGINS` is off. You can still add other plugins in **System Console > Plugins**.
- **Postgres connections.** The Developer plan allows 20, and Mattermost's default is 100. `fly.toml` sets 15.
- **The Developer plan suits a small team.** After several minutes of nonstop calls in a test, its small shared CPU was worn out and messages timed out until it had rested. For a busy team, move the database to a larger plan. Open the cluster under **Managed Postgres** in the Fly.io dashboard and change its plan to Basic or higher. The app keeps the same database address. [The Developer plan's docs](https://docs.fly.io/postgres/developer-plan#upgrade-to-a-larger-plan) have the details, and a Free plan organization has to upgrade its own plan first.
- **Values in `fly.toml` win.** The System Console can't change a setting that `fly.toml` or a secret sets.
- **One Machine only.** Running more than one needs a paid license.
- Not tested: a custom domain, email, push notifications and the Slack import.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too. That covers messages and settings. The bucket's files have no backup.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Mattermost changes its database when the new version starts, and the old image doesn't undo that, so read [the upgrade notes](https://docs.mattermost.com/administration-guide/upgrade/important-upgrade-notes.html) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `MM_SERVICESETTINGS_SITEURL` in `fly.toml` to the new address and deploy.

## Troubleshooting

- **Somebody forgot their password, the admin too.** Run `fly ssh console -a <app> -C "/mattermost/bin/mmctl --local user change-password <username> --password <new password>"`.
- **`unknown driver "postgresql"` in the logs.** The address in `MM_CONFIG` must start with `postgres://`, not `postgresql://`.
- **`remaining connection slots are reserved` in the logs.** Something uses up the database's connections. Keep `MM_SQLSETTINGS_MAXOPENCONNS` at 15 or lower on the Developer plan.
- **`fly ssh console` doesn't open a shell.** The image has none. Commands with `-C` and a full path work.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 2 min 49 s |

The first account became the admin, a stranger's sign-up was refused, and a second person joined with the invite link. A post, a 3 MB file in the bucket and a System Console setting survived a restart and a redeploy. With 60 live connections open, a new message reached all of them. Twenty people reading and posting every 3 seconds for two minutes gave no errors, with about 170 MB free. Most answers took under 0.2 seconds, and the slowest, near the end, took 10.

The logo is [`docs/site/static/img/brand/icon-denim.svg`](https://github.com/mattermost/mattermost/blob/1d3bbc638b140e19541cdc4acb73d5dafa22c6ac/docs/site/static/img/brand/icon-denim.svg) from the Mattermost repo. Mattermost is a trademark of Mattermost, Inc.
