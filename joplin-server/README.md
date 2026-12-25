# Joplin Server

[Joplin Server](https://github.com/laurent22/joplin/blob/dev/packages/server/README.md) syncs and shares notes for the Joplin apps. This template runs the official image, version 3.8.1.

**The license is for personal, non-commercial use.** A business needs [Joplin Server Business](https://joplinapp.org/plans/).

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB and 512 MB of swap, always on, with two containers: `joplin`, and `nginx`, which tells Joplin Server each visitor's own address. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for accounts and the list of notes.
- **One private Tigris bucket** for the notes' contents and attachments.
- **One generated secret:** `DEFAULT_ADMIN_PASSWORD`, the first password of the admin account. It takes the place of Joplin's usual `admin`.

Destroying the app leaves Postgres and the bucket, which keep costing money until you destroy them too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Tigris is free up to 5 GB, then $0.02 per GB. Outbound data is extra.

## First sign-in

1. Read the admin password: `fly ssh console -a <app> --container joplin -C "printenv DEFAULT_ADMIN_PASSWORD"`
2. Sign in at `https://<app>.fly.dev/login` with the email `admin@localhost` and that password. A notice asks you to change it, which you do on the Profile page.
3. Under Admin > Users, add a user for yourself, with an email and a password. Joplin's makers advise a normal user for sync.
4. In each Joplin app, open the settings, then Synchronisation. Choose **Joplin Server**, enter `https://<app>.fly.dev`, and that user's email and password.

## Known limits

- **Type a password for each new user.** The template has no mail server, so the email that lets a user choose one is never sent. To add one, put Joplin's `MAILER_` settings under `[env]` in `fly.toml`, set the password with `fly secrets set --stage MAILER_AUTH_PASSWORD=<password> -a <app>`, and deploy.
- **Turn on encryption in the apps** if you don't want the server to be able to read your notes. It is off until you do.
- **One Machine only** in this template.
- Not tested: the phone apps, shared notebooks, published notes, encryption, email and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. Joplin Server changes its database when it starts.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The `nginx` image is in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch.
- **Keep copies of your own:** each Joplin app that syncs has a full copy of your notes. For a file, use File > Export all > JEX in the desktop app. The Developer plan keeps its daily database backup for one day.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, change `APP_BASE_URL` in `fly.toml` and deploy. Then change the address in each Joplin app, because the server answers on one address only.

## Troubleshooting

- **`Invalid origin` with a 404.** The request used an address other than `APP_BASE_URL`. That is also why the health check in `fly.toml` is TCP: an HTTP check doesn't use the public address.
- **`Too many login attempts` in an app.** Joplin Server allows 10 sign-in tries a minute from one address. Wait a minute, then sync again.
- **`Invalid email or password` for a new user.** The user was made without a password. Set one under Admin > Users.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 36 s |

A note with an image went from one copy of Joplin's terminal app to a second one. After a restart and a redeploy, a third, empty copy got both. Signing in with `admin` as the password was refused. After 10 wrong sign-ins, one address was refused for a minute while another could still sign in. A 90 MB file was saved.

The logo is [`SquareIcon512.png`](https://github.com/laurent22/joplin/blob/a0341e17871446553fadcfa072cf4e1812481604/Assets/SquareIcon512.png) from the Joplin repo.
