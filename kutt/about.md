Kutt is a URL shortener you host yourself, on your own domain. It makes short links with names you choose, counts who opens them, and has an admin page and an API. It is open source under the MIT license, with no charge per link or per user.

## What you can do with Kutt

- Give a long URL a short address you can say out loud, such as `go.example.com/spring-sale`, and change where it leads later.
- Set a link to expire after a few days, or put a password on it before you send it to a client.
- See which browsers, countries and sites a link's visits came from, over the last day, week, month or year.
- Make links from a script or a CI job, with an API key from Settings.
- Give each teammate an account with its own links, while the admin sees and can ban any link.

## Hosting Kutt on Fly.io

Kutt is one Node.js process. It keeps the links, accounts and visit counts in a database, which can be SQLite, Postgres or MySQL. Every short link you have shared goes through it, so when it is down, none of them open. It builds each short link from one setting, `DEFAULT_DOMAIN`.

This template runs Kutt on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the SQLite database. The launch generates the secret that signs sessions and sets `DEFAULT_DOMAIN` to the app's fly.dev address.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app and create the admin account right away. Until you do, anyone who opens the URL can.
2. To use your own domain, run `fly certs add <domain>` and point its DNS at the app. Then set `DEFAULT_DOMAIN` in `fly.toml` to the domain, without `https://`, and run `fly deploy`. Until then, new links use the fly.dev address.
3. Choose a long password. Kutt doesn't limit sign-in attempts by default.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID), and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open `fly ssh console`, run `cd /kutt`, then `node -e "require('better-sqlite3')('/var/lib/kutt/data.sqlite').backup('/tmp/kutt.sqlite')"`. Copy it off with `fly ssh sftp get /tmp/kutt.sqlite`. Fly.io also snapshots the Volume every day and keeps each snapshot for 5 days.

## Why run Kutt on Fly.io

- **Short links keep answering.** The Machine stays on, so nobody who opens a link waits for a server to start.
- **Short links open over HTTPS on your domain.** After you add the domain, Fly.io issues its certificate and renews it.
- **Unannounced links sit on an encrypted disk.** The links, accounts and API keys are on a Volume encrypted at rest.

## Questions

### Do my old links break when I change the domain?

No. Links you shared on the fly.dev address keep working after you change `DEFAULT_DOMAIN`, as long as the app keeps that address.

### Who can make links or see the stats?

Only people with an account, and each person sees the stats of their own links, while the admin sees them all. Sign-up is closed, so the admin adds people under Admin > Users with Create user. Anyone can add `+` to a short link to see where it leads, unless it has a password.

### Does Kutt store visitors' IP addresses?

No. Kutt uses the address to look up a country, then saves only counts by browser, system, country and referrer. Visits from known bots aren't counted.

### How do I reset a forgotten password?

The reset link needs email, which is off at first. Set `MAIL_ENABLED`, `MAIL_HOST` and the other `MAIL_` settings in `fly.toml`, save the mail password with `fly secrets set MAIL_PASSWORD=<password>`, and run `fly deploy`.

## Links

- [Kutt website](https://kutt.to)
- [Kutt source on GitHub](https://github.com/thedevs-network/kutt)
- [Kutt API docs](https://docs.kutt.to)
- [Kutt settings](https://github.com/thedevs-network/kutt#configuration)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
