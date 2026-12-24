# New API

[New API](https://www.newapi.ai) is a gateway for AI model APIs. You add your keys for providers such as OpenAI, Anthropic or Gemini, and apps call one OpenAI-style endpoint with keys that New API issues, with quotas, model limits and usage logs per key. This template runs the official image, version v1.0.0-rc.53.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and logs. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `SESSION_SECRET`, which signs sign-ins and other tokens. If it changes, everyone signs in again.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data and your providers' charges are extra.

## First sign-in

1. Open `https://<app>.fly.dev` right after the deploy. The setup wizard asks for the administrator's name and password and a usage mode; **Personal use** hides pricing and billing. Until you finish it, anyone who opens the URL can make the administrator.
2. Turn off sign-up: in **System Settings**, **Auth**, turn off **Registration Enabled**, then select **Save Changes**. Until you do, anyone can make an account. New accounts start with no quota.

## Known limits

- **512 MB, not 256 MB.** Each sign-in hashes the password. At 256 MB, 8 sign-ins at the same time ran out of memory and Fly.io restarted New API. At 512 MB, 10 at once passed with 185 MB free. Under 10 requests at a time for a minute on `/v1/models`, about 130 MB of 256 MB stayed free.
- **Limits are per visitor address:** 20 sign-in requests in 20 minutes, right or wrong, and 360 dashboard API requests in 3 minutes. Calls to the model API with a New API key don't count. `TRUSTED_PROXIES` in `fly.toml` lists Fly.io's addresses, so that New API finds the visitor's. If you add a dedicated IPv4 address, add it to the list, or visitors on IPv4 share one limit.
- **A release candidate.** The v1 line has only `-rc` tags so far.
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: calls to a real model provider, email, payments, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Before an update,** read the release notes, then run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Fly.io also takes a snapshot every day and keeps each one for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Safer sign-in cookies:** add `SESSION_COOKIE_SECURE = "true"` and `SESSION_COOKIE_TRUSTED_URL = "https://<app>.fly.dev"` under `[env]` and deploy. New API's docs ask for both on a public address.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Change Server Address under System Settings > Site & Branding, and put the new address in `SESSION_COOKIE_TRUSTED_URL`.
- **"Quota is insufficient":** each call draws on the key and on its owner's account, the administrator's included, also when the key has Unlimited Quota. Add more under Users, with Edit and then Adjust Quota.
- **Save the administrator's password.** A reset needs email, which isn't set up.
- **Copies of the database are private.** New API keeps provider keys in it as plain text.

## Troubleshooting

- **Sign-in fails with a 429, even with the right password.** There were 20 sign-in requests from your address in the last 20 minutes. Wait, or restart the Machine to clear the count: `fly machine restart <machine id> -a <app>`. If everyone gets it, the app was made from an older version of this template: add the `TRUSTED_PROXIES` line from this template's `fly.toml` and deploy.
- **Strangers have accounts.** Sign-up is open until you turn off **Registration Enabled**. Turn it off, then disable their accounts in **Users**.
- **The app restarts when several people sign in at once.** The Machine is out of memory. Keep it at 512 MB or more.
- **The keys and logs are gone after a deploy.** The volume isn't mounted at `/data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 21 s |

The setup wizard made the administrator, and the account and settings survived a restart and a redeploy. A stranger's sign-up worked before **Registration Enabled** was turned off and was refused after it. An API key issued by New API listed models on `/v1/models`.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`electron/icon.png`](https://github.com/QuantumNous/new-api/blob/0143253591179419b6a1a374ee8e350018dd6c66/electron/icon.png) from the New API repo.
