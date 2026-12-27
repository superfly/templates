# Unleash

[Unleash](https://www.getunleash.io) is a feature flag server: you turn features on and off for some or all of your users without a deploy. This template runs the official open source image, version 8.4.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan. It keeps your flags, users and API tokens.
- **One generated secret:** `UNLEASH_DEFAULT_ADMIN_PASSWORD`, for the user `admin`. It replaces Unleash's well-known default password.

Destroying the app leaves the Postgres cluster, which keeps costing money until you destroy it too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the password that the launch shows. You can read it again with `fly ssh console -a <app> -C "printenv UNLEASH_DEFAULT_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in. Type `admin` in the field named **Email**.
3. Create a flag in the project **Default** and turn it on in an environment.
4. Create an API token for that environment, and give it to your SDK with the address `https://<app>.fly.dev/api`. A browser or mobile SDK needs a frontend token and `https://<app>.fly.dev/api/frontend`.

## Known limits

- **`UNLEASH_DEFAULT_ADMIN_PASSWORD` only sets the first password.** After that, change it in Unleash: a new value for the secret does nothing.
- **Add a second admin.** Without email, a new password comes from another admin, under **Admin settings > Users**.
- **No email.** Unleash gives you invite links to send yourself. To send them by email, set Unleash's [email settings](https://docs.getunleash.io/deploy/configuring-unleash).
- **The open source edition has one project and two environments,** and no single sign-on, approvals or custom roles. [The comparison](https://docs.getunleash.io/support/oss-comparison) has the full list.
- **Apps see a change after a short wait.** Server SDKs ask for new rules every 15 seconds or so.
- Not tested: a custom domain, email, and more than one Machine.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Unleash changes its database when the new version starts, and the old image doesn't undo that, so read [the upgrade notes](https://docs.getunleash.io/deploy/upgrading-unleash) before a new major version.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `UNLEASH_URL` in `fly.toml` to the new address and deploy. Invite links use that address. Unleash tells browsers to use only HTTPS for your domain and its subdomains for 2 years (`SECURE_HEADERS`).

## Troubleshooting

- **The SDK gets a 401.** The token is wrong, or it's a frontend token used on a server. Server SDKs need a backend token.
- **A flag is on, but the app says off.** The token belongs to one environment. Check that the flag is on in the same one, then open the **Playground** to see which rule decided.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 24, 2026 | v0.5.38 | `iad` | 1 min 36 s |

`admin` signed in with the password from the launch, and Unleash's default password was refused. A flag with a gradual rollout was on for a backend token and a frontend token, and both still saw it after a restart and a redeploy. 10 callers at once on the client API for 45 seconds gave no errors, with about 310 MB free. The same load with 256 MB left about 60 MB. On Dec 25, a new launch marked its session cookie Secure, and a page on another site read a flag with a frontend token.

The logo is [`frontend/src/assets/icons/logoBg.svg`](https://github.com/Unleash/unleash/blob/57bd8f062cb0848efcf550ae84deacba3dd5a1cd/frontend/src/assets/icons/logoBg.svg) from the Unleash repo.
