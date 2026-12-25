# Saleor

[Saleor](https://saleor.io) is an open-source headless commerce platform, with a GraphQL API and a dashboard for staff. This template runs Saleor 3.23.56 with its dashboard, background worker, Postgres and Valkey in one Machine.

## Before you deploy

Saleor signs every login with an RSA key that only you have, and it doesn't start without one. Run this in a terminal on macOS or Linux, and paste the one line that it prints as the **Signing key**:

```
echo $(openssl genrsa 2048 2>/dev/null)
```

Keep a copy in your password manager. With a new key, everyone has to sign in again.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB and 1 GB of swap, always on. It has five containers: `api`, `worker` (background jobs), `dashboard` (nginx, which also serves the images), `postgres` (products, customers and orders) and `valkey` (the job queue and the cache). Postgres and Valkey listen on `127.0.0.1` only, so nothing outside the Machine can reach them.
- **One volume:** 10 GB at `/app/media`, for the product images, and for the database and the job queue in `postgres`. nginx never serves that folder. The volume grows by 1 GB each time it is 80% full, up to 50 GB. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Generated secrets,** such as `DJANGO_SUPERUSER_PASSWORD`, your first password. Only nginx answers on the public address.

Destroying the app deletes the volume, with the whole shop.

## Monthly cost

About $16.28 in Ashburn (`iad`): $14.78 for the Machine and $1.50 for the volume. Outbound data is extra.

## First sign-in

**The shop answers with errors until you run the first command.** A new database has no tables, and Saleor doesn't make them by itself.

1. Make the tables, and then your staff account, with the email address that you gave and the password in `DJANGO_SUPERUSER_PASSWORD`. The command takes about 5 minutes, and needs [flyctl](https://docs.fly.io/flyctl/install) on your computer. If your connection drops, run it again. It goes on where it stopped. The restart at the end starts the worker's timetable, which stops when there are no tables. It can take over a minute, because the work before it uses up the Machine's spare CPU time:

   ```
   fly ssh console -a <app> --container api -C "sh -c 'python /app/manage.py migrate && python /app/manage.py createsuperuser --noinput'" && fly apps restart <app>
   ```

2. Sign in at `https://<app>.fly.dev/dashboard/`, and change the password there.
3. Create a channel with your currency and country, a warehouse, and your first product.

Your storefront talks to `https://<app>.fly.dev/graphql/`. Saleor's [Next.js storefront](https://github.com/saleor/storefront) is a ready start.

## Optional settings

- **Email to your staff,** such as a password reset. Set your mail server, put the sender's address in `DEFAULT_FROM_EMAIL` under `[env]` in `fly.toml`, and run `fly deploy`. A special character in the password must be percent-encoded:

  ```
  fly secrets set --stage EMAIL_URL='smtp://<user>:<password>@<host>:587/?tls=True' -a <app>
  ```

- **Email to your customers,** such as order confirmations. Saleor sends these with its [SMTP app](https://docs.saleor.io/developer/app-store/apps/smtp/overview), a small service from its [apps repo](https://github.com/saleor/apps) that you run beside the store. Install an app with its manifest address, under **Extensions** in the dashboard.
- **Payments.** This template has no payment app. Saleor's makers publish the code of [one for Stripe](https://docs.saleor.io/developer/app-store/apps/stripe/overview), also in the apps repo. It needs a DynamoDB table on AWS. The repo has no Dockerfiles for production, so a developer has to build each app.
- **Usage data is off.** Without `SEND_USAGE_TELEMETRY = "False"` in `[env]`, Saleor sends [usage data](https://docs.saleor.io/setup/usage-telemetry) to its makers each day.
- **Every other setting** is in Saleor's [configuration page](https://docs.saleor.io/setup/configuration). A setting under `[env]` in `fly.toml` reaches all containers. A secret reaches only the containers that list it.

## Known limits

- **One Machine only.** A restart stops the shop for about 20 seconds, or over a minute right after a busy time. An update stops it for about a minute.
- **Ten requests run at the same time,** and the others wait a moment. On a larger Machine, raise `hard_limit` in `fly.toml`.
- **The size suits a small shop.** 10 people who opened shop and dashboard pages with no pause for 30 seconds, four times in a row, got no errors. Half of the answers took 0.3 seconds or less, and 95% took 3.3 seconds or less. About 400 MB of memory stayed free.
- **Webhooks can't reach private addresses.** Saleor refuses them, so an app on your Fly.io private network needs a public address.
- **`/media/payloads/` isn't served.** Saleor keeps copies of its webhook data there, with customer details.
- **Extensions > Explore shows an error.** Its list of apps is only for Saleor Cloud.
- **The logo is missing in Saleor's own emails,** because this template doesn't serve `/static/`.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. It holds the database and the images.
- **Your own copy of the database:** run `fly ssh console -a <app> --container postgres -C "pg_dump -U saleor -Fc -f /tmp/saleor.dump saleor"`, then `fly ssh sftp get -a <app> --container postgres /tmp/saleor.dump`. Keep it out of `/app/media`, where anyone could download it.
- **Restore that copy:** these commands load it into a second database, and replace the old one only after that works. The last but one empties the cache and drops the jobs that wait.

  ```sh
  fly ssh sftp put -a <app> --container postgres saleor.dump /tmp/restore.dump
  fly ssh console -a <app> --container postgres -C "createdb -U saleor restored"
  fly ssh console -a <app> --container postgres -C "pg_restore -U saleor -d restored /tmp/restore.dump"
  fly ssh console -a <app> --container postgres -C "dropdb -U saleor --force saleor"
  fly ssh console -a <app> --container postgres -C "psql -U saleor -d postgres -c 'ALTER DATABASE restored RENAME TO saleor'"
  fly ssh console -a <app> --container valkey -C "valkey-cli flushall"
  fly apps restart <app>
  ```

- **Update:** read the [upgrade page](https://docs.saleor.io/setup/upgrading), and go up one minor version at a time. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, and for `worker` and `dashboard` in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Keep `worker` on the same version as `fly.toml`. A new tag with the old digest deploys the old version. Then run these commands. The shop can answer with errors until the last one ends:

  ```sh
  fly deploy
  fly ssh console -a <app> --container api -C "python /app/manage.py migrate"
  fly apps restart <app>
  ```

- **Postgres and Valkey** are in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Stay on Postgres 16: a new major version can't read the old files.
- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Replace `<app>.fly.dev` with the domain under `[env]` in `fly.toml`, and run `fly deploy`.

## Troubleshooting

- **"Internal Server Error" on a new shop, or a sign-in that fails.** The database has no tables yet. Run the first command in [First sign-in](#first-sign-in).
- **The deploy never gets healthy, and `fly logs` names `RSA_PRIVATE_KEY` or a `PEM private key`.** The key is missing or cut off. Make a new one with the command above, and set it: `fly secrets set RSA_PRIVATE_KEY="$(openssl genrsa 2048 2>/dev/null)" -a <app>`. That restarts the shop too.
- **You lost your password.** Run `fly ssh console -a <app> --container api -C "python /app/manage.py changepassword <email>"`, and type a new one twice. The terminal shows it while you type.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 43 s |

The first setup command took another 4 to 5 minutes. Tested: the setup, also after a cut connection, a sign-in, an uploaded image, 300 waiting jobs that were all still there after Valkey was killed and after a restart, a dump and its restore, an update from 3.23.40, and the load above.

The logo is [`safari-pinned-tab.svg`](https://github.com/saleor/saleor-dashboard/blob/3.23.47/public/favicons/safari-pinned-tab.svg) from Saleor's dashboard repo.
