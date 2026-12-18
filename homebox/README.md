# Homebox

[Homebox](https://homebox.software) is a home inventory: what you own, where it is, what it cost, its warranty and its receipts and photos. This template runs the official image, version 0.27.1.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on.
- **One volume:** 1 GB at `/data`, for the SQLite database and attachments. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `HBOX_AUTH_API_KEY_PEPPER`, which Homebox needs to start. Changing it later makes every API key you issued stop working.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Open `https://<app>.fly.dev/register` right after the deploy and create your account. Until you do, anyone who opens the URL can make one. Homebox has no setting that creates the first account.
2. Turn off sign-up: `fly secrets set HBOX_OPTIONS_ALLOW_REGISTRATION=false -a <app>`. Until you do, anyone can make an account and fill your volume. People you invite from Homebox can still join.

## Known limits

- **512 MB, not 256 MB.** Each sign-in and sign-up hashes the password with 64 MB of memory. At 256 MB, a few failed sign-ins in a row used all the memory and the Machine stopped answering until a restart. At 512 MB, under 10 searches at a time for a minute, 380 MB stayed free with no failures.
- **Visitors share one address.** Homebox sees Fly.io's proxy in place of each visitor, so all visitors share its sign-in limit: after 5 failed sign-ins in a minute from anyone, sign-in fails for everyone for 10 seconds to 5 minutes. Homebox's `trust_proxy` setting would read `X-Real-IP` or the first address in `X-Forwarded-For`, which a visitor can write, so it stays off.
- **No email.** Password resets and notices by email need SMTP settings (`HBOX_MAILER_*`).
- **One Machine only.** The data is in SQLite on one volume.
- Not tested: email, sign-in through an identity provider, label printing, and an upgrade.

## Troubleshooting

- **Strangers have accounts.** Sign-up is open until you set `HBOX_OPTIONS_ALLOW_REGISTRATION=false`. Each stranger gets their own empty inventory and can't see yours.
- **Sign-in fails with "too many authentication attempts".** Someone entered wrong passwords in the last few minutes. Wait up to 5 minutes, or restart the Machine to clear the count: `fly machine restart <machine id> -a <app>`.
- **The app stops answering.** The Machine is out of memory. Restart it, and keep it at 512 MB or more.
- **The items are gone after a deploy.** The volume isn't mounted at `/data`. Check `[[mounts]]` and `fly volumes list`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 25 s |

The first account signed up, and an item with an attachment survived a restart and a redeploy. A stranger's sign-up worked before `HBOX_OPTIONS_ALLOW_REGISTRATION=false` and got a 403 after it.

The logo is [`frontend/public/favicon.svg`](https://github.com/sysadminsmedia/homebox/blob/1c4bda3d116527049f8a478139c9379dc757d11e/frontend/public/favicon.svg) from the Homebox repo.
