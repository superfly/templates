# Apache Superset

[Apache Superset](https://superset.apache.org) makes charts and dashboards from the databases you already have, and has a SQL editor for the questions no dashboard answers. This template runs the official image, version 6.1.0.

## What it creates

- **One Machine:** `shared-cpu-2x` with 1 GB and 512 MB of swap, always on. It has no volume.
- **One Managed Postgres cluster** on the Developer plan, for Superset's own data: accounts, charts, dashboards and saved queries. The data you chart stays in your own databases.
- **Two generated secrets:** `SUPERSET_ADMIN_PASSWORD`, for the first account, and `SUPERSET_SECRET_KEY`, which signs the sessions and encrypts the database passwords you save.
- **One settings file:** `superset_config.py`, copied to `/app/pythonpath`. It makes Superset trust Fly Proxy for the visitor's address and HTTPS, and keeps the session cookie on HTTPS.

Destroying the app leaves the Postgres cluster, with your dashboards in it. It keeps costing money until you destroy it too.

## Monthly cost

About $11.39 in Ashburn (`iad`): $7.39 for the Machine and $4 for Postgres. Outbound data is extra.

## First sign-in

1. Save the admin password. The launch shows it once. Later, `fly ssh console -a <app> -C "printenv SUPERSET_ADMIN_PASSWORD"` prints it.
2. Open `https://<app>.fly.dev` and sign in as `admin`. The launch makes this account. There is no default password and no sign-up page.
3. Under **Settings**, **Database Connections**, connect the database you want to chart. Use a database user that can only read.

## Known limits

- **The image is Superset's `-dev` build.** The normal image has no driver for Postgres, so it can't reach even its own database. The `-dev` one has the drivers and starts the same server, and Superset's own Compose file uses it. It also holds tools for developers that you don't need. For a large company, Superset recommends [building your own image](https://superset.apache.org/admin-docs/installation/docker-builds/).
- **It connects to PostgreSQL, MySQL, BigQuery, Trino, Druid and DuckDB.** Snowflake, ClickHouse, SQL Server and others need an image of your own with [their driver](https://superset.apache.org/user-docs/databases/).
- **No alerts or reports by email.** They need a worker, Redis and a browser, which aren't in this template.
- **No cache.** Each chart asks your database again when someone opens it.
- **Slow queries stop,** by Superset's default after 30 seconds in the SQL editor and 60 in a chart. To change that, set `SQLLAB_TIMEOUT` and `SUPERSET_WEBSERVER_TIMEOUT` in `superset_config.py`.
- **Wrong passwords aren't slowed down.** In the test, 90 tries in 6 seconds all got through to the password check. Give every account a long password.
- **Superset's pages send an anonymous usage ping** to `scarf.sh`. Superset's `SCARF_ANALYTICS=False` doesn't stop it here, because it only works when the image is built. In the test, the pages sent as many pings with it as without.
- Not tested: databases other than Postgres, sign-in through an identity provider, embedded dashboards, the MCP server, the password reset command below, more than one Machine, a custom domain, and an upgrade.

## Update and back up

- **After a dashboard launch,** run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.
- **Back up before an update:** `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID), and wait until `fly mpg backup list <cluster id>` shows it finished. The Developer plan keeps its daily backup for 1 day, so keep a copy of your own too.
- **Update:** change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. A new tag with the old digest deploys the old version. Keep the `-dev` at the end of the tag. The release command changes the database, and the old image doesn't change it back. Check that `superset db upgrade`, `superset fab create-admin` and `superset init` are still the steps in Superset's [`docker-init.sh`](https://github.com/apache/superset/blob/master/docker/docker-init.sh).
- **Keep `SUPERSET_SECRET_KEY` with your backup:** `fly ssh console -a <app> -C "printenv SUPERSET_SECRET_KEY"`. With another key, Superset can't read the database passwords you saved.
- **Change a setting:** edit `superset_config.py` and run `fly deploy`. After a dashboard launch, the file's text is the `raw_value` under `[[files]]` in the saved `fly.toml`.
- **Forgotten admin password:** `fly ssh console -a <app> -C "superset fab reset-password --username admin --password <new password>"`.
- **Open a dashboard to anyone with the link:** add these lines to `superset_config.py`, run `fly deploy`, then open that dashboard's **Edit properties** and add Public under **Roles**. Other dashboards stay closed. After this, an API call with a token reads dashboards as a visitor does.

  ```python
  PUBLIC_ROLE_LIKE = "Public"
  FEATURE_FLAGS = {"DASHBOARD_RBAC": True}
  ```

- **Your own domain:** run `fly certs add <domain>` and point its DNS at the app.

## Troubleshooting

- **You deleted `admin`, and it is back.** Each deploy makes the account again when it's missing, with the password in `SUPERSET_ADMIN_PASSWORD`. To close it for good, open **Settings**, **List Users**, and make it inactive instead.
- **"Could not load database driver".** The image has no driver for that database. See Known limits.
- **The deploy stops at the release command.** The database change failed, and the old version keeps running. Read its lines with `fly logs -a <app>`.
- **Someone can't see a dashboard.** Under **Settings**, **List Roles**, make a role of your own with access to its dataset, and give it to them next to Gamma. Don't change Admin, Alpha, Gamma or sql_lab: each deploy sets those back.

## Last tested

| Date | flyctl | Region | Time to healthy |
|---|---|---|---|
| Dec 25, 2026 | v0.5.41 | `iad` | 218 s |

The admin signed in through a browser with the generated password, and a password changed later still worked after a deploy. A Postgres database was connected, and a table made in the SQL editor became a dataset, a chart and a dashboard. All of it survived a redeploy and a restart. With no sign-in, every page and API address asked for one, except the health and version addresses. A stranger couldn't sign up. With the two lines for public dashboards, a visitor saw the chosen dashboard and not the other one, also after `superset init` ran again. 10 people at once for 30 seconds gave no errors, with about 420 MB free.

The logo is [`docs/static/img/superset-logo-icon-only.png`](https://github.com/apache/superset/blob/c83fb2bb1dcfac41ac51bcebd82471f4a7180d18/docs/static/img/superset-logo-icon-only.png) from the Superset repo. Apache, Apache Superset, Superset and the Superset logo are either registered trademarks or trademarks of the [Apache Software Foundation](https://www.apache.org) in the United States and/or other countries.
