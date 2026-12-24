Ghost is an open source publishing platform for blogs, newsletters and paid memberships. You write a post once, publish it on your site and send it by email, and readers can pay for a membership through your own Stripe account. Creators, newsrooms and businesses use it. Ghost is free software under the MIT license.

## What you can do with Ghost

- Send each post as an email newsletter, to all members or a segment, and run several newsletters.
- Sell monthly and yearly paid tiers, and run offers such as a launch discount.
- Make a post public, for members, for paid members or for chosen tiers.
- Let contributors write drafts and editors publish them, with five staff roles.
- Call a webhook when a post is published or a member joins, or feed a Next.js site from Ghost's API.

## Hosting Ghost on Fly.io

Ghost is a Node.js app. In production it needs MySQL and a content folder for images, files and themes. It runs as one instance for each site, its admin must run over HTTPS, and it asks for 1 GB of memory. It needs mail for staff invites, password resets and member sign-in links, and it sends newsletters through Mailgun.

This template runs Ghost and MySQL as two containers on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and the content folder. It starts with less memory than that, enough for a small site. The launch generates the MySQL password and sets Ghost's address to the app's HTTPS URL. New-device sign-in codes stay off until you set up mail, so your first sign-in works. Web analytics is off.

## After you deploy

1. Open `/ghost/` on your site and create the owner account right away.
2. Set up mail: a few `mail__` settings and a password secret, which the README lists. Then remove `security__staffDeviceVerification` from `fly.toml` and deploy.
3. Ghost's Network page (the social web) doesn't work here, so turn it off under Settings > Growth > Network. Connect Stripe for paid tiers, and pick a theme under Settings > Site > Theme.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it, because Ghost changes its database when it starts. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. Move to the latest minor version before a new major one. Each deploy briefly takes the site down.
5. A full backup is the MySQL database plus the content folder. Ghost's own export leaves out comments, member activity and media. For a dump, run `fly ssh console --container mysql`, then `mysqldump -u root -p"$MYSQL_ROOT_PASSWORD" ghost > /data/ghost.sql`, and copy it off with `fly ssh sftp get /data/ghost.sql`.

## Why run Ghost on Fly.io

- **The database runs next to Ghost.** MySQL listens only inside the Machine, and the Volume under it is encrypted at rest.
- **One Volume holds the whole site.** Fly.io snapshots it every day and keeps each snapshot for 5 days.
- **HTTPS works without setup.** For your own domain, run `fly certs add <domain>`, point its DNS at the app, then set `url` in `fly.toml` to it and deploy.
- **Scheduled posts go out on time.** Ghost publishes them from its own process, and the Machine doesn't stop when nobody is reading.

## Questions

### Can Ghost send my newsletter?

Yes, through Mailgun: add its domain and private API key under Settings > Membership > Newsletters. Sign-in links, invites and password resets go through SMTP, which you set up separately.

### Do readers need mail to sign up?

Yes. Members have no password and sign in with a link that Ghost emails them, so without SMTP nobody can join, even with Mailgun set up.

### Can I run two Machines?

No. Ghost runs one instance for each site, and a second Machine would be a separate, empty Ghost.

### Can I move from Substack or WordPress?

Yes. Ghost has import guides for both, and for Medium, Patreon and others.

## Links

- [Ghost website](https://ghost.org)
- [Ghost source on GitHub](https://github.com/TryGhost/Ghost)
- [Ghost docs](https://docs.ghost.org)
- [Back up Ghost](https://docs.ghost.org/faq/manual-backup)
- [Ghost newsletters](https://docs.ghost.org/newsletters)
- [Volume snapshots on Fly.io](https://docs.fly.io/volumes/snapshots)
