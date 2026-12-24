DocuSeal is an open source tool for signing documents online, an alternative to DocuSign. You upload a PDF, place fields for signatures, dates and checkboxes, and send each signer a link. Signers need no account, only a browser on a phone or a computer.

## What you can do with DocuSeal

- Turn a contract into a template once, and send it to each new client.
- Collect several signatures on one document, with separate fields for each signer.
- Share one link to a form that anyone can fill in and sign, such as a waiver.
- Upload a signed PDF to check that its signature is valid.
- Let an assistant such as Anthropic's Claude find templates and send documents, once you turn on the MCP server under Settings > MCP.

## Hosting DocuSeal on Fly.io

DocuSeal is a Ruby on Rails app. It keeps its SQLite database and your documents in one folder, so it needs a disk that lasts. The image also runs the background jobs and a small Redis for them. A secret key encrypts what you save in the settings, such as the mail password and the certificate that signs your PDFs.

This template runs DocuSeal on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for that folder. It makes the secret key and sets the app's address, so signer links are right from the start.

## After you deploy

If you launched from the dashboard, run `fly config save -a <app>` in an empty folder first. It writes the app's `fly.toml`, and the commands below read it.

1. Open `/setup` on your app and create the admin account right away. Until you do, anyone who opens the URL can.
2. Add your mail server under Settings > Email. Without one, DocuSeal sends no signature requests, signed copies, invitations or password resets. You can still copy each signer's link and send it yourself.
3. Add teammates under Settings > Users, and type a password for them if email is off. Each one is an admin, because other roles need DocuSeal Pro.
4. Save a copy of the secret key with `fly ssh console -C "printenv SECRET_KEY_BASE"`, and never change it. With another key, DocuSeal can't read its saved settings.
5. Before an update, run `fly volumes snapshots create <volume id>` (`fly volumes list` shows the ID) and wait until `fly volumes snapshots list <volume id>` shows it, because a new version changes the database when it starts. Then change the version and its `@sha256` digest on the `image` line in `fly.toml`, and run `fly deploy`.
6. Fly.io snapshots the Volume every day and keeps each snapshot for 5 days. For a copy of your own, run `ruby -rsqlite3 -e 'SQLite3::Database.new("/data/docuseal/db.sqlite3").execute(%q(VACUUM INTO "/tmp/docuseal.sqlite3"))'` in `fly ssh console`. Then run `fly ssh sftp get /tmp/docuseal.sqlite3` and `fly ssh sftp get -R /data/docuseal/attachments`. Delete the `/tmp` copy before you make the next one.

## Why run DocuSeal on Fly.io

- **The audit log has each signer's own IP address.** Fly Proxy passes it on, and the template makes DocuSeal record it.
- **A signer's link opens at any hour.** The Machine stays on.
- **Signed contracts are encrypted at rest.** The documents and the database are on the Volume.

## Questions

### What needs DocuSeal Pro?

Automatic reminders, user roles, bulk send from a spreadsheet, SMS, single sign-on, conditional fields, embedded forms and your own logo. Templates, signing and email requests are in the free version.

### Can I remove the DocuSeal name?

Not in the free version. Its license, AGPLv3 with an added term, says the attribution must stay.

### Which certificate signs the PDFs?

One that DocuSeal makes for you at setup. It's self-signed, so PDF readers don't trust it by default. Upload your own under Settings > E-Signature, or get DocuSeal's trusted one with Pro.

### Can I use my own domain?

Yes. Run `fly certs add <domain>`, point its DNS at the app, set `APP_URL` in `fly.toml` to the new address and deploy. Until you do, signer links keep the old address.

## Links

- [DocuSeal website](https://www.docuseal.com)
- [DocuSeal source on GitHub](https://github.com/docusealco/docuseal)
- [DocuSeal guides](https://www.docuseal.com/guides)
- [DocuSeal Pro on your own server](https://www.docuseal.com/on-premises)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
