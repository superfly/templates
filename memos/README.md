# Memos

[Memos](https://usememos.com) is a place for quick notes, a journal and bookmarks, written in Markdown on a timeline that you own. This template runs the official image, version 26.11.3, on a Machine or on a Sprite.

## Which target

| | Machine (recommended) | Sprite |
|---|---|---|
| Good for | Writing from any device, sharing public memos | One person |
| When nobody uses it | Stays on | Sleeps, and wakes in about 3 seconds |
| Address | Public, behind the sign-in page | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth public` |

## What it creates

- **Machine:** one `shared-cpu-1x` with 256 MB, always on. A 1 GB volume at `/var/opt/memos` holds the SQLite database and uploads. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Sprite:** one Sprite at the default size. `sprite/setup.sh` installs the same version from the Memos release, checks its checksum, and starts it as a service.
- **No secrets.** Memos makes its own signing key on its first start.

## Monthly cost

- **Machine:** about $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.
- **Sprite:** a few cents for each hour awake, and less than a cent a month asleep.

## First sign-in

1. Open the app's URL right after the deploy. It shows **Set up your instance**: pick a username and a password, then select **Create admin account**. Until you do, anyone who opens the URL can. Memos has no setting that creates the admin.
2. Open **Settings**, then **System**. Turn on **Disallow user registration** and select **Save**. Until you do, anyone can make an account on your Memos.
3. Write your first memo.

## Known limits

- **One Machine only.** The data is in SQLite on one volume, so a second Machine would be a separate Memos.
- **256 MB is enough.** Under 10 requests at a time for a minute, 143 MB stayed free and the health check kept passing. Memos answers some requests with its own 429 when one address sends too many.
- **On a Machine, limits are per visitor address:** 30 failed sign-ins in 15 minutes, 10 sign-ups an hour, and 300 requests a minute from people who aren't signed in. 10 wrong passwords for one username, from any address, also block that account for up to 15 minutes. `MEMOS_TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that Memos finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **Public memos are public.** Anyone can read a memo that you mark public. To hide them all, turn off **Allow public access** in the same settings.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: an upgrade on a Machine, email, and sign-in through an identity provider.

## Update and back up

- **After you launch a Machine from the dashboard,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Memos can't go back to an older version.
- **Update the Machine:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Your own copy:** Settings > Export & Import gives a ZIP of one account's notes as Markdown, with the files. It isn't a full backup: the volume's snapshots are.
- **Add people** under Settings > Member, also when sign-up is off.
- **An admin can open every note,** private ones included. Tell the people you invite.
- **The Sprite for your whole organization:** run `fly sprites config update <name> -o <org> --url-auth sprite --private-access org_users`. The web clipper can't reach a Sprite.
- **"Too many requests" at sign-in:** wait up to 15 minutes, or run `fly apps restart <app>` to clear the block.
- **A lost admin password:** in `fly ssh console`, run `apk add sqlite apache2-utils`, then `H=$(htpasswd -nbB x '<new password>' | cut -d: -f2)`, then `sqlite3 /var/opt/memos/memos_prod.db "UPDATE user SET password_hash='$H' WHERE username='<username>'"`.
- **Your own domain, on a Machine:** run `fly certs add <domain>`, point its DNS at the app, set `MEMOS_INSTANCE_URL` in `fly.toml` and deploy. Otherwise copied links keep the old address.

## Troubleshooting

- **Strangers have accounts.** Sign-up is open until you turn on **Disallow user registration**. Turn it on, then delete their accounts in **Settings**, **Member**.
- **Sign-in fails with the right password.** In the last 15 minutes there were 30 wrong passwords from your address, or 10 for your account from anyone. Wait 15 minutes, or restart the Machine to clear the count: `fly apps restart <app>`. If everyone gets it, the app was made from an older version of this template: add the `MEMOS_TRUSTED_PROXIES` line from this template's `fly.toml` and deploy.
- **The switch doesn't stick.** Select **Save** at the bottom of the section after you change it.
- **The memos are gone after a deploy.** The volume isn't mounted at `/var/opt/memos`. Check `[[mounts]]` and `fly volumes list`.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 17, 2026 | v0.5.37 | `iad` | 23 s |
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 8 s, 2 s of it to create |
| Sprite | Dec 17, 2026 | v0.5.37 | chosen by Sprites | 2 s to create, then 14 s |

On Sprites 2, the page opened and the server reported 26.11.3. A second run took 5 s and started a new process. An update from 26.11.2 to 26.11.3 started a new process that reported 26.11.3.

On both targets, the first visitor became the admin, and a memo survived a restart and a redeploy. On the Machine, a stranger's sign-up was refused once **Disallow user registration** was on.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`web/public/logo.svg`](https://github.com/usememos/memos/blob/09a874553a767d0b627c430b896809cf4cf8c3e6/web/public/logo.svg) from the Memos repo.
