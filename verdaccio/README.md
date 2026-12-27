# Verdaccio

[Verdaccio](https://verdaccio.org) is a private npm registry. You publish your own packages to it, and it fetches public packages from npmjs.com and keeps a copy. This template runs the official image, version 7.2.0.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stops when nobody uses it and starts on the next request.
- **One volume:** 3 GB at `/verdaccio/storage`, for your packages, the cached copies and the accounts. Fly.io takes a snapshot each day and keeps it for 5 days.
- **`config.yaml`,** copied into the Machine at `/verdaccio/conf/config.yaml` at each deploy. It allows one account, only a signed-in user can install or publish, and sign-in gives a token that lasts 90 days.
- **No secrets.** Verdaccio makes its own token key on the volume.

## Monthly cost

At most $4.14 in Ashburn (`iad`): $3.69 for the Machine if it never stops, and $0.45 for the volume. The Machine stops when nobody uses it. While it is stopped, you pay only for the volume and for the Machine's own disk, about $0.49 a month together ([Fly.io prices](https://docs.fly.io/about/pricing)). Outbound data is extra.

## First sign-in

1. Create your account right after the deploy: `npm adduser --registry https://<app>.fly.dev`. Until you do, anyone who finds the URL can make it. After the first account, Verdaccio refuses new ones. Choose a long password: Verdaccio accepts one of three characters.
2. Use the registry: `npm config set registry https://<app>.fly.dev`, or put `registry=https://<app>.fly.dev` in a project's `.npmrc`. Public packages still install: Verdaccio fetches them from npmjs.com.
3. Publish with `npm publish`.

To add a teammate, raise `max_users` in `config.yaml`, run `fly deploy -a <app>` in your copy of this folder, have them run `npm adduser`, then set `max_users` back and deploy again.

## Known limits

- **Nothing installs without an account.** `access: $authenticated` in `config.yaml` keeps strangers from using it as a free mirror. For public packages of your own, change `access` to `$all`.
- **512 MB is the size.** At 256 MB, 10 clients that asked for React's package details at once made Verdaccio run out of memory. At 512 MB the same load, and 10 clients downloading a package file for 30 seconds, all passed with 176 MB free.
- **Tokens last 90 days.** `security` in `config.yaml` makes Verdaccio sign tokens (JWT). Its default tokens make it check the password with bcrypt on every request: an install of 66 packages then took over 5 minutes, and Verdaccio marked npmjs.com as offline. With signed tokens it took 7 seconds. After 90 days, run `npm login` again.
- **The first request after a pause takes a few seconds,** while the Machine starts.
- **One Machine only.** The packages are on one volume.
- **The volume fills with cached packages.** Extend it with `fly volumes extend <volume id> -s 10`.
- **Sign-in limits are per visitor address:** 1,000 requests in 15 minutes. `trustProxy: 2` in `config.yaml` makes Verdaccio count each visitor's own address.
- Not tested: an upgrade, unpublish, and scoped packages.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** open the app so the Machine runs, then run `fly ssh sftp get -R /verdaccio/storage` for the packages, the accounts and the token key. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Edit `config.yaml` after a dashboard launch:** it is the `raw_value` under `[[files]]` in the saved `fly.toml`. Change it there and run `fly deploy`. For packages over 7 MB, add `max_body_size: 50mb`.
- **Use it for your own packages only:** put `@my-company:registry=https://<app>.fly.dev/` in a project's `.npmrc`.
- **Protect your package names:** under `packages`, copy the `'@*/*'` rule above itself, name the copy `'@my-company/*'` and leave out its `proxy` line. Verdaccio then never looks on npmjs.com, where a stranger could publish the same names.
- **Take someone's access away:** lower `max_users` and deploy, or a stranger can take the free place. Then open the app so the Machine runs, open `/verdaccio/storage/htpasswd` with `vi` in `fly ssh console` and delete their line. Their token works for up to 90 days. To stop it now, replace `$authenticated` in the `packages` rules with the names you allow, and deploy.
- **pnpm or Yarn can't find a version you just published:** both refuse versions from the last day. Exempt your packages with `minimumReleaseAgeExclude` in pnpm or `npmPreapprovedPackages` in Yarn.
- **Your own domain:** run `fly certs add <domain>`, point its DNS at the app, then set `VERDACCIO_PUBLIC_URL` in `fly.toml` to the new address and deploy, or download links keep the old one.

## Troubleshooting

- **`npm adduser` says `maximum amount of users reached`.** The one account exists. Raise `max_users` as above.
- **`npm install` gets `401` or `E401`.** Sign in with `npm login --registry https://<app>.fly.dev`. A token expires after 90 days.
- **Installs get `503` and the logs say `uplink is offline`.** Verdaccio couldn't reach npmjs.com twice and waits 5 minutes before it tries again. If the logs also say `Password ... took ...ms to verify`, the `security` block is missing from `config.yaml`.
- **Links in the web page point to the wrong address.** `VERDACCIO_PUBLIC_URL` in `[env]` must be the app's public URL.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 17, 2026 | v0.5.37 | `iad` | 29 s |

The account, a published package and a cached public package survived a restart and a redeploy, the token survived a restart, a second account was refused, and `npm install express react` took 7 seconds.

On Dec 24, one address tried wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`assets/svg/logo-small.svg`](https://github.com/verdaccio/website/blob/1c39ca7783907f271111065445128572b9bd4c8c/assets/svg/logo-small.svg) from the Verdaccio website repo. It is by Breno Rodrigues, under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license.
