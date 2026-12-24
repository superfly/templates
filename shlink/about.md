Shlink is a URL shortener you host yourself and run through a REST API, a command line or its web client. It makes short links on your own domain, records each visit, and can send one link to different places by device or language. It is open source under the MIT license.

## What you can do with Shlink

- Make a short link from your own code with one API call, with a custom ending, tags, an end date or a limit on visits.
- Send iPhone users to the App Store and Android users to Google Play from the same link.
- See each link's visits by date, browser, system and referrer, and compare campaigns by tag.
- Bring your links over from Bitly, YOURLS, Kutt or a CSV file with `shlink short-url:import`. Shlink's docs ask for 512 MB of memory for PHP while it runs.
- Serve several short domains from one server.

## Hosting Shlink on Fly.io

Shlink is a PHP server that answers the short links and the API. It has no web page of its own to manage links. You use the project's web client at app.shlink.io, which runs in your browser and calls your server directly. Shlink's docs don't support SQLite for production, because it can reach its limits with a lot of data or traffic. They name MySQL, MariaDB, Postgres and SQL Server instead.

This template runs Shlink on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for a SQLite database. That suits a personal or small team shortener. The launch generates the first API key.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open [app.shlink.io](https://app.shlink.io), choose Add a server, and enter the app's `https://` address and the API key from the launch.
2. To use your own domain, run `fly certs add <domain>` and point its DNS at the app. Then set `DEFAULT_DOMAIN` in `fly.toml` to the domain, without `https://`, and run `fly deploy`. Until then, new links use the fly.dev address.
3. To see countries and cities, get a free license key from MaxMind and run `fly secrets set GEOLITE_LICENSE_KEY=<key>`.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, run `php -r "(new PDO('sqlite:/etc/shlink/data/database.sqlite'))->exec(\"VACUUM INTO '/tmp/shlink.sqlite'\");"` in `fly ssh console`. Copy it off with `fly ssh sftp get /tmp/shlink.sqlite`, and delete the old copy before the next one. Fly.io's daily Volume snapshots last 5 days.

## Why run Shlink on Fly.io

- **Links and API calls get an answer at any hour.** The Machine stays on, so the first visitor of the day doesn't wait for a start.
- **The web client connects without extra setup.** It needs your server on a public HTTPS address, and the app has one from the first deploy.
- **Visit history is encrypted at rest.** Links, visits and API keys are on the Volume.

## Questions

### What does app.shlink.io get to see?

The web client saves your server's address and API key in your browser's local storage and talks to your server from there. To avoid the hosted page, run the project's `shlink-web-client` image yourself.

### Do my old links break when I change the domain?

No. Links you shared on the fly.dev address keep working after you change `DEFAULT_DOMAIN`, as long as the app keeps that address.

### I lost the API key. How do I get a new one?

Run `shlink api-key:generate` in `fly ssh console`, and save it, because Shlink shows it only once. `shlink api-key:list` shows the others, with the launch key in full, and `shlink api-key:delete` removes one.

### Does Shlink store visitors' IP addresses?

Only in part. By default, it removes the last part of each address before it saves the visit. A visitor can fake the address, so don't rely on it.

## Links

- [Shlink website](https://getshlink.org)
- [Shlink source on GitHub](https://github.com/getshlink/shlink)
- [Shlink docs](https://getshlink.org/documentation/)
- [Import links into Shlink](https://getshlink.org/documentation/advanced/import-short-urls/)
- [Databases Shlink supports](https://getshlink.org/documentation/supported-db-engines/)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
