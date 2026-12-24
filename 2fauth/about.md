Lose your phone without losing your accounts. 2FAuth is a free, open source web app for your two-factor codes: a self-hosted alternative to Google Authenticator and Authy that opens in any browser. The codes live on a server of your own, so you can read them from your laptop, a new phone or a borrowed computer after you sign in. One person can use it, and so can a family or a team, with an account for each and no charge per user.

This template runs 2FAuth on Fly.io with HTTPS and an encrypted disk, ready for your first code a few minutes after you choose Deploy.

## What you can do with 2FAuth

- **Read a code where you need it.** Sign in to a site on your computer and copy the code from the next tab, with your phone in another room.
- **Add accounts the usual way.** Scan a QR code with your phone's camera, upload a screenshot of one, or type the secret.
- **Bring the accounts you have.** Import from Google Authenticator, Aegis, 2FAS, Bitwarden or Ente Auth, so you don't set up every site again.
- **Share an account without sharing its secret.** Give a teammate the codes for the company's social account. They see the codes and never the secret behind them.
- **Keep Steam in the same place.** 2FAuth shows Steam Guard codes next to the standard ones.
- **Find things fast.** Sort accounts into groups, with an icon for each service.

## 2FAuth compared with other tools

### 2FAuth vs Google Authenticator

Google Authenticator is a phone app. It can back up your codes to your Google account, but there is no web page or desktop app, so you reach for the phone each time. 2FAuth opens in any browser and keeps the codes on a server you control. Pick Google Authenticator for something that works in a minute with nothing to run. Pick 2FAuth if you work on a computer all day, or want to share an account with someone.

### 2FAuth vs Authy

Authy syncs codes between phones. Twilio, the company behind it, ended the desktop apps in 2024, and the app has no export, so leaving means setting up each account again. 2FAuth works on the desktop because it is a web page, and it exports your accounts whenever you ask.

### 2FAuth vs Ente Auth

Ente Auth is open source too, with phone, desktop and web apps and end-to-end encrypted sync. Pick it if you want polished native apps and don't mind that someone else runs the sync. Pick 2FAuth if you want the whole thing on your own server, with several users and shared accounts.

### 2FAuth vs Vaultwarden

Vaultwarden, the self-hosted Bitwarden server, can store two-factor codes next to each password. That is handy, but one unlocked vault then holds both. 2FAuth keeps the second factor somewhere else. Plenty of people run both, and Fly.io has a template for each.

## Hosting 2FAuth on Fly.io

2FAuth is a PHP app that keeps everything in one SQLite database, and it needs HTTPS for passkeys and the camera. This template runs it on one VM that stays on, which Fly.io calls a Machine, with a disk of its own, a Volume, for the database and icons. The launch sets the app's HTTPS address and generates its encryption key as a Fly.io secret. You pick a name and a region, and there is no database server or certificate to look after.

## Why run 2FAuth on Fly.io

- **Codes at any hour.** The Machine stays on, so your codes are one sign-in away when you need them, including the day your phone breaks.
- **The key is kept apart from the codes.** The encryption key is a Fly.io secret in a vault, and the database is on a Volume that is encrypted at rest.
- **Passkeys work from the first deploy.** 2FAuth can use a passkey or security key for its own sign-in, which needs HTTPS, and the app has it from the start.
- **A copy every day.** Fly.io takes a snapshot of the Volume every day and keeps each one for 5 days.

## After you deploy

1. Open the app and create your account right away. The first account is the admin.
2. In the admin settings, turn off registration so nobody else can sign up, and turn on Protect sensitive data, which encrypts your saved secrets with the app's key.
3. Import your accounts, or scan your first QR code.
4. Add 2FAuth to your phone's home screen and it opens like an app.

The deploy notes below cover updates, backups and the encryption key.

## Questions

### Is 2FAuth free?

Yes. It is open source under the AGPL-3.0, with no paid edition and no charge per user or account. On Fly.io you pay only for the Machine and its Volume.

### How much does it cost to self-host 2FAuth?

The software costs nothing, so the cost is the server: here, one small Machine and a Volume, billed by Fly.io. This page shows that monthly cost before you deploy. Fly.io's [Free plan](https://docs.fly.io/about/free-plan) includes usage every month once you add a card, and one small app like this can fit in it.

### What are the alternatives to 2FAuth?

Google Authenticator and Authy, if a phone app is all you need. Ente Auth, if you want native apps with encrypted sync and nothing to run. Vaultwarden, if you want codes in the same vault as your passwords.

### Can I import from Google Authenticator?

Yes. Use Transfer accounts in Google Authenticator to make its export QR code, then scan or upload it in 2FAuth. It also reads export files from Aegis, 2FAS and others. Export them without a password, because 2FAuth can't open an encrypted file.

### Is it safe to keep 2FA codes on a server?

It is a trade: you get to your codes from anywhere, so the sign-in to 2FAuth matters. Use a long password or a passkey, turn off registration, and turn on Protect sensitive data so the secrets are encrypted in the database. Keep the code for your Fly.io account in another app as well, so one problem can't lock you out of both.

### Can my team or family use it?

Yes. Create an account for each person from the admin page. Everyone sees only their own codes, plus the accounts that someone shares with them once you turn sharing on.

### Does 2FAuth have a mobile app?

It is a web app made for phones as well as desktops. Open it in your phone's browser, add it to the home screen, and scan QR codes with the camera.

### Can I use my own domain?

Yes. Add it with `fly certs add <domain>`, point its DNS at the app, and set the app's address to match. Do it before you register a passkey, since passkeys belong to one address.

## Deploy 2FAuth on Fly.io

Choose Deploy, pick a name and a region, and Fly.io creates the Machine, the Volume and the HTTPS address. A few minutes later you create your account, import your codes and have an authenticator that no lost phone can take with it.

## Links

- [2FAuth docs](https://docs.2fauth.app/)
- [2FAuth source on GitHub](https://github.com/Bubka/2FAuth)
- [How 2FAuth protects your data](https://docs.2fauth.app/security/data-protection/)
- [Secrets on Fly.io](https://docs.fly.io/apps/secrets)
- [Fly Volumes](https://docs.fly.io/volumes/overview)
