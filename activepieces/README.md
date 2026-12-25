# Activepieces

[Activepieces](https://www.activepieces.com) connects apps with flows: something happens in one place, and the steps you drew run in others, with AI steps where you want them. This template runs the official image, `0.95.0`, in its single-container setup.

## What it creates

- **One Machine:** `shared-cpu-4x` with 4 GB, always on, for the editor, the API, the runs, the embedded Postgres database (PGLite) and the run queue.
- **One 5 GB volume** at `/root/.activepieces`, for the database.
- **Two generated secrets:** `AP_ENCRYPTION_KEY`, which protects your saved connections, and `AP_JWT_SECRET`, which signs sessions.

## Monthly cost

About $27.54 in Ashburn (`iad`): $26.79 for the Machine and $0.75 for the volume. Outbound data is extra.

The embedded database keeps the price down. Activepieces copies its whole catalog of app connections, about a gigabyte, into its database. The $4 Managed Postgres plan is too small for that, and the $38 plan with Redis brings the app to about $61 a month. In tests, the embedded database was as fast as the $38 plan.

## First sign-in

1. Open `https://<app>.fly.dev/sign-up` as soon as it's up, and create your account. The first account is the admin, and after it, sign-up is by invitation only.
2. Save the encryption key: `fly ssh console -a <app> -C "printenv AP_ENCRYPTION_KEY"`
3. Choose **Build a Flow > Start from scratch**.

For a first test, use the **Webhook** trigger with a **Return Response** step, publish the flow and call its URL.

## Known limits

- **Sign up right after the launch.** Until you do, anyone who finds the address can become the admin.
- **For one person or a small team.** Activepieces' docs recommend a separate Postgres and Redis for production, and they give no way to move the embedded database there. See [A busy team](#a-busy-team) before you build a lot.
- **One Machine only.** The database is on its volume, and a second Machine would start with an empty one. A restart takes about 2 minutes. Flows stop meanwhile, and a scheduled run that was due then is skipped.
- **Code steps can read the app's settings.** Flows run without a sandbox, which is Activepieces' default for a server with one team. A Code step can read the app's secrets, so invite only people you trust with them.
- **The catalog fills in the background** after the first launch. The newest version of each app connection is there after about 2 minutes. Older versions follow for about 20 minutes. The app works meanwhile, but in the last few minutes it can take 10 seconds or more to answer.
- **One run at a time.** Others wait in the queue. Raise `AP_WORKER_CONCURRENCY` in `[env]`, with more memory.
- **A run can take up to 10 minutes.** `AP_FLOW_TIMEOUT_SECONDS` changes it.
- **Paid features are off.** The free edition has no SSO, SCIM, custom roles, audit logs, branding, Git sync or secret managers. They need a license from Activepieces, and its Enterprise edition doesn't run on the embedded database.
- **Two marks on the Health page are normal.** **Platform Admin > Health** shows **Needs attention** for disk, because Activepieces asks for 30 GB. The volume has 5 GB, and about 0.7 GB was in use right after setup. `fly volumes extend` makes it larger. It shows the same for the version when a newer one is out: the template stays on a tested version until you [update](#update-and-back-up).
- **No email yet.** Invitations and password resets need SMTP: `AP_SMTP_HOST`, `AP_SMTP_PORT`, `AP_SMTP_USERNAME`, `AP_SMTP_PASSWORD`, `AP_SMTP_SENDER_EMAIL` and `AP_SMTP_SENDER_NAME`, with `fly secrets set`.
- Not tested: connections to other apps, AI steps, invitations, SMTP and a custom domain.

## A busy team

Start with a new app on Managed Postgres and Redis when many people will build flows, or flows run all day. Copy flows over by exporting and importing them, and connect the apps again.

- **Postgres:** the Basic plan or larger, with the `vector` extension on. Set `AP_DB_TYPE = "POSTGRES"` in `fly.toml` and `AP_POSTGRES_URL` as a secret, with the direct address and not the pooler.
- **Redis:** a fixed plan with eviction off. Set `AP_REDIS_TYPE = "STANDALONE"` in `fly.toml` and `AP_REDIS_URL` as a secret, with `?family=0` at the end, because the address is IPv6 only.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Keep the encryption key.** `fly ssh console -a <app> -C "printenv AP_ENCRYPTION_KEY"` prints it. Without it, a restored backup can't read your connections. Never change it.
- **Back up before an update:** `fly volumes list -a <app>` shows the volume's ID, and `fly volumes snapshots create <volume id>` copies it. Fly.io also takes a snapshot every day and keeps it for 5 days.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Read [the breaking changes](https://www.activepieces.com/docs/about/breaking-changes) first.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app, then set `AP_FRONTEND_URL` in `fly.toml` to the new address and deploy. Webhook URLs change with it.

## Troubleshooting

- **`Out of memory` in the logs, and the app starts again and again.** The Machine has less than 4 GB. With 2 GB, the first start never finishes.
- **Runs stay queued.** A long run is holding the only slot. Raise `AP_WORKER_CONCURRENCY`.
- **The volume fills up.** Run `fly volumes extend <volume id> --size 10 -a <app>`.
- **A deploy takes a few minutes to replace the Machine.** It waits up to 5 minutes for running flows to finish.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 1 min 1 s |

The first account became the admin, and a second sign-up was refused. A published webhook flow answered in about 0.3 seconds, and in up to 10 seconds during the last minutes of the first catalog copy. A flow on a one-minute schedule ran every minute. Both flows and their past runs were still there after a restart, and the schedule went on by itself.

The logo is [`packages/web/public/logo.svg`](https://github.com/activepieces/activepieces/blob/a352bbd3e042b65c1aaca740f6a630447f9faa24/packages/web/public/logo.svg) from the Activepieces repo.
