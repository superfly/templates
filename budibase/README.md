# Budibase

[Budibase](https://budibase.com) is an open source, low-code builder for internal tools: forms, admin panels, automations and AI agents on top of your data. This template runs the project's all-in-one image, version 4.6.0, on one Machine.

## What it creates

- **One Machine:** `shared-cpu-8x` with 4 GB and 1 GB of swap, always on. The image runs everything Budibase needs, with its own databases and file storage. With 2 GB, the page only gave errors. With two CPUs, a restart after 200 automation runs took almost 8 minutes.
- **One volume:** 5 GB at `/data`, for your apps, their data, uploaded files and accounts. It grows by 5 GB each time it is 80% full, up to 100 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Your admin account,** from the email you enter and a generated password.
- **Generated secrets** for sign-in sessions, encryption, and each internal service.
- **One small fix for version 4.6.0,** the `[[files]]` entry in `fly.toml`. The image starts its AI service, LiteLLM, with a variable named `NODE_CHANNEL_FD`, and Node.js 26 stops with an error when it sees it. Without the fix, Budibase takes 2 minutes longer to start and has no AI. The entry is one line of Python that removes the variable for LiteLLM only. It does no harm in a later version, and you can delete it when Budibase fixes the problem.

## Monthly cost

About $30.30 in Ashburn (`iad`): $29.55 for the Machine and $0.75 for the volume. Each 5 GB that the volume grows adds $0.75. Outbound data is extra.

## First sign-in

1. Save the admin password from the launch page.
2. Open `https://<app>.fly.dev` and sign in with your email and that password.
3. Budibase opens an empty workspace. Add a table or connect a database, then build your first app. Nobody else sees it until you publish it.
4. Change your password: open the menu under your email and choose **Update password**. Then run `fly secrets unset -a <app> BB_ADMIN_USER_EMAIL BB_ADMIN_USER_PASSWORD`, as Budibase recommends. This restarts Budibase.

If you change the admin's email in Budibase and keep those two secrets, the next restart makes a second admin with the old email.

## Email

Budibase needs a mail server to send invitations and password resets. Add yours under **Settings**, **Email**. Without one, you can still add people by hand and give them a password.

## AI agents

Agents and AI steps need a model. Add your own API key from OpenAI, Anthropic, Google or another provider under **Settings**, **AI models**.

## Databases on your private network

Budibase refuses to connect to private addresses, so that someone who builds apps can't reach your other servers. To use Fly.io Managed Postgres or a database in another of your Fly.io apps, add this line under `[env]` in `fly.toml` and run `fly deploy`:

```
BLACKLIST_IPS = "127.0.0.0/8,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,100.64.0.0/10,169.254.0.0/16,0.0.0.0/8,::1/128,fe80::/10"
```

It keeps Budibase's own list, without the range that Fly.io private networks use. After that, everyone who can build apps in Budibase can reach everything on that network.

## Known limits

- **Each deploy or restart takes Budibase down for about a minute and a half,** because its databases restart too. Automation runs that wait in the queue go on after the restart. A run that is in progress at that moment stops, and Budibase doesn't start it again.
- **One Machine only.** A second one would start with its own empty data.
- **Private addresses are blocked at first,** Managed Postgres included. See [Databases on your private network](#databases-on-your-private-network).
- **Keep the generated secrets.** Budibase uses `API_ENCRYPTION_KEY` to encrypt the keys it stores, so a new value makes them unreadable.
- **The free plan** has one workspace and keeps automation logs for a day. A license key adds [more](https://budibase.com/pricing).
- Not tested: a real mail server, an outside database, an AI model, single sign-on, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up everything:** find the volume with `fly volumes list`, then run `fly volumes snapshots create <volume id>`.
- **Back up one workspace:** export it under **Settings**, **General**. You can include the rows and set a password on the file.
- **Update Budibase:** the version is pinned, so nothing updates by itself. Take a snapshot first. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Budibase fixes security problems often, so watch its [releases](https://github.com/Budibase/budibase/releases).
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app. Then set `PLATFORM_URL` to `https://<domain>` in `fly.toml` and run `fly deploy`.

## Troubleshooting

- **The page shows an error right after a deploy.** Budibase takes about a minute and a half to start.
- **"Too Many Requests" (429).** All visitors share one limit of 500 requests a second. Raise `PROXY_RATE_LIMIT_API_PER_SECOND` in `fly.toml`.
- **Five wrong passwords lock an account** for 15 minutes.
- **"Host is blocked or could not be resolved safely".** The database has a private address. See [Databases on your private network](#databases-on-your-private-network).

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 147 s |

The admin account from the launch worked in a browser, a wrong password was refused, and nobody else could make an admin. A table, a row, an uploaded file and a published app stayed after a restart and a redeploy from a saved `fly.toml`. From another Machine on the same private network, CouchDB didn't answer, and Redis and MinIO refused a request without a password. 300 requests, 60 at a time, all got an answer. After 200 automation runs and a restart, the page was back in 95 s, and all the runs that had waited in the queue finished. At 85% full, the volume grew from 5 GB to 10 GB in seconds, with no restart. With the `BLACKLIST_IPS` line, Budibase tried an address on the private network and still refused the other private ranges.

The logo is the project's own [emblem](https://github.com/Budibase/budibase/blob/master/packages/builder/assets/bb-emblem.svg).
