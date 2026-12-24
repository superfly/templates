Umami is web analytics you host yourself, without cookies. One script on your site records page views, visitors, referrers, devices and countries, and the events you choose to track. Funnels, goals and retention reports show what people do after they arrive. It is open source under the MIT license, and an alternative to Google Analytics.

## What you can do with Umami

- See which campaign brought visitors, from the UTM tags in your links.
- Count clicks on a button or link by adding a `data-umami-event` attribute to it.
- Build a funnel from landing page to checkout and see where people leave.
- Send a client a share link to one site's stats, with no account.
- Ask Anthropic's Claude Code about your traffic through Umami's read-only MCP server, once you set `MCP_ENABLED=1` and make an API key.

## Hosting Umami on Fly.io

Umami is a Node.js app that keeps everything in PostgreSQL.

This template runs Umami on one VM that stays on, which Fly.io calls a Machine, with no disk of its own. The launch creates a Managed Postgres database, connects Umami to it, and generates the keys for sessions and two-factor sign-in.

The database starts on the Developer plan, which pauses when nothing is connected. The first page view after a quiet time waits while it wakes. Umami's script loads in the background, so your visitor doesn't wait for it.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app, sign in as `admin` with the password `umami`, and change it right away. Until you do, anyone who knows this default can get in. Nobody can sign up: you add people under Admin > Users.
2. Under Websites, add your site. Then select Edit, copy the tracking code, and paste it into the `<head>` of every page.
3. Before an update, run `fly mpg backup create <cluster id>` (`fly mpg list` shows the ID) and wait until `fly mpg backup list <cluster id>` shows it finished. Umami updates its database when a new version starts.
4. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.
5. The Developer plan keeps its daily backup for one day, so keep your own copy. Run `fly mpg proxy <cluster id>`, then in a second terminal `pg_dump "postgresql://<user>:<password>@127.0.0.1:16380/<database>" -f umami.sql`. `fly ssh console -C "printenv DATABASE_URL"` shows all three. `pg_dump` can't be older than the database's Postgres.

## Why run Umami on Fly.io

- **Umami sees the visitor, not the proxy.** Fly.io passes on each visitor's address, and the template tells Umami which header holds it.
- **Room for years of page views.** Move the database to a larger plan from the dashboard, and Umami's connection stays the same.
- **Your visitors' data is encrypted.** Managed Postgres encrypts it at rest and in transit.

## Questions

### Do ad blockers block self-hosted Umami?

Some do. EasyPrivacy blocks `script.js` on any address that starts with `umami.`, so pick another name for your domain. You can also set `TRACKER_SCRIPT_NAME` to a name such as `x.js` and `COLLECT_API_ENDPOINT` to a path such as `/api/x` under `[env]`, deploy, and copy the new tracking code.

### Does Umami need a cookie banner?

Umami's tracker sets no cookies, and Umami doesn't store IP addresses. Whether your site needs a notice depends on what else it uses and on your local law.

### How do I use my own domain?

Run `fly certs add <domain>`, point its DNS at the app, and open Umami there. It has no address setting. Copy the tracking code again and replace the old one on your sites.

### What if I lose the admin password?

Umami sends no reset email. Another admin can set a new password under Admin > Users, so make a second admin now. With no other admin, put a new bcrypt hash in the `user` table through `fly mpg connect <cluster id>`.

### How long does Umami keep data?

Until you delete it. Move a busy site to a larger plan before the Developer plan's storage fills.

## Links

- [Umami website](https://umami.is)
- [Umami source on GitHub](https://github.com/umami-software/umami)
- [Umami docs](https://docs.umami.is/docs)
- [Track events](https://docs.umami.is/docs/track-events)
- [Avoid ad blockers](https://docs.umami.is/docs/bypass-ad-blockers)
- [Managed Postgres on Fly.io](https://docs.fly.io/postgres)
