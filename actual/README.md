# Actual Budget

[Actual Budget](https://actualbudget.org) is a personal finance app for envelope budgeting: you give every dollar a job, track your spending, and sync the budget across your devices. This template runs the official sync server image, version 26.12.0, which also serves the app in the browser.

## What it creates

- **Machine:** one `shared-cpu-1x` with 256 MB and 512 MB of swap, always on. A 1 GB volume at `/data` holds the server's settings and the budget files. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Sprite:** the setup script installs the same version from npm and runs it as a service. The budget files are in `~/actual-data`.
- **No secrets.** Actual has one server password, which you set on the first visit.

## Monthly cost

- **Machine:** about $2.34 in Ashburn (`iad`): $2.19 for the Machine and $0.15 for the volume. Outbound data is extra.
- **Sprite:** billed for the time it is awake. It sleeps when nobody uses it.

## First sign-in

1. Open the app's address right after the deploy and set the server password. Until you do, anyone who opens the URL can.
2. Create a budget, or import one from YNAB, nYNAB or another Actual file.
3. On each other device, open the same address and sign in with the password.

## Known limits

- **One password for the server.** Everyone who has it can open every budget on it. For separate users, set up OpenID in **Settings > General**.
- **Bank sync isn't set up.** Actual can pull transactions through SimpleFIN (North America), Enable Banking (Europe), Akahu (New Zealand) or Pluggy.ai (Brazil), each with its own account and keys. Its GoCardless option takes no new accounts. Without a provider, you enter or import transactions yourself.
- **On a Machine, limits are per visitor address:** 500 requests a minute, and 5 wrong passwords in 15 minutes. `ACTUAL_TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that Actual finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **Keep the swap.** Actual uses 46 MB for a moment each time it sets or checks a password. Without swap, five sign-ins at the same moment ran the Machine out of memory, and all five failed.
- **One Machine only.** The files are on one volume, so a second Machine would be a separate server.
- **An upgrade changes the server's files.** Take a snapshot first: `fly volumes snapshots create <volume id>`. On a Sprite, run the setup script again with `VERSION` set to the new version.
- Not tested: bank sync, end-to-end encryption, OpenID, an upgrade on a Machine, and a custom domain.

## Update and back up

- **After you launch a Machine from the dashboard,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open a budget, then **Settings**, **General**, **Export data**. The ZIP is the whole budget and is never encrypted. **Import file** in the list of files reads it back. On a Machine, Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Encrypt a budget:** **Settings**, **General**, **Enable encryption** locks it with a second password before it leaves your device. If you lose that password and every device's copy, the budget is gone. Bank sync keys stay outside this encryption.
- **Forgotten server password:** on a Machine, run `fly ssh console`, then `node /app/src/scripts/reset-password.js`, and type a new password twice. Your budgets stay, and each device signs in again.

## Troubleshooting

- **The budget list is empty after a deploy.** The volume isn't mounted at `/data`. Check `[[mounts]]` and `fly volumes list`.
- **"Too many requests" when you open the app.** Your address sent more than 500 requests in a minute. Wait a minute.
- **Sign-in fails with `too-many-requests` and the right password.** Someone at your address entered 5 wrong passwords in the last 15 minutes. Wait 15 minutes, or restart the Machine to clear the count: `fly apps restart <app>`. If everyone gets it, the app was made from an older version of this template: add the `ACTUAL_TRUSTED_PROXIES` line from this template's `fly.toml` and deploy.
- **On a Sprite, the service starts and stops at once.** `actual-server` isn't on the Sprite's `PATH`. The setup script runs it by its full path in `npm prefix --global`; run the script again.

## Last tested

| Target | Date | flyctl | Region | Time to healthy |
|---|---|---|---|---|
| Machine | Dec 17, 2026 | v0.5.37 | `iad` | 26 s |
| Sprite (Sprites 2) | Dec 30, 2026 | v0.5.44 | chosen by Sprites | 14 s, 2 s of it to create |
| Sprite | Dec 17, 2026 | v0.5.37 | chosen by Sprites | 23 s, then 19 s for a second run |

On Sprites 2, the health check and the first-visit page answered, and the server reported 26.12.0. A second run took 10 s and started a new process. An update from 26.11.0 to 26.12.0 started a new process that reported 26.12.0.

On both targets, the server password was set, a budget file was uploaded through the sync API, and it survived a restart and a redeploy (on the Sprite, a second run of the setup script). A second password setup and a wrong password were refused.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The swap was added on Dec 29. With it, ten sign-ins came from one address at the same moment, all with the right password: five got in, Actual's limit for one address refused the other five, and the Machine stayed up. The forgotten-password command worked during three sign-ins.

The logo is [`android-chrome-512x512.png`](https://github.com/actualbudget/actual/blob/50f3cd0c43cf728ea6d3902bc0b71db97b7cd237/packages/desktop-client/public/android-chrome-512x512.png) from the Actual repo.
