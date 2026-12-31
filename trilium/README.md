# Trilium Notes

[Trilium Notes](https://triliumnotes.org) is a personal knowledge base: notes in a tree, with links between them, rich text, code, diagrams, canvases and search. This template runs the official image, version 0.108.1, on a Machine or on a Sprite. The Trilium desktop app can sync with it.

## Which target

| | Machine (recommended) | Sprite |
|---|---|---|
| Good for | Notes from any device, and sync with the desktop app | One person, in a browser |
| When nobody uses it | Stays on | Sleeps, and wakes in about 3 seconds |
| Address | Public, behind the sign-in page | Private: only the organization's admins can open it, unless you run `fly sprites config update <name> -o <org> --url-auth public` |

## What it creates

- **Machine:** one `shared-cpu-1x` with 512 MB, always on. A 1 GB volume at `/home/node/trilium-data` holds the SQLite database, attachments and Trilium's own backups. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Sprite:** one Sprite at the default size. `sprite/setup.sh` installs the same version from the Trilium release, with its own Node.js, checks its checksum, and starts it as a service.
- **No secrets.** Trilium has one user, and that user's password is the only sign-in.

## Monthly cost

- **Machine:** about $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.
- **Sprite:** a few cents for each hour awake, and less than a cent a month asleep.

## First sign-in

1. Open the app's URL right after the deploy. Pick a language, then **New knowledge base**, then **Empty** or **With demo content**.
2. Set the password. Until you do, anyone who opens the URL can set it, or restore a backup of their own. Trilium has no setting that sets it.
3. Sign in with the password.

## Known limits

- **One user.** Trilium has no accounts: whoever has the password has every note.
- **On a Machine, sign-in limits are per visitor address:** 10 wrong passwords in 15 minutes. `TRILIUM_NETWORK_TRUSTEDREVERSEPROXY` in `fly.toml` lists Fly.io's addresses, so that Trilium finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **512 MB is the size.** 10 note reads at a time for a minute held at 512 MB with 348 MB free, and at 256 MB with 97 MB free. 512 MB leaves room for imports, image text recognition and sync, which the test didn't load.
- **One Machine only.** The data is in SQLite on one volume.
- **An upgrade changes the database and can't be undone.** Take a snapshot first: `fly volumes snapshots create <volume id>`.
- Not tested: sync with the desktop app, an import, and an upgrade on a Machine.

## Update and back up

- **After you launch a Machine from the dashboard,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. An older Trilium can't read an updated database.
- **Update the Machine:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Update your desktop and Android apps at the same time, because sync needs matching versions.
- **Back up:** press Backup now under Options > Backup and download the file from the list.
- **Your notes are already in the desktop app?** Don't choose New knowledge base. Set a password in the desktop app under Options > Password & Auth, go to Options > Sync, enter the app's address and select Test now. Your notes and password go to the server. Without a password, anyone who opens the address can set one and read your notes.
- **Two-factor sign-in** is under Options > Password & Auth.
- **The right password is refused:** too many wrong ones block an address for up to 15 minutes. `fly apps restart <app>` clears it.
- **A lost password:** in `fly ssh console`, run `apt-get update && apt-get install -y sqlite3`, then `sqlite3 /home/node/trilium-data/document.db`, and paste the four `UPDATE` lines from [Trilium's docs](https://docs.triliumnotes.org/user-guide/setup/server/auth/password-reset). Run `fly apps restart <app>`. The password is then `password`, so change it at once. Protected notes can't be recovered.

## Troubleshooting

- **Sign-in says to wait.** There were 10 wrong passwords from your address in the last 15 minutes. Wait 15 minutes. If everyone gets it, the app was made from an older version of this template: add the `TRILIUM_NETWORK_TRUSTEDREVERSEPROXY` line from this template's `fly.toml` and deploy.
- **The notes are gone after a deploy.** The volume isn't mounted at `/home/node/trilium-data`. Check `[[mounts]]` and `fly volumes list`.
- **The Sprite's page doesn't load.** Read the log in the Sprite: `/.sprite/logs/services/http.log`.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 17, 2026 | v0.5.37 | `iad` | 22 s |
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 11 s, 2 s of it to create |
| Sprite | Dec 17, 2026 | v0.5.37 | chosen by Sprites | 1 s to create, then 20 s |

On Sprites 2, the page and the health check answered. A second run took 5 s and started a new process. An update to 0.109.0, with its `SHA256`, started a new process from the 0.109.0 folder.

On both targets, the first visitor set the password and signed in, and a note survived a restart and a redeploy.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`apps/client/src/assets/icon-color.svg`](https://github.com/TriliumNext/Trilium/blob/5335b281087ee961708efe06882686796f3f8226/apps/client/src/assets/icon-color.svg) from the Trilium repo.
