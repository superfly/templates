Stop sending passwords in chat. [Passbolt](https://www.passbolt.com) is an open source password manager made for teams, where you share one login with the exact people who need it. It is a self-hosted alternative to 1Password and LastPass for companies that want their credentials on a server they control. Each person has their own key, and each password is encrypted on your device before the server sees it.

This template runs your own Passbolt on Fly.io, with its database beside it. You create your admin account, add the browser extension and save your first password. There is no price per person, so you can give it to the whole company.

Passbolt and the Passbolt logo are registered trademarks of Passbolt S.A. This template is not affiliated with Passbolt S.A.

## What you can do with Passbolt

- **Share one password, not a whole vault.** Give the staging login to two developers, and let only one of them change it.
- **Hand over a job in one step.** Put logins in a shared folder for the marketing group. A new colleague who joins the group sees what they need.
- **Take access back.** When a contractor leaves, remove their account. Turn on password expiry, and Passbolt also marks the logins that they had used, so you know which ones to change.
- **Sign in without copying.** The browser extension fills in your logins, makes strong new ones and saves them.
- **Keep the codes with the login.** Passbolt also stores two-factor codes, notes and custom fields such as an API key.
- **Use it from a script.** The command line app and the API can create, read and rotate passwords, so a deploy job doesn't need a secret in its code.
- **Carry it with you.** Passbolt has apps for iPhone, Android and Windows, and extensions for Chrome, Firefox, Edge, Safari and Brave.

## Passbolt compared with other tools

Most password managers started with one person and added teams later. Passbolt started with the team.

### Passbolt vs Bitwarden

Bitwarden is open source too, with polished apps for every device. A team shares folders of logins there, and one key for the whole organization opens them. In Passbolt, you share a folder or a single password, and it is encrypted again for each person. Pick Bitwarden if your people also want a personal vault, or need to send secrets to outsiders. Pick Passbolt if your question is always "who exactly can see this login?"

### Passbolt vs Vaultwarden

Vaultwarden is a small community server that works with the Bitwarden apps. It is a great choice for a family or a home lab, and it needs very little memory. Passbolt makes its own server and its own apps, with a company behind both and public audit reports. Pick Vaultwarden for a family, or if you like the Bitwarden apps. Pick Passbolt for a company where people come and go. Fly.io has a template for each.

### Passbolt vs 1Password

1Password is a hosted service with excellent apps and a price for each person. You can't run it on your own server, and its code isn't open. Pick 1Password if you want nothing to look after. Pick Passbolt if your customers or your security team ask where the passwords are kept, or if a price per seat stops you from giving it to everyone.

### Passbolt vs a shared KeePass file

A KeePass file on a shared drive is free and simple. But everyone who opens it sees everything, and nobody can tell who still has an old copy. Passbolt gives each person their own access, and it imports your KeePass file. Pick KeePass for yourself. Pick Passbolt when there are three of you.

## Passbolt Cloud or self-hosting

The makers of Passbolt sell a hosted version in the EU, with a price per person and a minimum number of users. They run it, back it up and answer your questions. It fits a company that wants a contract and support.

Your own copy of the Community Edition is free, with no limit on people. It has sharing, groups, folders, two-factor codes and the phone apps. Single sign-on, LDAP, tags and the activity log are in the paid editions. A small company often doesn't miss them.

## Hosting Passbolt on Fly.io

Passbolt needs PHP, a web server, a MariaDB or MySQL database, and a key pair for the server. This template runs all of it on one VM that stays on, which Fly.io calls a Machine. The database, and the keys that Passbolt makes on its first start, are on a disk of their own, which Fly.io calls a Volume. The browser extension wants HTTPS, and your app has it from the first minute.

## Why run Passbolt on Fly.io

- **Encrypted at each step.** Your team's own keys protect each password before it leaves the browser. The Volume under the database is encrypted at rest, and the database password is a secret in an encrypted vault.
- **The database can't be reached from outside.** It answers only inside the Machine, so Passbolt itself is the only public way in.
- **There at 3 a.m.** The Machine stays on, because a password that you can't reach in an outage is no help.
- **You choose where it is.** Pick a region in Europe, North America or somewhere else, and give your customers a clear answer.
- **The same price for 5 people or 50.** You pay for the server, not for each seat.

## After you deploy

1. Create your admin account with the command that the deploy shows, and open the link it prints. The command needs [flyctl](https://docs.fly.io/flyctl/install) on your computer.
2. Add the browser extension, choose a passphrase and keep the recovery kit in a safe place.
3. Connect your mail server, so that Passbolt can send invitations.
4. Add your team, make a group and share the first login.

The deploy notes below cover adding people without email, backups and updates.

## Questions

### Is Passbolt free?

Yes. The Community Edition is free and open source under the AGPL, with no limit on people or passwords. The paid editions add single sign-on, LDAP, tags, the activity log and support.

### How much does it cost to self-host Passbolt?

{cost} You pay for the server, and it costs the same when you add people.

### Is Passbolt secure?

Your passwords are encrypted on your device with OpenPGP, and your private key never leaves it. The server keeps only encrypted copies. Outside firms such as Cure53 have audited Passbolt, and the [reports are public](https://www.passbolt.com/security).

### Do I need an email server?

You need one to invite people from the app, because Passbolt sends each new person a link. You can start without it: a command in the deploy notes adds a person and prints their link.

### What happens if I forget my passphrase?

Nobody can reset it, not even the admin. That is the point of the encryption. Share each important login with a second person, and keep your recovery kit safe.

### Can I import my passwords?

Yes. Passbolt imports KeePass files and CSV files, including the exports of many other password managers. It exports to both too, so you aren't locked in.

### Does Passbolt have a phone app?

Yes, for iPhone and Android. You connect your phone by scanning a code from the browser, and the app fills in your logins from then on.

### What are the alternatives to Passbolt?

Vaultwarden, for a family or a small server. Bitwarden, for personal vaults and team sharing in one. 1Password, if you want a hosted service. Passbolt Cloud, for the same app with no server of your own.

## Deploy Passbolt on Fly.io

Deploy the template and make your account. Then move one shared login out of your team chat, share it with a colleague, and ask them to sign in with it. When that works, move the rest.

## Links

- [Passbolt website](https://www.passbolt.com)
- [Browser extensions and apps](https://www.passbolt.com/downloads)
- [Security and audits](https://www.passbolt.com/security)
- [Source code](https://github.com/passbolt/passbolt_api)
