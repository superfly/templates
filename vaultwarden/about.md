Vaultwarden is a password manager server that works with the official Bitwarden apps, browser extensions and command line. It is written in Rust and open source under the AGPL-3.0, for individuals, families and small organizations that want their own vault.

## What you can do with Vaultwarden

- Keep one vault on your phone, laptop and browser.
- Share logins with family or a team in collections, with roles for who can change what.
- Send a password or a file as a link.
- Turn on two-step login with an authenticator app or a FIDO2 key such as a YubiKey, and keep TOTP codes with their logins.
- Let a trusted person reach your vault in an emergency.

## Hosting Vaultwarden on Fly.io

Vaultwarden is one small process. It keeps everything in one data folder: a SQLite database, attachments, Sends, its keys and its settings file. It works only over HTTPS and needs to know its own address. Live sync to phone apps needs push credentials from Bitwarden.

This template runs Vaultwarden on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. The launch generates the admin token as a secret and sets the HTTPS address. Sign-up is off, so a new account needs an invitation, from you or from someone who already has an account. It also passes on each visitor's address, so sign-in rate limits count each person apart.

## After you deploy

1. Save the admin token and open the admin page. Under Users, invite your own email, then create your account with it. The Diagnostics tab checks the setup.
2. Update each Bitwarden app first: older ones can't open an account made here. Then choose Self-hosted in each app and enter the app's URL.
3. For a safer token, run `/vaultwarden hash` in `fly ssh console` and enter a new password. Set the hash it prints with `fly secrets set ADMIN_TOKEN='<hash>'`, then sign in with that password.
4. To update, change the version and its `@sha256` digest on the `image` line in `fly.toml`, then run `fly deploy`. With no `fly.toml`, run `fly machine update <machine id> --image <image>:<version>@sha256:<digest>`. Keep settings in environment variables: saving on the admin page writes a settings file that overrides them.
5. To back up, run `/vaultwarden backup` in `fly ssh console`, which writes a copy of the database to `/data`. Copy that file and `/data/rsa_key.pem` off with `fly ssh sftp get`, and the attachments with `fly ssh sftp get -R /data/attachments`. Without the key, every device signs out. Vaultwarden's docs say not to rely on disk snapshots, so treat the Volume's daily snapshots, kept for 5 days, as a second copy.

## Why run Vaultwarden on Fly.io

- **Every device syncs at any hour.** The Machine stays on, and desktop and browser apps sync live over a WebSocket, which Fly.io passes through and keeps open.
- **HTTPS works from the first deploy.** Fly.io gives the app an HTTPS address with a Let's Encrypt certificate, so the reverse proxy Vaultwarden's docs suggest isn't needed.
- **Two layers of encryption.** Vaultwarden stores vault items only in encrypted form, and the Volume under them is encrypted at rest too.

## Questions

### Is Vaultwarden the official Bitwarden server?

No. It works with the official apps but isn't associated with Bitwarden, Inc., and lacks some paid features, such as Secrets Manager.

### What if I forget my master password?

The admin page can't reset it. Set up emergency access with someone you trust before you need it. With email set up, an organization's owner can also recover members who enrolled.

### Does it need email?

Not to start. Email invites, two-step login by email and account recovery need an SMTP server. Without one, invited people sign up at the URL.

### Will a Bitwarden app update break it?

It can. The apps update themselves, and a new one sometimes needs a newer Vaultwarden, so keep the server up to date.

### Has it been audited?

Yes. Germany's IT security office, BSI, published a code audit in 2024, and a penetration test by ERNW that year found three flaws, since fixed.

## Links

- [Vaultwarden on GitHub](https://github.com/dani-garcia/vaultwarden)
- [Vaultwarden audits](https://github.com/dani-garcia/vaultwarden/wiki/Audits)
- [Back up your vault](https://github.com/dani-garcia/vaultwarden/wiki/Backing-up-your-vault)
- [Connect a Bitwarden app to your server](https://bitwarden.com/help/change-client-environment/)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
