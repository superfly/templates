Give your family or team the Bitwarden® apps, with the paid features included, on a server you own. [Vaultwarden](https://github.com/dani-garcia/vaultwarden) is a free, open source password manager server that works with the official Bitwarden apps: a Bitwarden server you host yourself. Everyone uses Bitwarden's browser extensions, phone apps and desktop apps, pointed at your server in place of Bitwarden's cloud. Every account gets features that Bitwarden sells with its paid plans, such as the built-in authenticator, file attachments and emergency access.

This template runs Vaultwarden on Fly.io with HTTPS and an encrypted disk for your vaults, ready for your first account a few minutes after you choose Deploy.

## What you can do with Vaultwarden

- **Keep one vault on every device.** Your phone, laptop and browser stay in sync through the Bitwarden apps you already know.
- **Share passwords with family or a team.** Put logins in shared collections, with roles for who can see and change what.
- **Keep two-factor codes next to your logins.** The built-in authenticator fills the code along with the password.
- **Send a secret safely.** Bitwarden Send shares a password, a note or a file by link, with an expiry date.
- **Plan for the worst.** Emergency access lets a trusted person reach your vault if you can't.
- **Lock your account down.** Turn on two-step login with an authenticator app or a FIDO2 security key such as a YubiKey.

## Vaultwarden compared with other tools

### Vaultwarden vs Bitwarden's cloud

Bitwarden's own cloud runs everything for you, and its free plan covers a basic personal vault. Its Premium and Families plans add the authenticator, attachments, emergency access and sharing between more people. Vaultwarden gives every account on your server those features, and your encrypted vaults stay on a server you control. Pick Bitwarden's cloud if you want nothing to run. Pick Vaultwarden if you want your data on your own server.

### Vaultwarden vs Bitwarden's self-hosted server

Bitwarden's standard self-hosted server is a set of Docker containers with Microsoft SQL Server, and needs at least 2 GB of memory. Its lighter version, Bitwarden lite, is a single container meant for personal use and home labs. Both need an installation key from Bitwarden. Vaultwarden is one small Rust program with no key to request, for a family or a team. It is a community project, not a Bitwarden, Inc. product. Pick Bitwarden's server if you need the vendor's support behind it. Pick Vaultwarden if you want the paid features and a small server.

### Vaultwarden vs KeePassXC

KeePassXC keeps your passwords in an encrypted file on your own computer, with no server at all, and you sync that file yourself. Vaultwarden gives you automatic sync, sharing and phone apps through the Bitwarden clients, with the server still under your control.

## Hosting Vaultwarden on Fly.io

Vaultwarden keeps everything in one data folder: a SQLite database with the encrypted vaults, attachments, Sends and its keys. The Bitwarden apps only connect over HTTPS. This template runs Vaultwarden on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the data folder. The launch sets the HTTPS address, generates an admin token as a Fly.io secret, and turns public sign-up off, so new accounts join by invitation only. Desktop and browser apps get live sync over a WebSocket that Fly.io keeps open.

## Why run Vaultwarden on Fly.io

- **Every device syncs at any hour.** The Machine stays on, so each app syncs whenever it opens, and desktop and browser apps get changes live.
- **HTTPS with no setup.** The Bitwarden apps need HTTPS, and the app has an HTTPS address from the first deploy, with no reverse proxy to run.
- **Two layers of encryption.** Your master password encrypts each vault on your device before it reaches the server, and the Volume under it is encrypted at rest too.
- **A copy every day.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.
- **Private from the start.** Sign-up is off, so only the people you invite can create an account.

## After you deploy

1. Save the admin token from the deploy's first step and open the admin page.
2. Under Users, invite your own email, then create your account with it.
3. In each Bitwarden app, choose Self-hosted, enter the app's URL and sign in.
4. Invite your family or team the same way.

The deploy notes below cover backups, updates and email.

## Questions

### Is Vaultwarden free?

Yes. It is open source under the AGPL-3.0, with no paid tier, license key or seat count, and every account gets Premium features such as the authenticator and attachments. On Fly.io you pay only for the Machine and its Volume. Vaultwarden is not associated with Bitwarden or Bitwarden, Inc.

### How much does it cost to self-host Vaultwarden?

{cost} The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### Is Vaultwarden safe to use?

Yes. Your vault is encrypted on your device with your master password, so your server never sees your passwords. Vaultwarden was checked twice in 2024: a code audit for Germany's IT security office, BSI, and a penetration test by ERNW, and Vaultwarden released fixes for what they found the same year.

### Does it work with the Bitwarden apps?

Yes. The official browser extensions, desktop apps, phone apps and command line all work. Choose Self-hosted on the sign-in screen and enter your server's URL. Keep the apps up to date.

### Can I move from Bitwarden, LastPass or 1Password?

Yes. Export your vault from your current password manager and import it in Vaultwarden's web vault, which reads the export files of Bitwarden, LastPass, 1Password and many others.

### Can my family or team use it?

Yes. Invite each person from the admin page, then share passwords through an organization with collections and roles.

### Do I need an email server?

Not to start. Without one, invited people create their account at your URL. Add email settings later for invitations by email, email two-step login and password hints.

## Deploy Vaultwarden on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you invite yourself, create your account and sign in from the Bitwarden apps, with your passwords on a server that is yours.

## Links

- [Vaultwarden on GitHub](https://github.com/dani-garcia/vaultwarden)
- [Vaultwarden wiki](https://github.com/dani-garcia/vaultwarden/wiki)
- [Vaultwarden audits](https://github.com/dani-garcia/vaultwarden/wiki/Audits)
- [Connect a Bitwarden app to your server](https://bitwarden.com/help/change-client-environment/)
- [Import data into a Bitwarden vault](https://bitwarden.com/help/import-data/)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
