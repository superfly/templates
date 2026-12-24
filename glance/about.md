Glance is a dashboard for your browser's start page. It puts feeds, YouTube uploads, Hacker News, the weather, markets and new software releases on one page, and you lay it out in a YAML file. It is free and open source under the AGPL-3.0 license.

## What you can do with Glance

- Read new posts from your blogs, Hacker News and Lobsters on one page.
- See new videos from the YouTube channels you pick.
- Track new releases of the projects you depend on, from GitHub, GitLab, Codeberg or Docker Hub.
- Make separate pages for work, home or markets.
- Show data from any JSON API with the custom API widget, or copy one from the community's collection.

## Hosting Glance on Fly.io

Glance is one small Go program on port 8080. It has no database and no settings page: the layout, the users and the widgets are all in `glance.yml`. It fetches each widget's data when you open the page, and keeps it in memory for that widget's cache time.

This template runs Glance on one VM that stops when nobody uses it, which Fly.io calls a Machine, with no disk of its own. The next visit starts it again, and that first page waits for the start and for fresh data. The launch asks for your weather location and puts a password on the page.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in as `admin` with the password from the launch. Visitors without it see only the sign-in page.
2. Change the widgets. In the saved `fly.toml`, the file is the `raw_value` under `[[files]]`. Edit it there, or move its text into `glance.yml` and replace `raw_value` with `local_path = 'glance.yml'`, then run `fly deploy`.
3. Put API tokens in secrets. Run `fly secrets set --stage GITHUB_TOKEN=<token>`, add `token: ${GITHUB_TOKEN}` to the releases widget, and run `fly deploy`. GitHub allows only 60 requests an hour without a token.
4. If the app doesn't start after a change, run `fly logs`. The mistake, with its line number or the missing secret, comes after `Config has errors`.
5. For your own domain, run `fly certs add <domain>` and point its DNS at the app. Glance needs no change.
6. Your backup is `fly.toml` and `glance.yml`, so keep them in Git.
7. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`.

## Why run Glance on Fly.io

- **An unused start page costs little.** The Machine stops when nobody visits, and then only storage is billed.
- **The same page is on every device.** It has a public HTTPS address and a mobile layout for your phone.
- **Tokens stay out of the layout file.** They are in an encrypted vault, and `glance.yml` holds only their names.

## Questions

### Why does the right password say there were too many attempts?

After 5 wrong passwords, Glance blocks the address for 5 minutes. Here that is your app's own public address, which visitors share, so someone else's wrong passwords can block you too. Wait 5 minutes.

### How do I change the password or sign everyone out?

Run `fly secrets set GLANCE_ADMIN_PASSWORD=<new password>`. Browsers that are signed in stay signed in for up to 14 days. To sign them out, run `fly secrets set GLANCE_SECRET_KEY="$(openssl rand -base64 64 | tr -d '\n')"`.

### Why is the Reddit widget empty?

Reddit refuses requests from servers that don't sign in, and it no longer accepts new requests for API access. If you already have an approved Reddit app, put its name, ID and secret under `app-auth`.

### Can Glance watch my home server?

Only if the server has a public address, because Glance runs on Fly.io and not in your network. The monitor widget checks only when you open the page, and it sends no alerts.

### Can each person have their own page?

No. You can add users under `auth.users`, but everyone who signs in sees the same pages. To-do lists are the exception: each browser keeps its own.

## Links

- [Glance source on GitHub](https://github.com/glanceapp/glance)
- [Configuration guide](https://github.com/glanceapp/glance/blob/main/docs/configuration.md)
- [Example pages](https://github.com/glanceapp/glance/blob/main/docs/preconfigured-pages.md)
- [Community widgets](https://github.com/glanceapp/community-widgets)
- [Autostop on Fly.io](https://docs.fly.io/launch/autostop-autostart)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
