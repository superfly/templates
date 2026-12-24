Vaultwarden is a password manager server that works with the official Bitwarden apps, browser extensions and command line. It is an unofficial server written in Rust, for individuals, families and small organizations that want their own vault without the heavier official server. It is open source under the AGPL-3.0.

## What you can do with Vaultwarden

- Keep one vault on your phone, your laptop and your browser, in the official Bitwarden apps.
- Share logins with your family or your team in collections, with roles for who can see and change what.
- Send a password or a file to someone as a link.
- Turn on two-step login with an authenticator app, a FIDO2 key, a YubiKey or Duo, and keep TOTP codes next to their logins.
- Let a trusted person reach your vault in an emergency.

## Hosting Vaultwarden on Fly.io

Vaultwarden is one small process, and it stores vault items only in encrypted form. It keeps everything in one data folder: a SQLite database, attachments, Sends, its keys and its settings file. It works only over HTTPS, because the web vault needs a secure page and the apps need a valid certificate, and it needs to know its own address. An admin token opens its admin page. Email is optional, and live sync to phone apps needs push credentials from Bitwarden.

This template runs Vaultwarden on one Machine that stays on, with a Volume for the data folder. The launch generates the admin token once, as a secret, and sets the address to the app's HTTPS URL. Sign-up is off, so only people you invite can make an account. The template also gives Vaultwarden each visitor's own address, so its sign-in rate limit counts each person apart.

## After you deploy

1. Save the admin token and open the admin page. Under Users, invite your own email, then create your account with it. The Diagnostics tab checks the domain, the visitor address header and the WebSocket.
2. In each Bitwarden app, choose Self-hosted and enter the app's URL.
3. For a safer token, open a shell with `fly ssh console`, run `/vaultwarden hash`, and set the result as the admin token secret.
4. To update, change the image tag in `fly.toml` and run `fly deploy`. Keep settings in environment variables: saving on the admin page writes a settings file that overrides them.
5. To back up, run `/vaultwarden backup` on the Machine, then copy that file, the attachments folder and the `rsa_key` files off it with `fly ssh sftp get`. Without those keys, every device signs out. Vaultwarden's docs say not to rely on disk snapshots, so treat the Volume's daily snapshots as a second copy.

## Why run Vaultwarden on Fly.io

- **HTTPS works from the first deploy.** Vaultwarden needs it, and its docs suggest a reverse proxy. Fly.io gives the app an HTTPS address with a Let's Encrypt certificate, so there is no proxy to set up.
- **Rate limits count each visitor.** Fly.io passes each visitor's address in a request header, and the template points Vaultwarden at it. Failed sign-ins from one address don't slow down everyone else.
- **Desktop and browser apps sync live.** They use a WebSocket on the same port, and Fly.io passes WebSockets through and keeps idle ones open.

## Questions

### Is Vaultwarden the official Bitwarden server?

No. It is an unofficial server that works with the official apps, and it isn't associated with Bitwarden, Inc.

### What if I forget my master password?

Nobody can reset it, not even the admin. Set up emergency access with someone you trust before you need it.

### Does it need email?

Not to start. Email invites, two-step login by email and account recovery need an SMTP server. Without one, the people you invite create their accounts at the URL.

### Do phone apps sync right away?

Desktop and browser apps do. Phone apps need push credentials from Bitwarden, which this template doesn't set up. If the server is down, signed-in apps still show your vault, read-only.

### Has it been audited?

Yes. Germany's federal IT security office, BSI, audited an earlier version and published the report.

## Links

- [Vaultwarden on GitHub](https://github.com/dani-garcia/vaultwarden)
- [Vaultwarden wiki](https://github.com/dani-garcia/vaultwarden/wiki)
- [Back up your vault](https://github.com/dani-garcia/vaultwarden/wiki/Backing-up-your-vault)
- [Connect a Bitwarden app to your server](https://bitwarden.com/help/change-client-environment/)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
