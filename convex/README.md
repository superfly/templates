# Convex

[Convex](https://www.convex.dev) is a reactive backend: a database, TypeScript functions, scheduled jobs, search and file storage in one server, with queries that update every open screen by themselves. This template runs the self-hosted backend and its dashboard from the official images.

## What it creates

- **One Machine:** `shared-cpu-2x` with 2 GB, always on, with two containers: `backend` and `dashboard`.
- **One volume:** 3 GB at `/convex/data`, for the SQLite database, your files and your functions. SQLite is what Convex recommends to start with. The volume grows by 3 GB each time it is 80% full, up to 30 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **One generated secret:** `INSTANCE_SECRET`, which signs the admin keys.

| Address | What answers |
|---|---|
| `https://<app>.fly.dev` | The backend, for your app and the Convex CLI |
| `https://<app>.fly.dev:8443` | HTTP actions, such as webhooks |
| `https://<app>.fly.dev/http` | The same HTTP actions, for services that only call port 443 |
| `https://<app>.fly.dev:6791` | The dashboard |

Nothing on the dashboard or in the admin API works without the admin key. Your public functions are open to anyone, as on Convex Cloud, so check who is signed in inside them. For sign-in, use a service such as Clerk or Auth0, or Convex Auth. Convex Auth needs its [manual setup](https://labs.convex.dev/auth/setup/manual) here, because its setup command doesn't support self-hosted servers yet.

## Monthly cost

About $13.84 in Ashburn (`iad`): $13.39 for the Machine and $0.45 for the volume. Outbound data is extra.

## First sign-in

1. Get your admin key. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

   ```sh
   fly ssh console -a <app> --container backend -C "sh -c 'cd /convex && ./generate_admin_key.sh'"
   ```

   It starts with the app's name and a `|`. Anyone with it controls the whole backend, so keep it in a password manager. Run the command again whenever you need a key.
2. Open `https://<app>.fly.dev:6791` and paste the key. The address of your backend is already filled in.
3. In your app's folder, put these lines in `.env.local`, with the quotes, and keep that file out of Git:

   ```sh
   CONVEX_SELF_HOSTED_URL='https://<app>.fly.dev'
   CONVEX_SELF_HOSTED_ADMIN_KEY='<your admin key>'
   ```

4. Run `npm install convex@latest`, then `npx convex dev`. It sends your functions to the server each time you save. In a build pipeline, use `npx convex deploy`.

## Known limits

- **One Machine only.** The database is on its volume. A restart stops the backend for about 10 seconds and a deploy for about 20. Convex clients connect again by themselves.
- **The license is the Functional Source License.** You can run your own apps on it, commercial ones too. You can't sell it as a service that competes with Convex. Each version becomes Apache 2.0 after two years.
- **The size fits a small app.** With 50 live clients, 24 more calling functions and 5 MB uploads at the same time, no call failed and 1.1 GB stayed free. With 1 GB of memory, only 60 MB did.
- **Convex gets an anonymous report** with a database ID, the version and the uptime. To stop it, add `DISABLE_BEACON = "true"` under `[env]` in `fly.toml` and run `fly deploy`.
- Not tested: a custom domain, sign-in with Convex Auth, Postgres in place of SQLite, and a move from Convex Cloud.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, with the containers in its `machine_config` line, and the commands below read it.
- **Back up:** run `npx convex export --path backup.zip --include-file-storage` in your app's folder. The file has your tables and files. Save your variables too, with `npx convex env list --include-values`. Your functions are in your app's code.
- **Restore, or move from another server or Convex Cloud:** deploy your functions to this server, then run `npx convex import --replace-all backup.zip`. It replaces the data that is there.
- **Update:** pick a version from the [releases](https://github.com/convex/convex-backend/releases): the tag is the full commit ID. Change the tag and the `@sha256` digest of both images, `convex-backend` and `convex-dashboard`, always to the same version. A new tag with the old digest deploys the old version. Make a backup, then run `fly deploy`.
- **Someone got your admin key:** run `fly secrets set -a <app> INSTANCE_SECRET=$(openssl rand -hex 32)`. All old keys stop working. Make a new one with the command above. Your data, files and variables stay.
- **Your own domain:** run `fly certs add <domain> -a <app>` and add the DNS records that it shows. Then change the host in `CONVEX_CLOUD_ORIGIN`, `CONVEX_SITE_ORIGIN` and `NEXT_PUBLIC_DEPLOYMENT_URL` under `[env]` in `fly.toml`, and run `fly deploy`.
- **More memory:** change `memory` in `fly.toml`, then run `fly deploy`.

## Troubleshooting

- **The key command doesn't find the script.** Keep the `cd /convex` part. The script works only in that folder.
- **`BadAdminKey` or `BadDeployKey`.** The key is from another server, or `INSTANCE_SECRET` changed after you made it. Make a new one.
- **A webhook service refuses port 8443.** Give it the address with `/http` in it: `https://<app>.fly.dev/http/<path>`.
- **The dashboard doesn't load at work.** Some networks block port 6791. Run the dashboard on your computer: `docker run -e NEXT_PUBLIC_DEPLOYMENT_URL=https://<app>.fly.dev -p 6791:6791 ghcr.io/convex/convex-dashboard:<version>`, with the version from `containers.json`. Then open `http://localhost:6791`.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 24 s |

`npx convex deploy` sent a sample app with live queries, search, a scheduled job, a Node.js action, a webhook and file uploads, and each worked. A change reached an open screen in about 130 ms. The data survived a restart, a redeploy, an update to a newer version, and a move to a second server with `export` and `import`.

The logo is [`icon-512.png`](https://github.com/convex/convex-backend/blob/26984c6a3edad03fda0d181642f0eb25b1107ed2/npm-packages/dashboard-self-hosted/public/icon-512.png) from the Convex repository.
