HedgeDoc is a Markdown editor in the browser where several people write the same note at once, with the source on one side and the finished page on the other. A note can also be a slide deck, or a page with diagrams and formulas that you share by link. It is open source under the AGPL-3.0 license.

## What you can do with HedgeDoc

- Write meeting notes or a spec together in Markdown, and see each other's cursors.
- Turn a note into slides: separate them with `---` and open Slide Mode.
- Draw flow charts and sequence diagrams from text with Mermaid or Graphviz, and formulas with LaTeX.
- Publish a note as a read-only page, and keep editing it behind the link.
- Go back to an earlier revision, or download a note as Markdown or HTML.

## Hosting HedgeDoc on Fly.io

HedgeDoc is a Node.js server that needs a database, a folder for uploaded images, and WebSockets for live editing. It must know its own public address, or pages load without styles. It runs as one copy only: the project warns that a second one on the same database leaves people with missing or broken notes.

This template runs HedgeDoc on one VM that stops when nobody uses it, which Fly.io calls a Machine, with a disk of its own, a Volume, for the images and a SQLite database. Sign-up is closed, and only people with an account can create notes.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open the app to start the Machine. Create your account with the command that the launch shows, with your own email in it.
2. Add other people in `fly ssh console` with `cd /hedgedoc && bin/manage_users --add <email> --pass <password>`. Use `--reset` in place of `--add` to set a new password, because HedgeDoc has no reset by email and no admin page.
3. Check a note's permission, at the top right, before you write something private. A new note starts as Editable: anyone with the link can read it, and anyone with an account can edit it.
4. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
5. For a backup, open the app while nobody is writing. Run `tar czf /tmp/hedgedoc.tgz -C /hedgedoc/public uploads` in `fly ssh console`, then `fly ssh sftp get /tmp/hedgedoc.tgz`. It holds the database and the images.

## Why run HedgeDoc on Fly.io

- **Uploads and styles work from the first deploy.** The template gives HedgeDoc the app's address and tells it that visitors use HTTPS.
- **Notes cost only storage while nobody reads them.** The Machine stops when nobody uses it, and a stopped Machine isn't billed for CPU or memory. The next visit starts it again.
- **Notes and images are on one Volume, encrypted at rest.** Fly.io snapshots it every day and keeps each snapshot for 5 days.

## Questions

### Can I make new notes private by default?

Yes. Add `CMD_DEFAULT_PERMISSION = "private"` under `[env]` in `fly.toml` and deploy. Use `"limited"` to let everyone with an account read and edit, and nobody else.

### Can people sign in with GitHub, GitLab or LDAP?

Yes, through HedgeDoc's `CMD_` settings. With GitHub, anyone who has a GitHub account can then sign in and edit every Editable note, so change the default permission first.

### Why does sign-in say there are too many requests?

HedgeDoc allows 10 sign-in attempts in 5 minutes for each address, and on Fly.io it sees all visitors as one address. After 10 tries in total, everyone waits up to 5 minutes.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, then change `CMD_DOMAIN` in `fly.toml` to the new domain and deploy. Until you do, pages on the new domain load their styles and scripts from the old one.

## Links

- [HedgeDoc website](https://hedgedoc.org)
- [HedgeDoc source on GitHub](https://github.com/hedgedoc/hedgedoc)
- [HedgeDoc docs](https://docs.hedgedoc.org)
- [Note permissions](https://docs.hedgedoc.org/references/permissions/)
- [HedgeDoc settings](https://docs.hedgedoc.org/configuration/)
- [Autostop and autostart on Fly.io](https://docs.fly.io/launch/autostop-autostart)
