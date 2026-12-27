# Hasura

[Hasura](https://hasura.io) reads a Postgres database and gives you GraphQL and REST APIs on it, with permissions for each role. This template runs the official open source (Community Edition) image of Hasura GraphQL Engine v2, version 2.51.11.

## What it creates

- **One Machine:** `shared-cpu-1x` with 512 MB, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for your tables. Hasura keeps its own settings in the same database, in the `hdb_catalog` schema.
- **One generated secret:** `HASURA_GRAPHQL_ADMIN_SECRET`, which opens the console and every API.

Destroying the app leaves the Postgres cluster, with your data in it. It keeps costing money until you destroy it too.

## Monthly cost

About $7.69 in Ashburn (`iad`): $3.69 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the admin secret. The launch shows it once. Later, `fly ssh console -a <app> -C "printenv HASURA_GRAPHQL_ADMIN_SECRET"` prints it.
2. Open `https://<app>.fly.dev/console` and enter the admin secret.
3. Under **Data**, create a table or track the ones you have. Then try a query under **API**.
4. Before an app uses the API, give its role permissions on each table, and set up sign-in with [JWT](https://hasura.io/docs/2.0/auth/authentication/jwt/) or a webhook. **Never put the admin secret in a web page or a phone app:** it can read, change and delete everything.

## Known limits

- **Four addresses answer without the admin secret,** and none of them shows your data: the console's sign-in page, `/healthz` (also at `/hasura/healthz`), `/v1/version`, and `/dev/rts_stats`, which gives the server's memory counters. Hasura has no setting that closes the last one.
- **10 database connections for each pool.** The Developer plan allows 45 in all, and Hasura's default of 50 made requests fail with 80 clients at once. With 10, the same test had no errors. On a larger Postgres plan, raise **Max Connections** in the `default` database's settings under **Data**. Hasura reads `HASURA_GRAPHQL_PG_CONNECTIONS` for that database at the first start only.
- **The console contacts other sites from your browser:** Google Fonts, YouTube, and Hasura's servers for release news. Hasura's own usage reports are off.
- **Any website can call the API** if it has the secret or a valid token. To allow only yours, set `HASURA_GRAPHQL_CORS_DOMAIN`.
- **Only Postgres is set up.** Some other databases, such as MySQL, need Hasura's data connector, a second service that isn't in this template.
- Not tested: JWT and webhook sign-in, Actions, remote schemas, the Hasura CLI, more than one Machine, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The backup holds your tables and Hasura's settings. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Keep the `-ce` at the end of the tag: the image without it also holds Hasura's commercial parts.
- **Keep your API's setup in Git:** export the metadata from the console's **Settings**.
- **Change the admin secret:** `fly secrets set HASURA_GRAPHQL_ADMIN_SECRET=<new secret> -a <app>`. The old one stops at once.
- **Turn the console off** when the API is live: set `HASURA_GRAPHQL_ENABLE_CONSOLE = "false"` in `fly.toml` and run `fly deploy`.
- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app.

## Troubleshooting

- **`"x-hasura-admin-secret" required, but not found`.** The request has no secret and no token. GraphQL sends this error with status 200, so read the body and not only the status.
- **`connection error` under load.** The apps on this database use all of its connections. Lower a pool, or move to a larger Postgres plan.
- **A role can't see a table or a column.** Hasura hides everything until you allow it. Open the table under **Data**, then **Permissions**.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 84 s |

Every address in the server's source was tried with no secret, a wrong one and a made-up admin role, and only the four above answered. The console and live queries refused the same. With the secret, two related tables, a role with row and column limits, a REST endpoint and a live query worked. The data survived a restart, and changing the admin secret stopped the old one. On a first app with 1 GB, an event trigger and a scheduled trigger called their webhooks, and the data survived a redeploy. 80 clients at once for 28 seconds got more than 10,000 answers with no errors.

The logo is [`assets/brand/hasura_icon_colour.svg`](https://github.com/hasura/graphql-engine/blob/15af404206c3243d4cd88feec1783775ed8425e5/assets/brand/hasura_icon_colour.svg) from the Hasura repo.
