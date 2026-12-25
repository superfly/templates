# Etherpad

[Etherpad](https://etherpad.org) is a text editor where several people write in the same document at once, each in their own color, with chat and a full history. This template runs the official image, version 3.3.30.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody has a pad open and starts again on the next visit.
- **One volume:** 1 GB at `/opt/etherpad-lite/var`, for the SQLite database of pads. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Three generated secrets:** `ADMIN_SECRET`, `USER_SECRET` and `OIDC_COOKIE_KEY`, for Etherpad's built-in sign-in service. Without them it uses the public defaults `admin` and `user`.

It asks for the admin password. The admin's username is `admin`.

## Monthly cost

At most $3.84 in Ashburn (`iad`): $3.69 for the Machine if it never stops, and $0.15 for the volume. A Machine that is stopped costs nothing for its CPU and memory, so light use costs less.

## First sign-in

1. Open the app's URL and create a pad. Send the pad's link to the people who write with you.
2. For the admin pages, open `/admin` and sign in as `admin` with the password from the deploy. There you manage pads, plugins and settings.

## Known limits

- **Pads are open to anyone with the link.** Anyone who guesses or gets a pad's name can read and edit it. To require a sign-in for every pad, run `fly secrets set USER_PASSWORD=<password> -a <app>`, set `REQUIRE_AUTHENTICATION = "true"` in `[env]` and deploy. Everyone then signs in as `user` with that password. Users added in the admin settings are lost when the Machine stops.
- **512 MB is the size.** It held 10 people typing in one pad at once for 45 seconds, with 190 MB free. At 256 MB the Machine started, but its health check never passed.
- **Export and import have a limit of 10 requests in 90 seconds** for each address. A busier user gets an error 429 from Etherpad.
- **The first visit after a stop takes a few seconds,** while the Machine starts.
- **One Machine only.** The pads are in SQLite on one volume.
- **No PDF or old Word (`.doc`) import.** The image has no LibreOffice. Plain text, HTML, `.docx` and Etherpad files import.
- Not tested: plugins and email.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open the app while nobody is writing, then run `fly ssh sftp get /opt/etherpad-lite/var/etherpad.sq3`. It holds every pad with its history. To keep one pad, export it as an Etherpad file.
- **Change settings** under `[env]` in `fly.toml` and deploy, such as `TITLE` for the site's name. An edit on the admin page's Settings tab is lost when the Machine stops, because that file isn't on the volume.
- **Plugins** stay after a deploy: Etherpad keeps the list on the volume and downloads them again at each start.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Change `PUBLIC_URL`, `SSO_ISSUER`, `ADMIN_REDIRECT` and `USER_REDIRECT` in `fly.toml` to the new address and deploy. Otherwise link previews and the sign-in service keep the old one.

## Troubleshooting

- **The health check never passes.** The Machine has 256 MB. Keep 512 MB.
- **A pad is empty after a deploy.** The volume isn't mounted at `/opt/etherpad-lite/var`, or `DB_FILENAME` points outside it. Check `[[mounts]]` and `[env]`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 47 s |

The admin signed in with the password from the launch, and a wrong password was refused. A pad's text survived a restart and a redeploy. An app on 3.3.27 upgraded to 3.3.30 with one deploy, and kept its pad and the admin password.

The logo is [`src/static/img/brand.svg`](https://github.com/ether/etherpad/blob/a7a336a395fc9b180238cab9802d3a10b3b4db5d/src/static/img/brand.svg) from the Etherpad repo, without its animation and with its lines made opaque, so it shows on a white page.
