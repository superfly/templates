# Ghost

[Ghost®](https://ghost.org) is a publishing platform for blogs, newsletters and paid memberships. This template runs Ghost 6.84.0 and its own MySQL 8.4 database, as two containers in one Machine. Both are official images.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on.
- **One volume:** 3 GB at `/data`, for the database, images and themes. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `MYSQL_PASSWORD`. MySQL listens only inside the Machine.

## Monthly cost

About $4.14 in Ashburn (`iad`): $3.69 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/ghost/` right after the deploy and create the owner account. Until you do, anyone who opens that page can.
2. Set up mail before you invite staff, send a newsletter or need a password reset:
   - In `fly.toml`, add `mail__transport = "SMTP"`, `mail__from`, `mail__options__host`, `mail__options__port` and `mail__options__auth__user` to `[env]`.
   - Add `{ "env_var": "mail__options__auth__pass", "name": "MAIL_PASSWORD" }` to the `secrets` of the `ghost` container in `containers.json`.
   - Run `fly secrets set --stage MAIL_PASSWORD=<password>`, then `fly deploy`.
3. When mail works, remove `security__staffDeviceVerification` from `[env]` and deploy. Ghost then emails a code at each sign-in from a new device.

## Known limits

- **Each deploy takes the site down for about 30 seconds,** because the database restarts with Ghost.
- **One Machine only.** A second one would be a separate, empty Ghost.
- **512 MB is tight.** It served 200 requests from 10 clients with about 70 MB to spare. Use 1 GB for a busy site, about $7.15 a month.
- **MySQL must stay on version 8.** Ghost supports no other database in production.
- **Never change `MYSQL_PASSWORD`.** MySQL reads it on its first start only, so a new one locks Ghost out.
- **The social web (ActivityPub) and web analytics are off.** They need extra services.
- **An upgrade changes the database.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: real mail, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Ghost changes its database when it starts.
- **Update Ghost:** change the version and its `@sha256` digest on Ghost's `image` line, then run `fly deploy`. A new tag with the old digest deploys the old version. Move to the latest minor version before a new major one.
- **Back up:** a full backup is the MySQL database plus the content folder. Ghost's own export leaves out comments, member activity and media. For a dump, run `fly ssh console --container mysql`, then `mysqldump -u root -p"$MYSQL_ROOT_PASSWORD" ghost > /data/ghost.sql`, and copy it off with `fly ssh sftp get /data/ghost.sql`.
- **Newsletters:** add your Mailgun domain and private API key under Settings > Membership > Newsletters. Ghost's other mail, such as sign-in links, goes through the SMTP settings in First sign-in. Without SMTP, no reader can join.
- **The Network page doesn't work here,** because it needs the social web service. Turn it off under Settings > Growth > Network.

## Troubleshooting

- **`Failed to send email` at the second sign-in.** Ghost wants to email a code and has no mail. Keep `security__staffDeviceVerification = "false"` until mail works.
- **Links and images point to the wrong address.** `url` in `[env]` must hold the site's public URL. For a custom domain, run `fly certs add <domain>`, change `url`, and deploy.
- **The deploy waits for minutes, then says the app isn't listening.** The real reason is in `fly logs -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.36 | `iad` | 2 min 24 s |
| Dec 15, 2026 | v0.5.34 | `sjc` | 2 min 21 s |

A post and a photo survived a restart and a redeploy.

The logo is [`ghost-orb.svg`](https://github.com/TryGhost/Ghost/blob/cebf02eee815a83e4a8ce93d28122a56e029f14b/clients/shade/src/assets/images/ghost-orb.svg) from the Ghost repo. Ghost is a trademark of Ghost Foundation - <https://ghost.org>
