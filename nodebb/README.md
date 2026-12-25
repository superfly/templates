# NodeBB

[NodeBB](https://nodebb.org) is a community forum with live updates, chat, plugins and themes. This template runs the official image, v4.17.3, with Managed Postgres as its database. It doesn't need Redis on one Machine.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB, always on, with one container, `nodebb`.
- **One 3 GB volume** at `/opt/config`, for NodeBB's `config.json`, the list of plugins you install, and the uploads.
- **One Managed Postgres cluster** on the Developer plan, for members, topics, chats and settings.
- **One generated secret:** `NODEBB_ADMIN_PASSWORD`, the password of the first admin.

The image's own start does all the work. On the first start, `NODEBB_INIT_VERB = "setup"` makes it create the tables and the admin from the `NODEBB_` settings, in place of the web installer, which would be open to the first visitor. Then the container restarts as the forum. The container runs as `root`, because a new volume belongs to `root` and the image's own user can't write to it.

Destroying the app also destroys its volume, but it leaves Postgres, which keeps costing money until you destroy it too.

## Monthly cost

About $11.84 in Ashburn (`iad`): $7.39 for the Machine, $0.45 for the volume and $4 for Postgres. Your email provider and outbound data are extra.

## First sign-in

1. Sign in at `https://<app>.fly.dev/login` as `admin`, with the generated password, which the deploy shows once. By hand, read it with `fly ssh console -a <app> --container nodebb -C "printenv NODEBB_ADMIN_PASSWORD"`.
2. Put your own email in your profile. The first one is a placeholder.
3. Under **Admin > Settings > Users**, choose who can register. At first, anyone can. **Registration Type** can also ask for an invitation or close registration.
4. Under **Admin > Settings > Email**, turn on **SMTP Transport** and enter your provider's server, username and password.

A new forum's dashboard shows a red **Restart required**, but nothing is wrong and the forum doesn't need it. NodeBB's push notification plugin made its keys at the first start and already uses them. NodeBB shows the notice after any plugin saves a setting, and no setting turns it off. **Restart** at the bottom left clears it in a few seconds.

## Known limits

- **No mail goes out without an SMTP provider.** People can register and post, but they can't reset a password by email.
- **A restart takes about 30 seconds,** because NodeBB builds its pages at each start. `START_BUILD` must stay `true`: the build isn't on the volume. With `shared-cpu-1x`, a restart after a busy time took more than 3 minutes.
- **New members' posts wait for approval.** They stay in the post queue, at `/post-queue`, until the member has 1 point of reputation. Change it under **Admin > Settings > Posts**.
- **The `NODEBB_` settings are read only by the first setup.** Changing `NODEBB_ADMIN_PASSWORD` later changes nothing. The database login is then in `config.json` on the volume.
- **Wrong passwords:** after 5 wrong tries, NodeBB locks that account for an hour. It also locks an address that keeps trying.
- **Uploads are public.** Anyone with the address of a picture can open it. **Admin > Settings > Uploads** can make uploads private.
- **Federation is on.** Other ActivityPub servers, such as Mastodon, can follow your public categories. Turn it off under **Admin > Federation > General**.
- **Postgres connections.** The Developer plan allows 20. `fly.toml` limits NodeBB to 10.
- **1 GB held a light load:** 10 people opening pages without a pause for 22 seconds, about 37 pages a second, with no errors.
- Not tested: a real email provider, a real custom domain, following from another server, a very large forum, more than one Machine, and a Postgres plan above Developer.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up the database before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too: run `fly mpg proxy <cluster id>`, then `pg_dump` on your computer.
- **Uploads** are on the volume. Fly.io takes a snapshot of it each day and keeps it for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. At the next start, NodeBB downloads its packages, updates its tables and keeps your plugins. The forum is away for about 4 minutes. Read the [release notes](https://github.com/NodeBB/NodeBB/releases) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then add `url = "https://<domain>"` under `[env]` in `fly.toml` and run `fly deploy`.
- **A bigger volume:** `fly volumes extend <volume id> --size 10`.

## Troubleshooting

- **The forum doesn't start after you turn on a plugin.** Turn the plugin off with `fly ssh console -a <app> --container nodebb -C "/usr/src/app/nodebb reset -p <plugin> --config=/opt/config/config.json"`, then run `fly machine restart <machine id>`.
- **A new forum has no editor or styles.** Something cut off the first setup. Run `fly ssh console -a <app> --container nodebb -C "rm /opt/config/config.json"`, then `fly machine restart <machine id>`. The setup runs again and keeps what's there.
- **You lost the admin password.** `fly ssh console -a <app> --container nodebb -C "/usr/src/app/nodebb user reset 1 --password=<new password> --config=/opt/config/config.json"` sets a new one. It works after a few seconds.
- **"Error 503" on a busy day.** NodeBB turns visitors away when the CPU can't keep up. Use a bigger size on the `[[vm]]` lines in `fly.toml`.
- **`nodebb container exited with code 0` in the first logs.** That's the end of the setup. The forum starts next.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 1 min 35 s, then 2 min 11 s with a new Postgres cluster |

Sign-in, a topic with a picture, search, chat connections, a member's sign-up and a plugin worked, and all of it was kept after a restart, a redeploy and an update from 4.16.0. A new forum used its push notification key and took a first post before any restart, and the key stayed the same after one.

The logo is [`512.png`](https://github.com/NodeBB/NodeBB/blob/bddc337a48491721c0f8cd72879341cc2f96e0d3/public/images/touch/512.png) from the NodeBB repo.
