Ghost is an open source publishing platform for blogs, newsletters and paid memberships. You write a post once, publish it on your site and send it by email, and readers can pay for a membership through your own Stripe account. Creators, journalists, local newsrooms and businesses use it. Ghost is free software under the MIT license.

## What you can do with Ghost

- Send each post as an email newsletter, to all members or to a segment, and run more than one newsletter.
- Sell monthly and yearly paid tiers, and run offers such as a launch discount.
- Make a post public, for members only, for paid members only, or for specific tiers.
- Let contributors write drafts and editors publish them, with five staff roles.
- Call another service when a post is published or a member joins, or use Ghost as the content source for a Next.js site.

## Hosting Ghost on Fly.io

Ghost is a Node.js app. In production it needs MySQL and a content folder for images, files and themes. It runs as one instance for each site, and its admin must run over HTTPS. It needs mail for staff invites, password resets and member sign-in links, and it sends newsletters through Mailgun. Scheduled posts go out from the Ghost process, so it must be running when one is due.

This template runs Ghost and MySQL as two containers on one Machine that stays on, with one Volume for the database and the content folder. MySQL listens only inside the Machine. The launch generates the MySQL password and sets Ghost's address to the app's HTTPS URL. New-device sign-in codes stay off until you set up mail, so your first sign-in works. The social web and web analytics are off, because they need services of their own.

## After you deploy

1. Open `/ghost/` on your site and create the owner account right away.
2. Set up mail, then turn new-device sign-in codes back on. For newsletters, enter your Mailgun keys in the Email newsletter settings. For paid tiers, connect Stripe. Pick a theme under Settings > Site > Theme, or upload your own.
3. To update, change the image tag in `fly.toml` and run `fly deploy`. Ghost changes its database when it starts, so take a snapshot first with `fly volumes snapshots create`. Move to the latest minor version before a new major one. Each deploy takes the site down for about 30 seconds, because MySQL restarts with Ghost.
4. A full backup is the MySQL database plus the content folder. Ghost's own export leaves out comments, member activity and media.
5. For a database dump, open a shell in the database container with `fly ssh console --container mysql` and run `mysqldump`.

## Why run Ghost on Fly.io

- **The database runs next to Ghost.** MySQL is a second container on the same Machine and listens only on localhost, so there's no database server to run apart.
- **One Volume holds the whole site.** Ghost's backup needs the database and the content folder, and both sit on the Volume that Fly.io snapshots every day.
- **HTTPS works without setup.** Ghost's admin needs it. The app gets an HTTPS address. For your own domain, `fly certs add` gets the certificate, then you set Ghost's `url` to it and deploy.
- **Scheduled posts go out on time.** Ghost publishes them from its own process, and the Machine doesn't stop when nobody is reading.

## Questions

### Can Ghost send my newsletter?

Yes, through Mailgun. Enter its API keys in the Email newsletter settings. Plain SMTP mail sends only sign-in links and invites.

### Can I charge for subscriptions?

Yes. Connect your own Stripe account. Ghost takes no share of member revenue, and Stripe's own fees apply.

### Why MySQL and not Postgres?

MySQL is the only database Ghost supports in production, so the template runs it beside Ghost.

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
