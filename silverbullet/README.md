# SilverBullet

[SilverBullet](https://silverbullet.md) is a notebook and wiki that keeps every page as a Markdown file. Pages link to each other, and queries turn tasks, tags and attributes into live lists. This template runs the official image, version 3.0.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts again on the next visit.
- **One volume:** 1 GB at `/data`, for the pages, their history, the accounts and the settings.

It asks for nothing at launch and creates no secrets. Destroying the app destroys its volume and the notes too.

## Monthly cost

About $3.84 in Ashburn (`iad`) if it stays on: $3.69 for the Machine and $0.15 for the volume. While it is stopped, you pay only for the volume and for the space that SilverBullet's image takes, both at $0.15 per GB a month.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy, before you share the address. The setup page is open to the first visitor, and the account made there is the admin.
2. Choose a username and a password, then name your first space. With the name `Notes`, it opens at `https://<app>.fly.dev/notes`.
3. After that, the setup page is gone and a visitor without an account gets the login page. Add people under **Users** in the Dashboard, at `https://<app>.fly.dev/.dashboard`.

## Known limits

- **The setup page has no password.** SilverBullet 3 has no setting for the first account, so finish the setup at once. If someone else got there first, destroy the app and deploy again.
- **The Runtime API needs a bigger Machine.** It runs a browser on the server for the `sb` command line's queries, for screenshots, and for Lua from an AI assistant. On this Machine it wasn't ready in 60 seconds. With `size = "shared-cpu-2x"` and `memory = "1gb"` under `[[vm]]` in `fly.toml`, the first call after a deploy took 17 seconds. Writing, search and queries inside pages run in your own browser and don't need it.
- **People with write access can add scripts** that run in the browser of anyone who opens the space. Give write access only to people you trust. SilverBullet explains this in [Security](https://docs.silverbullet.md/Administration/Server/Security).
- **`SB_FOLDER` is a folder inside the volume** on purpose. A new volume holds a `lost+found` folder, and SilverBullet takes a data folder that isn't empty for an old install.
- **An open tab keeps the Machine on.** SilverBullet holds a connection for live changes. Close the tab, and the Machine stops about 5 minutes later.
- **One Machine only.** The notes are files on one volume, so a second Machine would be a separate SilverBullet.
- Not tested: Git sync with a remote, the MCP server, single sign-on, SilverBullet Desktop, and a custom domain.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read the [changelog](https://docs.silverbullet.md/CHANGELOG) first: entries marked **Breaking** can change how your pages work.
- **Back up:** open the app so the Machine runs, then run `fly ssh console -C "tar czf /tmp/silverbullet.tgz -C /data silverbullet"` and copy it off with `fly ssh sftp get /tmp/silverbullet.tgz`. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Bring your Markdown files:** `fly ssh sftp put -R <folder> /data/silverbullet/spaces/notes/<folder>` copies a folder into the space named `Notes`. The remote folder must not exist yet.
- **Update check:** once a day SilverBullet asks its own site for the newest version. To turn that off, add `SB_UPDATE_CHECK = "0"` to `[env]` in `fly.toml` and deploy.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then change the server address under **Settings** in the Dashboard.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 25 s |

The setup made the admin account and a space, and a second setup was refused. A wrong password was refused. A note typed in the browser was a Markdown file on the volume, stayed after a restart and a redeploy, and gave a 401 to a visitor who wasn't signed in. A note edited without a connection reached the server when the connection came back. A file copied in with `sftp` showed up in the app and in search. The Machine stopped by itself after about 5 minutes without a visit. With 10 clients reading and writing pages at once for 20 seconds, all 730 requests worked and 331 MB stayed available. An upgrade from 3.0.0 to 3.0.1 kept the account and the note in Docker, not on Fly.io.

The logo is [`client/images/logo.png`](https://github.com/silverbulletmd/silverbullet/blob/1a4e3ad61b2ae696cdb33790a7282b5a30a5e63d/client/images/logo.png) from the SilverBullet repo.
