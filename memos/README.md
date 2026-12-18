# Memos

[Memos](https://usememos.com) is a place for quick notes, a journal and bookmarks, written in Markdown on a timeline that you own. This template runs the official image, version 26.11.3, on a Machine or on a Sprite.

## Which target

| | Machine (recommended) | Sprite |
|---|---|---|
| Good for | Writing from any device, sharing public memos | One person |
| When nobody uses it | Stays on | Sleeps, and wakes in about 3 seconds |
| Address | Public, behind the sign-in page | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> --url-auth public` |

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
- **Visitors share one address.** Behind Fly.io's proxy, Memos sees the address of Fly.io's edge in place of each visitor's, and it counts its limits per address, so visitors share them: 30 failed sign-ins in 15 minutes, 10 sign-ups an hour, and 300 requests a minute from people who aren't signed in. After 30 wrong passwords from anyone, nobody can sign in for up to 15 minutes. Memos can't read the visitor's address from Fly.io's `Fly-Client-IP` header.
- **Public memos are public.** Anyone can read a memo that you mark public. To hide them all, turn off **Allow public access** in the same settings.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: an upgrade, email, and sign-in through an identity provider.

## Troubleshooting

- **Strangers have accounts.** Sign-up is open until you turn on **Disallow user registration**. Turn it on, then delete their accounts in **Settings**, **Member**.
- **Sign-in fails for everyone, even with the right password.** There were 30 wrong passwords in the last 15 minutes, from anyone. Wait 15 minutes, or restart the Machine to clear the count: `fly machine restart <machine id> -a <app>`.
- **The switch doesn't stick.** Select **Save** at the bottom of the section after you change it.
- **The memos are gone after a deploy.** The volume isn't mounted at `/var/opt/memos`. Check `[[mounts]]` and `fly volumes list`.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `sprite-env services logs http --no-tail`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 17, 2026 | v0.5.37 | `iad` | 23 s |
| Sprite | Dec 17, 2026 | v0.5.37 | chosen by Sprites | 2 s to create, then 14 s |

On both targets, the first visitor became the admin, and a memo survived a restart and a redeploy. On the Machine, a stranger's sign-up was refused once **Disallow user registration** was on.

The logo is [`web/public/logo.svg`](https://github.com/usememos/memos/blob/09a874553a767d0b627c430b896809cf4cf8c3e6/web/public/logo.svg) from the Memos repo.
