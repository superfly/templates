Verdaccio is a private npm registry that you host yourself. You publish your team's packages to it with `npm publish`, and it fetches public packages from npmjs.com and keeps a copy of each one it downloads. It works with npm, pnpm, Yarn and Bun. It is open source under the MIT license.

## What you can do with Verdaccio

- Share a UI kit, an API client or a config package inside your company only.
- Install the public packages you already use when npmjs.com is down, from the cached copies.
- Publish a patched version of a public package, and have your projects install yours.
- Hide versions younger than a number of days you choose, in case a new release is malicious.

## Hosting Verdaccio on Fly.io

Verdaccio is a Node.js app with no database. It reads one settings file, `config.yaml`, and keeps packages, accounts and the key that signs its tokens in a storage folder.

This template runs Verdaccio on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the storage folder. Nobody can install or publish without signing in, and only one account can be made.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Create the account right away with `npm adduser --registry https://<app>.fly.dev`. Until you do, anyone who finds the address can. Choose a long password, because Verdaccio accepts one of three characters.
2. Send only your own packages to it with this line in a project's `.npmrc`: `@my-company:registry=https://<app>.fly.dev/`. To cache public packages too, use `registry=https://<app>.fly.dev/`. If they fill the Volume, run `fly volumes extend <volume id> -s <GB>`.
3. Verdaccio's settings, `config.yaml`, are the `raw_value` under `[[files]]` in the saved `fly.toml`. Edit them there and run `fly deploy`. Add `trustProxy: 2` under `server`, or a stranger's failed sign-ins block everyone. For packages over 7 MB, add `max_body_size: 50mb`.
4. Under `packages`, copy the `'@*/*'` rule above itself, name the copy `'@my-company/*'` and leave out its `proxy` line. Verdaccio then never looks on npmjs.com, where a stranger could publish the same names.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, open the app so the Machine runs, then run `fly ssh sftp get -R /verdaccio/storage`.

## Why run Verdaccio on Fly.io

- **CI and laptops use the same address.** Its public address turns away anyone without an account.
- **It costs only storage between installs.** The Machine stops, and the next `npm install` starts it.
- **Your private code sits on an encrypted disk.** Packages, password hashes and the token key are on a Volume encrypted at rest.

## Questions

### How do I add a teammate?

Set `max_users` in `config.yaml` to the number of people, run `fly deploy`, and have each one run `npm adduser`. Until they all have, a stranger can take a free place. Every account can publish and unpublish every package, unless you name users in the `packages` rules.

### How do I take someone's access away?

Lower `max_users` and deploy, or a stranger can take the free place. Then open the app so the Machine runs, run `fly ssh console`, open `/verdaccio/storage/htpasswd` with `vi` and delete their line. Their token works for up to 90 days. To stop it now, replace `$authenticated` in the `packages` rules with the names you allow, and deploy.

### Why can't pnpm or Yarn find a version I just published?

Both refuse versions published in the last day. Exempt your packages with `minimumReleaseAgeExclude` in pnpm or `npmPreapprovedPackages` in Yarn.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `VERDACCIO_PUBLIC_URL` in `fly.toml` to the new address and deploy, or download links keep the old one.

## Links

- [Verdaccio website](https://verdaccio.org)
- [Verdaccio source on GitHub](https://github.com/verdaccio/verdaccio)
- [Verdaccio docs](https://verdaccio.org/docs/what-is-verdaccio)
- [Package access rules](https://verdaccio.org/docs/packages)
