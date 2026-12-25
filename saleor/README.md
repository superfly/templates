# Saleor

[Saleor](https://saleor.io) is an open-source headless commerce platform, with a GraphQL API and a dashboard for staff. This template runs Saleor 3.23.56 with its dashboard and background worker in one Machine, with Managed Postgres and Redis.

## Before you deploy

Saleor signs every login with an RSA key that only you have, and it doesn't start without one. Run this in a terminal on macOS or Linux, and paste the one line that it prints as the **Signing key**:

```
echo $(openssl genrsa 2048 2>/dev/null)
```

Keep a copy in your password manager. With a new key, everyone has to sign in again.

## What it creates

- **One Machine:** `shared-cpu-4x` with 2 GB and 1 GB of swap, always on. Its containers are the API, the background worker, and the dashboard's nginx, which also serves the images.
- **One Managed Postgres cluster** on the `dev-256` plan, for products, customers and orders.
- **One Upstash Redis database** on the `fixed-250mb` plan, for the queue of background jobs and the cache.
- **One volume:** 10 GB at `/app/media`, for product images. Fly.io takes a snapshot each day and keeps it for 5 days.
- **Generated secrets,** such as `DJANGO_SUPERUSER_PASSWORD`, your first password. Only nginx answers on the public address.

Destroying the app also destroys the volume. The databases are separate: `fly mpg destroy <cluster id>` and `fly redis destroy <name>`.

## Monthly cost

About $30.28 in Ashburn (`iad`): $14.78 for the Machine, $10.00 for Redis, $4.00 for Postgres and $1.50 for the volume. Outbound data is extra.

## First sign-in

1. Make your staff account, with the email address that you gave and the password in `DJANGO_SUPERUSER_PASSWORD`. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer:

   ```
   fly ssh console -a <app> --container api -C "python /app/manage.py createsuperuser --noinput"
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

- **One Machine only.** A deploy stops the API for about 20 seconds.
- **Ten requests run at the same time,** and the others wait a moment. Saleor opens up to two database connections for each request, and the `dev-256` plan has 45 in total. On a larger plan, raise `hard_limit` in `fly.toml`.
- **The database plan suits a small shop.** In a test, 15 busy shoppers got their pages in about 0.4 seconds. Heavy traffic without a pause uses up the plan's CPU, and pages then take many seconds until it recovers.
- **Webhooks can't reach private addresses.** Saleor refuses them, so an app on your Fly.io private network needs a public address.
- **`/media/payloads/` isn't served.** Saleor keeps copies of its webhook data there, with customer details.
- **Extensions > Explore shows an error.** Its list of apps is only for Saleor Cloud.
- **The logo is missing in Saleor's own emails,** because this template doesn't serve `/static/`.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. For the images, run `fly volumes snapshots create <volume id>` (`fly volumes list -a <app>` shows the ID).
- **Update:** read the [upgrade page](https://docs.saleor.io/setup/upgrading), and go up one minor version at a time. Change the version and its `@sha256` digest on the `image` line in `fly.toml`, and for `worker` and `dashboard` in `containers.json`, or in `machine_config` in `fly.toml` after a dashboard launch. Keep `worker` on the same version as `fly.toml`. Then run `fly deploy`. It runs `python manage.py migrate` first, and stops if that fails. A new tag with the old digest deploys the old version.
- **Your own domain:** run `fly certs add <domain> -a <app>` and point its DNS at the app. Replace `<app>.fly.dev` with the domain under `[env]` in `fly.toml`, and run `fly deploy`.

## Troubleshooting

- **The deploy stops with `RSA_PRIVATE_KEY`.** The key is missing or cut off. Make a new one with the command above, and set it: `fly secrets set RSA_PRIVATE_KEY="$(openssl genrsa 2048 2>/dev/null)" -a <app>`. Then deploy again.
- **You lost your password.** Run `fly ssh console -a <app> --container api -C "python /app/manage.py changepassword <email>"`, and type a new one twice. The terminal shows it while you type.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.42 | `iad` | 4 min 17 s |

Most of that time is the first set of database migrations. Tested: the first sign-in and a changed password, a product with an image, an order, webhooks and a password email from the worker, private addresses refused, a restart with everything kept, and 15 shoppers at the same time.

The logo is [`safari-pinned-tab.svg`](https://github.com/saleor/saleor-dashboard/blob/3.23.47/public/favicons/safari-pinned-tab.svg) from Saleor's dashboard repo.
