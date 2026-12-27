# Node-RED

[Node-RED®](https://github.com/node-red/node-red) wires devices, APIs and online services together in a flow editor in the browser. Flows run on a schedule, answer webhooks, and can run your own JavaScript. A password keeps the editor for you. This template runs the official image, version 5.0.11.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB. It stays on, so flows run on time.
- **A 1 GB volume** at `/data` for the flows, their credentials and the nodes you install.
- **Two secrets:** `NODE_RED_ADMIN_PASSWORD`, from the input or generated, and `NODE_RED_CREDENTIAL_SECRET`, generated, which encrypts the passwords and keys saved in your flows.

`settings.js` in this folder turns on the sign-in: the user `admin`, with the password in `NODE_RED_ADMIN_PASSWORD`. Each deploy copies it to `/usr/src/node-red/settings.js`, and Node-RED starts with `--settings` pointing at it. To change other Node-RED settings, edit it and run `fly deploy`.

## Monthly cost

About $3.84 in Ashburn (`iad`): $3.69 for the Machine and $0.15 for the volume. Outbound data is extra.

## First sign-in

1. Save the admin password that the launch shows. Later, read it with `fly ssh console -a <app> -C "printenv NODE_RED_ADMIN_PASSWORD"`.
2. Open `https://<app>.fly.dev` and sign in as `admin`.
3. To change the password, run `fly secrets set NODE_RED_ADMIN_PASSWORD=<new password> -a <app>`.

Keep `NODE_RED_CREDENTIAL_SECRET`. Without it, Node-RED can't read the credentials saved in your flows.

## Known limits

- **Webhooks are public.** The password guards the editor and its API, not the URLs your HTTP In nodes serve. Check a token in the flow when an endpoint needs one.
- **One user.** To add more, change `users` and `authenticate` in `settings.js`.
- **512 MB is the size.** At 256 MB, flows answered under load, but installing a node from the palette ran out of memory and hung for more than 5 minutes. At 512 MB, the same install took 18 seconds with 221 MB free, and 10 clients on a webhook, the editor and the node list for 70 seconds had no failed requests, with 330 MB free.
- **A sign-in lasts 7 days.**
- **5 wrong passwords block an address for 10 minutes.** `"trust proxy": 2` in `settings.js` makes Node-RED count each visitor's own address. 50 wrong passwords in 10 minutes, from any addresses, block the sign-in for everyone.
- Not tested: an upgrade, Projects, and nodes that need build tools.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Snapshot before an update:** `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. A new version can change the database, and the old image doesn't change it back.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version.
- **Back up:** copy `flows.json`, `flows_cred.json` and `package.json` with `fly ssh sftp get /data/<file>`. Keep the output of `fly ssh console -C "printenv NODE_RED_CREDENTIAL_SECRET"` with them. Fly.io's daily snapshots, kept 5 days, are a second copy.
- **Time zone:** timers follow UTC. For local time, set `TZ = "America/New_York"`, or your own zone, under `[env]` in `fly.toml` and deploy.
- **Change `settings.js`:** in the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `settings.js` and replace `raw_value` with `local_path = 'settings.js'`, then run `fly deploy`.
- **Put a password on webhooks and dashboards:** run `node-red admin hash-pw` in `fly ssh console`, then add `httpNodeAuth: { user: "<name>", pass: "<hash>" },` inside `module.exports` in `settings.js`.
- **Use an API key in a flow:** run `fly secrets set MY_KEY=<value>`. In a node's field, write `${MY_KEY}`, and in a function node, `env.get("MY_KEY")`. An exported flow then holds only the name.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 18, 2026 | v0.5.38 | `iad` | 31 s |

With no password and with a wrong one, the editor's API refused access. With the admin password, a flow with a webhook, a repeating timer and saved credentials was deployed and ran. The flows, the sign-in and the credentials survived a restart and a redeploy, and the credentials file on the volume was encrypted.

On Dec 24, one address entered wrong passwords until it was refused. The right password still worked from another address, and a faked address header didn't get around the limit.

The logo is [`node-red-256.svg`](https://github.com/node-red/node-red/blob/da85f1cf05a581560f0571ad24332903c7804bfc/packages/node_modules/@node-red/editor-client/src/images/node-red-256.svg) from the Node-RED repo. Node-RED and the Node-RED logo are trademarks of the OpenJS Foundation.
