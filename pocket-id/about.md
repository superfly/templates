Sign in to all your self-hosted apps with a fingerprint, and never type a password for them again. Pocket ID is a certified OpenID Connect (OIDC) provider that uses passkeys: any app that supports OIDC sends people to it, and they get in with Face ID, a fingerprint or a security key. It is a small, open source alternative to Keycloak and Authentik, made for people who want single sign-on for a homelab, a family or a small team without running an enterprise identity system.

This template runs Pocket ID on Fly.io with an HTTPS address and its own encrypted disk, so you can connect your first app a few minutes after you choose Deploy.

## What you can do with Pocket ID

- **Sign in everywhere with one passkey.** Immich, Grafana, Jellyfin, Nextcloud and about a hundred other apps have a step-by-step guide in Pocket ID's docs.
- **Forget passwords.** Nobody has one, so there is nothing to phish, reuse or reset.
- **Decide who opens what.** Put people in groups such as family or admins, and choose which groups can sign in to each app.
- **Bring someone in with a link.** Send a new person a code that signs them in once, and they add their own passkey.
- **Protect apps that don't know OIDC.** Put an authentication proxy in front of an app with no sign-in of its own, and Pocket ID guards that too.
- **See who signed in.** The audit log lists each sign-in, with its device and time.

## Pocket ID compared with other tools

### Pocket ID vs Authentik

Authentik does far more: SAML, LDAP, passwords, custom sign-in flows and policies. It also asks for at least two CPU cores and 2 GB of memory, and takes longer to learn. Pick Authentik if an app of yours only speaks SAML, or people need to sign in with passwords. Pick Pocket ID if your apps support OIDC and you want to be done this afternoon.

### Pocket ID vs Authelia

Authelia is also light and OpenID certified. It works as a companion to a reverse proxy, and you set it up in a configuration file, with passwords plus a second factor as its usual sign-in. Pocket ID has a web page for adding apps, people and groups, and only passkeys. Pick Authelia if you already run a reverse proxy and like configuration in files. Pick Pocket ID if you would rather click than edit.

### Pocket ID vs Keycloak

Keycloak is the heavyweight, used by large organizations, with user federation, SAML and fine-grained permissions. Pocket ID's makers built it because tools like Keycloak are often too complex for simple needs. If you have thousands of users and a directory to connect, look at Keycloak. If you have a dozen people and twenty apps, Pocket ID is a better size.

## Hosting Pocket ID on Fly.io

Passkeys work only over HTTPS on a real domain name, which is the part that trips people up at home. This template takes care of it: the app has an HTTPS address from the first deploy, and Pocket ID is set to use it. It runs on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for its SQLite database and your logos. The launch generates the encryption key and keeps it as a Fly.io secret. Public sign-up is off, so nobody joins unless you add them.

## Why run Pocket ID on Fly.io

- **Your sign-in doesn't depend on your home server.** When the server in the closet restarts or the power goes out, people can still sign in to everything else.
- **Always there.** Every connected app relies on it, and the Machine stays on.
- **HTTPS and a domain name included.** That is what passkeys need, with no reverse proxy and no certificates to renew.
- **Signing keys are encrypted twice.** Pocket ID encrypts them with a key from Fly.io's secrets vault, and the Volume they sit on is encrypted at rest.
- **Small enough to run on its own.** It is one light program, so it doesn't have to share a server with the apps it protects.

## After you deploy

1. Open the app and create the admin account right away, then add your passkey. Until you do, anyone who opens the URL can.
2. If you want your own domain, switch to it now, because passkeys belong to one address.
3. Add your first app under Administration, with the callback URL from that app's guide, and choose who can sign in to it. A new app lets nobody in until you do.
4. Add a second passkey on another device, as a spare.

The deploy notes below cover your own domain, updates and a lost passkey.

## Questions

### Is Pocket ID free?

Yes. It is open source under the BSD 2-Clause license, with no paid edition and no charge per user or app. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host Pocket ID?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to Pocket ID?

Authentik, if you need SAML, LDAP or passwords. Authelia, if you want a sign-in portal for your reverse proxy. Keycloak, for a large organization with a user directory.

### Which apps work with Pocket ID?

Any app that supports OpenID Connect or OAuth 2.0. The docs have guides for about a hundred, including Grafana, Immich, Jellyfin and Nextcloud, and an authentication proxy covers apps that have no such support.

### What if I lose my passkey?

Sign in with a second passkey, or ask an admin for a login code. If you are the only admin, one command on the server prints a link that lets you back in. It is in the deploy notes.

### Can people sign in without a passkey?

There are no passwords, so everyone needs a passkey. Most phones and computers can make one, and passkeys that sync through Apple, Google or a password manager follow people to their other devices. A one-time login code covers a new device.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set Pocket ID's address to match. It is easiest on the first day, because everyone has to add a new passkey after the address changes.

### Is Pocket ID secure?

Passkeys resist phishing, because each one works only on the site it was made for, and there is no password database to steal. Pocket ID encrypts its signing keys, and its client secrets show only once.

## Deploy Pocket ID on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you add your passkey, connect your first app and sign in to it without a password.

## Links

- [Pocket ID website](https://pocket-id.org)
- [Pocket ID source on GitHub](https://github.com/pocket-id/pocket-id)
- [Setup guides for each app](https://pocket-id.org/docs/client-examples)
- [Apps without OIDC](https://pocket-id.org/docs/guides/proxy-services)
- [Custom domains on Fly.io](https://docs.fly.io/networking/custom-domain)
