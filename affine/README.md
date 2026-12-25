# AFFiNE

[AFFiNE](https://affine.pro) is a workspace for documents, whiteboards and databases, where each page can be read as a text or opened as a canvas. This template runs the official image, version 0.27.4.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB, always on, with two containers: `affine`, and `valkey`, the Redis-compatible store that AFFiNE uses for its queue and cache. Valkey listens only inside the Machine.
- **One volume:** 5 GB at `/root/.affine/storage`, for images and other files that people upload. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One Managed Postgres cluster** on the Developer plan, for accounts, pages and their history, with the `vector` extension.
- **One generated secret:** `AFFINE_PRIVATE_KEY`, an Ed25519 key that AFFiNE signs and encrypts with. Without a fixed one, AFFiNE makes a new key at each start.
- **One settings file** in the `affine` container, `/root/.affine/config/config.json`, from `containers.json`. It turns off sign-up and the 24-hour wait for new accounts. A value that you set in the admin panel wins over it.

Each deploy first runs AFFiNE's own setup script on a temporary Machine, which prepares or updates the database.

Destroying the app deletes the volume and the uploaded files. It leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $12.14 in Ashburn (`iad`): $7.39 for the Machine, $0.75 for the 5 GB volume and $4 for Postgres. Each extra GB of files is $0.15. Outbound data is extra.

## First sign-in

1. **Open `https://<app>.fly.dev` at once and create the admin account.** The first visitor becomes the admin. After that, the page is closed.
2. **Create a workspace on the server.** The first step leaves you in the admin panel, so open `https://<app>.fly.dev` again. AFFiNE starts with a "Demo Workspace" that is saved only in your browser. Open the menu at its name, choose **Create workspace**, and keep the type **AFFiNE Self-hosted**.
3. To add someone, open `https://<app>.fly.dev/admin`, choose **Accounts**, then **Add User**, and give them a password.
4. To let them into the workspace, send them an invite link from its member settings. When they open it, AFFiNE asks you to approve them in the same member list.
5. In the desktop app, add your server's address to sign in to it.

## Known limits

- **Free for up to 10 members in a workspace.** This is AFFiNE's own limit for self-hosting, with 100 GB of storage and 100 MB for each file. More members need its paid Team plan.
- **Read the license before you use it in a company.** AFFiNE's makers offer self-hosting free for up to 10 members. The editor is MIT. The server has [AFFiNE's own license](https://github.com/toeverything/AFFiNE/blob/v0.27.4/packages/backend/server/LICENSE), which asks for a subscription to use in production the parts that aren't in the Community Edition, and doesn't list those parts.
- **Invitations by email were refused in the test,** with "Too many requests", also after the delay was set to `0`. Invite links worked.
- **Nobody can sign up.** The template turns off `allowSignup`, so only an admin adds accounts, also after you add a mail server. To let people sign up by email, turn it on in the admin panel under **Settings**, **Auth**.
- **New accounts can share at once.** By itself, AFFiNE blocks invite links and shared pages for an account's first 24 hours. That protects a public server, and here an admin makes each account, so the template sets `newAccountShareActionDelay` to `0`.
- **AI needs a model provider's key,** which you add in the admin panel.
- **The server's search index is off** (`AFFINE_INDEXER_ENABLED`). It needs another service, which this template doesn't have.
- **Use a long admin password.** AFFiNE counts requests by the first address in `X-Forwarded-For`, which a visitor can set.
- **1 GB is the size.** With 10 readers at once, about 580 MB stayed free. A smaller size wasn't tried.
- **A restart clears the queue and the cache.** Pages, accounts and files stay.
- **One Machine only.** Uploaded files are on one volume.
- Not tested: the desktop and phone apps, two people editing one page at once, imports, email, AI, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up both parts before an update.** For the pages, run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. For the files, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. The release command changes the database, and the old image doesn't change it back. Check that `scripts/self-host-predeploy.js` is still the command in AFFiNE's [Compose file](https://github.com/toeverything/AFFiNE/releases/latest/download/docker-compose.yml).
- **Keep a copy of your own.** The Developer plan keeps its daily backup for 1 day, and volume snapshots last 5 days.
- **Your own domain:** run `fly certs add <domain> -a <app>`, point its DNS at the app, add `AFFINE_SERVER_EXTERNAL_URL = "https://<domain>"` under `[env]` in `fly.toml`, and run `fly deploy`.

## Troubleshooting

- **A page isn't on your other computer.** It is in the Demo Workspace, which only that browser has. AFFiNE has **Enable Cloud** in the workspace menu to move it to the server. That wasn't tested.
- **"Email service is not configured" at sign-in.** The address has no account on this server. An admin adds it under **Accounts**.
- **The deploy stops at the release command.** The setup script failed, and the old version keeps running. Read its lines with `fly logs -a <app>`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.41 | `iad` | 2 min 5 s |
| Dec 25, 2026 | `fly launch --template`, development build | `iad` | 2 min 2 s |

The first visitor made the admin account, and a second try was refused. A page with an image, made in a browser, opened in a second, clean browser, also after a redeploy and a restart. A second account joined through an invite link, and a published page opened with no sign-in. Someone with no account couldn't sign up. On Dec 25, an account that was seconds old made an invite link and published a page, and the person who joined got in after approval. The setup script ran with only Postgres. 10 readers at once on a page for 35 seconds gave no errors.

The logo is [`icon_stable_512x512.png`](https://github.com/toeverything/AFFiNE/blob/b4c8548c09da21b2898443559a5b846f0ccf5dd8/packages/frontend/apps/electron/resources/icons/icon_stable_512x512.png) from the AFFiNE repo.
