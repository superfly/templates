Directus puts an admin app and a REST and GraphQL API on top of a SQL database. Developers define the content in the browser, editors fill it in, and websites and apps read it from the API. Teams use it as a headless CMS or a back office.

## What you can do with Directus

- Model content as collections with fields and relations, stored as ordinary database tables.
- Upload images and get them resized through the URL.
- Automate work with flows, such as a webhook when an item changes.
- Let Anthropic's Claude or OpenAI's ChatGPT edit content over MCP, with the permissions of the user you connect. MCP is off until you turn it on.

## Hosting Directus on Fly.io

Directus needs a database and a place for uploads. Its docs give 512 MB of memory as the minimum and recommend 2 GB.

This template runs Directus on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for a SQLite database and the uploads. The launch creates the admin.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Sign in and create collections under **Settings** > **Data Model**.
2. For your website, add a user whose policy allows reading but not app access, and create a static token on its page. Keep the token on your server.
3. Change the admin password inside Directus: the `ADMIN_EMAIL` and `ADMIN_PASSWORD` secrets count on the first start only. Add a second admin too. After 25 wrong passwords, even a stranger's, Directus suspends an account until another admin sets it active.
4. To send invites and password resets, set `EMAIL_TRANSPORT`, `EMAIL_FROM` and your mail provider's settings as secrets.
5. For your own backup, open `fly ssh console` and run `node -e "new (require('node:sqlite').DatabaseSync)('/data/database.sqlite').exec(\"VACUUM INTO '/data/backup.sqlite'\")"`. Then copy the folder with `fly ssh sftp get -R /data`, and delete `backup.sqlite` before the next one.
6. Before an update, read the breaking changes, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.

## Why run Directus on Fly.io

- **The API answers at any time.** The Machine stays on, so your site doesn't wait for Directus to start.
- **Content and uploads are on one Volume, encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Is Directus free?

Without a key, it runs the free Core tier: 3 people in the admin app, 25 collections and 5 flows, without SSO or custom permission rules. The Open Innovation Grant is a free key without those limits, for individuals, and for organizations with less than USD 5 million in annual revenue and fewer than 50 employees. Government bodies don't qualify. The license, MSCL-1.0, allows any use except offering Directus to others in competition with its maker. Fly.io bills the Machine and the Volume.

### Can strangers read my content?

Not by default: the public role starts with every permission off. On the Core tier, a permission covers a whole collection. Public read on posts shows drafts too, and public read on files lets anyone list and download every upload.

### Can I use Postgres instead of SQLite?

Yes, but choose it before you add content. Setting `DB_CLIENT` to `pg` and `DB_CONNECTION_STRING` to your database starts an empty Directus there. To move later, recreate the collections and import each one's items.

### I lost the admin password. How do I get back in?

Open `fly ssh console` and run `node /directus/cli.js users passwd --email <email> --password <new password>`.

### Can I use my own domain?

Yes. Run `fly certs add <domain>` and point its DNS at the app. Then set `PUBLIC_URL` in `fly.toml` to the new address and deploy, or password reset links use the old one. A license key is tied to the address, so deactivate it first and re-enter it after.

## Links

- [Directus website](https://directus.com/)
- [Directus source on GitHub](https://github.com/directus/directus)
- [Directus self-hosting docs](https://directus.com/docs/self-hosting/overview)
- [Directus licensing](https://directus.com/docs/licensing/overview)
- [Open Innovation Grant](https://directus.com/docs/licensing/open-innovation-grant)
- [Directus breaking changes](https://directus.com/docs/releases/breaking-changes)
